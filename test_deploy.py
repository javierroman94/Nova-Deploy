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

    def test_digest_mismatch_preserves_current(self):
        from unittest.mock import patch, MagicMock
        import io
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            p=root/"releases"/"v1"
            p.mkdir(parents=True)
            (p/"server").touch()
            activate(root,"v1")
            response=MagicMock()
            response.__enter__.return_value=response
            response.geturl.return_value="https://example.com/server"
            response.read.side_effect=[b"untrusted",b""]
            with patch("deploy.urllib.request.build_opener") as opener:
                opener.return_value.open.return_value=response
                with self.assertRaisesRegex(ValueError,"SHA-256 mismatch"):
                    install(root,"v2","https://example.com/server","0"*64)
            self.assertFalse((root/"releases"/"v2").exists())
            self.assertEqual((root/"current").resolve(),p)
    def test_verified_install(self):
        from unittest.mock import patch, MagicMock
        import hashlib
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            response=MagicMock()
            response.__enter__.return_value=response
            response.geturl.return_value="https://example.com/server"
            response.read.side_effect=[b"trusted",b""]
            with patch("deploy.urllib.request.build_opener") as opener:
                opener.return_value.open.return_value=response
                install(root,"v1","https://example.com/server",hashlib.sha256(b"trusted").hexdigest())
            self.assertEqual((root/"current"/"server").read_bytes(),b"trusted")
