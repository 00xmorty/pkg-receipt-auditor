# Security Policy

## Supported version

The latest release receives security fixes.

## Reporting

Open a GitHub issue without private paths, package ids, hostnames, or other sensitive output. For sensitive reports, use GitHub's private vulnerability reporting if enabled.

## Security boundary

Package Receipt Auditor is read-only. It never deletes files, forgets receipts, invokes `sudo`, follows symlinks for measurement, evaluates shell text, or contacts a network service. Output may still expose local paths; review and redact it before sharing.
