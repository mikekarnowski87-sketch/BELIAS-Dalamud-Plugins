"""Validate the public release feed; no game code or secrets are required."""
import hashlib
import json
import re
import stat
import sys
import zipfile
from pathlib import Path, PurePosixPath

BASE = "https://raw.githubusercontent.com/mikekarnowski87-sketch/BELIAS-Dalamud-Plugins/main/"
ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("InternalName", "AssemblyVersion", "DalamudApiLevel")
MAX_ZIP = 50 * 1024 * 1024

def require(condition, message):
    if not condition:
        raise ValueError(message)

def no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "Duplicate JSON key: " + key)
        result[key] = value
    return result

def read_json(data):
    return json.loads(data, object_pairs_hook=no_duplicates)

def check_package(root, entry, version_key, api_key, link_keys):
    name = entry["InternalName"]
    version = entry[version_key]
    api = entry[api_key]
    require(isinstance(version, str) and re.fullmatch(r"[0-9]+(?:\.[0-9]+){3}", version), "Invalid four-part version")
    require(type(api) is int and api > 0, "Invalid API level")
    rel = f"releases/{name}/{version}/latest.zip"
    for key in link_keys:
        require(entry.get(key) == BASE + rel, f"Unexpected download URL: {key}")
    package = root / rel
    require(package.is_file() and not package.is_symlink(), f"Package absent: {rel}")
    require(package.stat().st_size <= MAX_ZIP, "Archive too large")
    expected = package.with_name("latest.zip.sha256").read_text(encoding="ascii").strip()
    require(re.fullmatch(r"[a-f0-9]{64}", expected), "Expected a SHA256 hex digest")
    require(hashlib.sha256(package.read_bytes()).hexdigest() == expected, "SHA256 mismatch")
    with zipfile.ZipFile(package) as archive:
        seen = set()
        for item in archive.infolist():
            path = PurePosixPath(item.filename)
            require(not path.is_absolute() and ".." not in path.parts and "\\" not in item.filename and ":" not in item.filename, "Unsafe ZIP path")
            require(item.filename.casefold() not in seen, "Duplicate ZIP path")
            seen.add(item.filename.casefold())
            require(not stat.S_ISLNK(item.external_attr >> 16), "ZIP symlink forbidden")
            require(path.suffix.lower() not in {".cs", ".csproj", ".sln", ".pdb", ".key", ".pfx", ".pem", ".env"}, "Source, symbols or secret file in package")
        require(sum(x.file_size for x in archive.infolist()) <= 4 * MAX_ZIP, "Uncompressed package too large")
        require(archive.testzip() is None, "ZIP CRC check failed")
        require(f"{name}.dll" in archive.namelist() and f"{name}.json" in archive.namelist(), "DLL and manifest must be at ZIP root")
        require(archive.read(f"{name}.dll")[:2] == b"MZ", "Missing PE header")
        manifest = read_json(archive.read(f"{name}.json"))
        require(manifest.get("InternalName") == name, "InternalName mismatch")
        require(manifest.get("AssemblyVersion") == version, "Version mismatch")
        require(manifest.get("DalamudApiLevel") == api, "API mismatch")
        require(isinstance(manifest.get("Tags"), list) and bool(manifest["Tags"]), "Missing manifest tags")

def validate(root=ROOT):
    entries = read_json((root / "pluginmaster.json").read_bytes())
    require(isinstance(entries, list), "Repository must be a JSON array")
    names = set()
    for entry in entries:
        require(isinstance(entry, dict), "Invalid entry")
        name = entry.get("InternalName")
        require(isinstance(name, str) and re.fullmatch(r"[A-Za-z0-9_]+", name), "Invalid InternalName")
        require(name.casefold() not in names, "Duplicate InternalName")
        names.add(name.casefold())
        for field in ("Author", "Name", "Description", "Punchline", "ApplicableVersion"):
            require(isinstance(entry.get(field), str) and entry[field].strip(), f"Missing {field}")
        check_package(root, entry, "AssemblyVersion", "DalamudApiLevel", ("DownloadLinkInstall", "DownloadLinkUpdate"))
        if entry.get("TestingAssemblyVersion") is not None:
            check_package(root, entry, "TestingAssemblyVersion", "TestingDalamudApiLevel", ("DownloadLinkTesting",))
    return len(entries)

if __name__ == "__main__":
    try:
        count = validate()
        print(f"PASS: {count} published entries; structure and package integrity checked.")
    except (ValueError, KeyError, TypeError, OSError, zipfile.BadZipFile) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
