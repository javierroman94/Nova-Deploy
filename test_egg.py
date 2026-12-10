import json, unittest
from pathlib import Path

class EggTests(unittest.TestCase):
    def test_manual_provisioning_template(self):
        egg=json.loads((Path(__file__).parent/"eggs/egg-nova-horizon.json").read_text())
        self.assertEqual(egg["meta"]["version"],"PTDL_v2")
        self.assertEqual(egg["startup"],"./horizon-server --dir /home/container run")
        self.assertEqual(egg["config"]["stop"],"stop")
        self.assertNotIn("curl",egg["scripts"]["installation"]["script"])
        self.assertNotIn("EULA=true",egg["scripts"]["installation"]["script"])
