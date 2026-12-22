import contextlib
import hashlib
import importlib.util
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile, ZipInfo

spec = importlib.util.spec_from_file_location("downloader", Path(__file__).with_name("download_release.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class InstallTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "repo"
        self.root.mkdir()
        self.cache = Path(self.tmp.name) / "cache"
        self.cache.mkdir()
    def tearDown(self):
        self.tmp.cleanup()
    def pack(self, name, items):
        with ZipFile(self.cache / name, "w") as z:
            for n, v in items:
                z.writestr(n, v)
        return self.cache / name
    def test_clean_install_then_rerun(self):
        pkgs = {
            "data.zip": self.pack("data.zip", [("data/raw/test.csv", b"a,b\n1,2\n"), ("data_manifest.csv", b"meta")]),
            "models.zip": self.pack("models.zip", [("models/final/model.json", b"model")]),
            "outputs.zip": self.pack("outputs.zip", [("outputs/final/run_summary.json", b"result"),("predictions_self_test.csv", b"rank")]),
        }
        self.assertEqual(m.install_archives(self.root, pkgs), (5,0,0))
        self.assertEqual(m.install_archives(self.root, pkgs), (0,5,0))
    def test_preserve_conflict_and_abort_before_copy(self):
        target = self.root / "data_manifest.csv"
        target.write_bytes(b"local")
        pkgs = {"data.zip": self.pack("data.zip", [("data/raw/new.txt", b"new"), ("data_manifest.csv", b"old")])}
        with self.assertRaisesRegex(ValueError, "덮어쓰지"):
            m.install_archives(self.root, pkgs)
        self.assertEqual(target.read_bytes(), b"local")
        self.assertFalse((self.root / "data/raw/new.txt").exists())
    def test_known_checkout_crlf_and_bom(self):
        target = self.root / "data_manifest.csv"
        target.write_bytes(b"\xef\xbb\xbfa,b\r\n1,2\r\n")
        self.assertEqual(m.install_archives(self.root, {"data.zip": self.pack("data.zip", [("data_manifest.csv", b"a,b\n1,2\n")])}), (0,0,1))
        self.assertTrue(target.read_bytes().startswith(b"\xef\xbb\xbf"))
    def test_raw_data_eol_not_silently_accepted(self):
        target = self.root / "data/raw/a.csv"
        target.parent.mkdir(parents=True)
        target.write_bytes(b"a\r\n")
        with self.assertRaises(ValueError):
            m.install_archives(self.root, {"data.zip": self.pack("data.zip", [("data/raw/a.csv", b"a\n")])})
    def test_path_traversal_and_disallowed_root(self):
        for name in ("../evil.txt", "data/../../evil.txt", "/data/file", "data\\evil.txt", "src/run_pipeline.py", "data/CON", "data"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                m.install_archives(self.root, {"data.zip": self.pack("data.zip", [(name,b"x")])})
        self.assertEqual(list(self.root.iterdir()), [])
    def test_symlink_entry(self):
        info = ZipInfo("data/link")
        info.create_system = 3
        info.external_attr = 0o120777 << 16
        with self.assertRaises(ValueError):
            m.install_archives(self.root, {"data.zip": self.pack("data.zip", [(info,b"../outside")])})
    def test_existing_symlink(self):
        outside = self.cache / "outside"
        outside.mkdir()
        try:
            (self.root / "data").symlink_to(outside, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("Symlink creation is unavailable on this host")
        with self.assertRaises(ValueError):
            m.install_archives(self.root, {"data.zip": self.pack("data.zip", [("data/a.txt",b"x")])})
        self.assertFalse((outside / "a.txt").exists())
    def test_case_collision(self):
        with self.assertRaisesRegex(ValueError, "중복"):
            m.install_archives(self.root, {"data.zip": self.pack("data.zip", [("data/A.csv",b"x"),("data/a.csv",b"y")])})
        self.assertEqual(list(self.root.iterdir()), [])
    def test_ancestor_collision(self):
        with self.assertRaises(ValueError):
            m.install_archives(self.root, {"data.zip": self.pack("data.zip", [("data/x/z.csv",b"x"),("data/x",b"y")])})
        self.assertEqual(list(self.root.iterdir()), [])
    def test_reuse_and_reject_bad_digest(self):
        p = self.pack("data.zip", [("data/a.txt",b"x")])
        h = m.sha256(p)
        self.assertEqual(m.get_archive(self.cache, "data.zip", h), p)
        with self.assertRaisesRegex(ValueError, "SHA-256 불일치"):
            m.get_archive(self.cache, "data.zip", "0"*64)
        self.assertEqual(m.sha256(p), h)
    def test_download_verified_then_cached(self):
        content = b"mock archive bytes"
        h = hashlib.sha256(content).hexdigest()
        with patch.object(m, "urlopen", return_value=io.BytesIO(content)):
            path = m.get_archive(self.cache, "models.zip", h)
        self.assertEqual(path.read_bytes(), content)
        self.assertEqual(len(list(self.cache.iterdir())), 1)
    def test_failed_download_cleanup(self):
        with patch.object(m, "urlopen", return_value=io.BytesIO(b"wrong")):
            with self.assertRaises(ValueError):
                m.get_archive(self.cache, "models.zip", "0"*64)
        self.assertEqual(list(self.cache.iterdir()), [])

if __name__ == "__main__":
    unittest.main(verbosity=2)
