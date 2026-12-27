import hashlib
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from validate_release import BASE, validate

class ReleaseChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.feed = self.root / "pluginmaster.json"
        self.package = self.root / "releases/Animorph/0.2.0.1/latest.zip"
        self.package.parent.mkdir(parents=True)
        self.manifest = {"InternalName": "Animorph", "AssemblyVersion": "0.2.0.1", "DalamudApiLevel": 15, "Tags": ["posing"]}
        self.entry = dict(self.manifest, Author="BELIAS SIGNATURE", Name="ANIMORPH SIGNATURE", Description="Fixture", Punchline="Fixture", ApplicableVersion="any",
                          DownloadLinkInstall=BASE+"releases/Animorph/0.2.0.1/latest.zip", DownloadLinkUpdate=BASE+"releases/Animorph/0.2.0.1/latest.zip")
        self.write_package()
        self.write_feed([self.entry])

    def write_feed(self, entries):
        self.feed.write_text(json.dumps(entries), encoding="utf-8")

    def write_package(self, extra=None):
        with zipfile.ZipFile(self.package, "w") as archive:
            # Synthetic fixture, NEVER a distributable plugin.
            archive.writestr("Animorph.dll", b"MZ fixture only")
            archive.writestr("Animorph.json", json.dumps(self.manifest))
            if extra:
                archive.writestr(extra, "fixture")
        self.package.with_name("latest.zip.sha256").write_text(hashlib.sha256(self.package.read_bytes()).hexdigest(), encoding="ascii")

    def test_empty(self):
        self.write_feed([])
        self.assertEqual(validate(self.root), 0)

    def test_valid_fixture(self):
        self.assertEqual(validate(self.root), 1)

    def test_missing_package(self):
        self.package.unlink()
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_bad_hash(self):
        self.package.with_name("latest.zip.sha256").write_text("0"*64)
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_version_mismatch(self):
        self.manifest["AssemblyVersion"] = "0.1.0.0"
        self.write_package()
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_source_leak(self):
        self.write_package("Plugin.cs")
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_path_escape(self):
        self.write_package("../outside")
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_wrong_url(self):
        self.entry["DownloadLinkUpdate"] = "https://example.com/latest.zip"
        self.write_feed([self.entry])
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_duplicate_plugin(self):
        self.write_feed([self.entry, self.entry])
        with self.assertRaises(ValueError):
            validate(self.root)

if __name__ == "__main__":
    unittest.main()
