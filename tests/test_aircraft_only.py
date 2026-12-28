"""SALT is aircraft only since 0.2.0: nothing asks Open Waters AIS for anything, and what was kept for vessels goes."""
import glob
import json
import os
import re
import unittest

from _load import COMP, load, source


class AircraftOnly(unittest.TestCase):
    def test_no_module_reaches_a_ship_service_or_the_vessel_list(self):
        for p in glob.glob(os.path.join(COMP, "*.py")):
            with open(p, encoding="utf-8") as fh:
                code = re.sub(r'""".*?"""', "", fh.read(), flags=re.S)
            code = "\n".join(line.split("#", 1)[0] for line in code.split("\n"))
            for word in ("saw_livetrack.openwaters", "import openwaters", "aisstream", "enforcement_vessels", "vessel_photos",
                         "openwaters.io"):
                if os.path.basename(p) == "const.py" and word == "aisstream":
                    continue                       # RETIRED_KEYS names the old key so the migration can drop it
                self.assertNotIn(word, code, os.path.basename(p))

    def test_the_dialog_asks_for_no_token(self):
        self.assertNotIn("openwaters", source("strings.json"))
        self.assertNotIn("openwaters", source(os.path.join("translations", "en.json")))

    def test_the_migration_drops_every_kept_secret(self):
        self.assertEqual(load("const").RETIRED_KEYS, {"aisstream_api_key", "openwaters_token", "openwaters_minted_token",
                                                      "openwaters_key_seed"})
        init = source("__init__.py")
        migrate = init[init.index("async def async_migrate_entry"):]
        self.assertEqual(migrate.count("if k not in RETIRED_KEYS"), 2)
        self.assertIn("version=3", migrate)
        self.assertIn("    VERSION = 3\n", source("config_flow.py"))

    def test_the_manifest(self):
        self.assertNotIn("openwaters", json.dumps(json.loads(source("manifest.json"))))


if __name__ == "__main__":
    unittest.main()
