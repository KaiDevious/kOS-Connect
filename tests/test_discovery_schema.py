import json
from pathlib import Path
import unittest


class DiscoverySchemaTests(unittest.TestCase):
    def test_schema_is_valid_json_and_limits_discovery_metadata(self):
        path = Path(__file__).parents[1] / "schemas" / "discovery-record.schema.json"
        schema = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertTrue(schema["additionalProperties"] is False)
        self.assertIn("device_id", schema["required"])
        self.assertIn("port", schema["required"])
        self.assertNotIn("private_key", schema["properties"])
        self.assertNotIn("token", schema["properties"])
        self.assertEqual(schema["properties"]["protocol"]["const"], "kos-connect")


if __name__ == "__main__":
    unittest.main()
