import unittest,tempfile
from pathlib import Path
from deploy import activate,rollback,valid_version,install

class Tests(unittest.TestCase):
    def test_version(self):
        self.assertTrue(valid_version("v1.2"))
        self.assertFalse(valid_version("../escape"))
    def test_rollback(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            for v in ("v1","v2"):
                p=root/"releases"/v
                p.mkdir(parents=True)
                (p/"server").touch()
            activate(root,"v1")
            activate(root,"v2")
            rollback(root)
            self.assertEqual((root/"current").resolve(),root/"releases"/"v1")
    def test_reject_http(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                install(Path(d),"v1","http://example.com","a"*64)

    def test_redirect(self):
        from deploy import HTTPSRedirect
        with self.assertRaises(ValueError):
            HTTPSRedirect().redirect_request(None,None,302,"",{},"http://example.com")
