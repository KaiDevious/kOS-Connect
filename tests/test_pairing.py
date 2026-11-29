import unittest

from kos_connect.pairing import PairingCoordinator, PairingError, TrustStore


class FakeClock:
    def __init__(self):
        self.value = 100.0

    def __call__(self):
        return self.value

    def advance(self, seconds):
        self.value += seconds


class PairingCoordinatorTests(unittest.TestCase):
    def setUp(self):
        self.clock = FakeClock()
        self.coordinator = PairingCoordinator(ttl_seconds=30, clock=self.clock)

    def request(self):
        return self.coordinator.create_request(
            "device-123", ["appearance_sync", "file_transfer"]
        )

    def test_explicit_approval_can_reduce_capabilities(self):
        request = self.request()
        decision = self.coordinator.decide(
            request["request_id"], request["nonce"], True, ["appearance_sync"]
        )
        self.assertEqual(decision["decision"], "approve")
        self.assertEqual(decision["granted_capabilities"], ["appearance_sync"])

    def test_denial_has_no_grants(self):
        request = self.request()
        decision = self.coordinator.decide(
            request["request_id"], request["nonce"], False
        )
        self.assertEqual(decision["decision"], "deny")
        self.assertNotIn("granted_capabilities", decision)

    def test_request_is_single_use(self):
        request = self.request()
        self.coordinator.decide(request["request_id"], request["nonce"], True)
        with self.assertRaises(PairingError):
            self.coordinator.decide(request["request_id"], request["nonce"], True)

    def test_wrong_nonce_is_rejected(self):
        request = self.request()
        with self.assertRaises(PairingError):
            self.coordinator.decide(request["request_id"], "wrong", True)

    def test_expired_request_is_rejected(self):
        request = self.request()
        self.clock.advance(31)
        with self.assertRaisesRegex(PairingError, "expired"):
            self.coordinator.decide(request["request_id"], request["nonce"], True)

    def test_cannot_grant_unrequested_capability(self):
        request = self.request()
        with self.assertRaisesRegex(PairingError, "subset"):
            self.coordinator.decide(
                request["request_id"], request["nonce"], True, ["game_save_sync"]
            )

    def test_unknown_capability_is_rejected(self):
        with self.assertRaises(PairingError):
            self.coordinator.create_request("device-123", ["admin_shell"])

    def test_pending_request_limit_is_enforced(self):
        coordinator = PairingCoordinator(ttl_seconds=30, clock=self.clock, max_pending=1)
        coordinator.create_request("device-1", [])
        with self.assertRaisesRegex(PairingError, "too many"):
            coordinator.create_request("device-2", [])

    def test_expired_pending_request_is_pruned_before_limit_check(self):
        coordinator = PairingCoordinator(ttl_seconds=30, clock=self.clock, max_pending=1)
        coordinator.create_request("device-1", [])
        self.clock.advance(31)
        request = coordinator.create_request("device-2", [])
        self.assertEqual(request["requester_device_id"], "device-2")

    def test_decision_must_be_explicit_boolean(self):
        request = self.request()
        with self.assertRaisesRegex(PairingError, "explicit boolean"):
            self.coordinator.decide(request["request_id"], request["nonce"], "yes")


class TrustStoreTests(unittest.TestCase):
    def setUp(self):
        self.store = TrustStore()
        self.fingerprint = "sha256:" + ("a" * 64)

    def test_enroll_and_authorize_granted_capability(self):
        self.store.enroll("device-123", "My laptop", self.fingerprint, ["file_transfer"])
        self.assertTrue(self.store.authorize("device-123", "file_transfer"))
        self.assertFalse(self.store.authorize("device-123", "game_save_sync"))

    def test_revoke_blocks_future_authorization(self):
        self.store.enroll("device-123", "My laptop", self.fingerprint, ["file_transfer"])
        record = self.store.revoke("device-123")
        self.assertEqual(record["status"], "revoked")
        self.assertIn("revoked_at", record)
        self.assertFalse(self.store.authorize("device-123", "file_transfer"))

    def test_invalid_fingerprint_is_rejected(self):
        with self.assertRaises(PairingError):
            self.store.enroll("device-123", "My laptop", "not-a-fingerprint", [])

    def test_revoked_device_can_be_reenrolled_only_as_new_pairing(self):
        self.store.enroll("device-123", "My laptop", self.fingerprint, [])
        self.store.revoke("device-123")
        renewed = self.store.enroll("device-123", "My laptop", self.fingerprint, [])
        self.assertEqual(renewed["status"], "active")


if __name__ == "__main__":
    unittest.main()
