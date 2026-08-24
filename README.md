# Package Receipt Auditor

A tiny, read-only CLI that explains what a macOS Installer package receipt records, how many recorded paths still exist, and the observed size of regular files. It turns a risky uninstall question into an evidence-gathering step.

It does **not** uninstall files, call `pkgutil --forget`, decide that a path is safe to remove, or change the Mac.

## Run

Requires macOS and Python 3.9+; no third-party dependencies.

```sh
git clone https://github.com/00xmorty/pkg-receipt-auditor.git
cd pkg-receipt-auditor
pkgutil --pkgs | tail
./pkg-receipt-auditor --package com.example.package
```

Show missing receipt paths or emit machine-readable output:

```sh
./pkg-receipt-auditor --package com.example.package --show missing
./pkg-receipt-auditor --package com.example.package --format json --show all
```

Portable fixture mode is useful for CI and demonstrations:

```sh
printf 'bin/tool\nshare/doc.txt\n' > receipt.txt
./pkg-receipt-auditor --manifest receipt.txt --root /tmp/example --show all
```

## What it reports

- receipt package id and install base
- recorded, present, and missing path counts
- observed bytes for regular files (not recursive directory usage)
- absolute or parent-traversing receipt paths as unsafe

## Safety

- strictly read-only: no delete, uninstall, receipt-forget, repair, or apply mode
- no `sudo`, network access, telemetry, package installation, or shell evaluation
- paths come from local receipt metadata; redact package ids and paths before sharing output
- unsafe absolute or `..` paths are counted but never inspected

## Limitations

- A package receipt is historical evidence, not an uninstall manifest.
- Files may be modified, shared, generated later, protected by SIP, or owned by another package. **Never delete paths solely from this report.**
- Byte totals include only currently present regular files and do not recurse into directories.
- Symlink sizes describe the link itself; this tool does not follow links while measuring.
- `pkgutil` and live package mode are macOS-only. Fixture mode works on macOS and Linux.
- The tool does not calculate shared ownership across all installed receipts.

Use the vendor's uninstaller or documented removal instructions. Back up before any manual cleanup.

## Test

```sh
python3 tests/test.py
```

CI runs syntax, unit/smoke tests, and a portable real-path audit on macOS and Linux with Python 3.9 and 3.13.

## License

MIT. See [LICENSE](LICENSE).
