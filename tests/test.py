#!/usr/bin/env python3
import json
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "pkg-receipt-auditor"

with tempfile.TemporaryDirectory() as temp:
    base = Path(temp)
    (base / "bin").mkdir()
    (base / "bin" / "present").write_text("hello", encoding="utf-8")
    manifest = base / "receipt.txt"
    manifest.write_text("bin\nbin/present\nbin/missing\n../escape\n", encoding="utf-8")
    result = subprocess.run(
        [str(TOOL), "--manifest", str(manifest), "--root", str(base), "--format", "json", "--show", "all"],
        check=True, capture_output=True, text=True,
    )
    data = json.loads(result.stdout)
    assert data["summary"] == {
        "recorded": 4, "present": 2, "missing": 1, "files": 1,
        "directories": 1, "bytes": 5, "unsafe_paths": 1,
    }
    assert any(row["state"] == "unsafe" for row in data["paths"])
    assert not (base.parent / "escape").exists()

version = subprocess.run([str(TOOL), "--version"], check=True, capture_output=True, text=True)
assert "0.1.0" in version.stdout
print("PASS: fixture audit, path guard, byte count, and CLI version")
