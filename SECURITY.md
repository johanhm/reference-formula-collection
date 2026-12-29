# Security and integrity

## Report an issue
For suspected vulnerabilities in the build tooling, report privately through the repository's [Security tab](https://github.com/johanhm/reference-formula-collection/security) if GitHub private vulnerability reporting is enabled. Otherwise ask the maintainer to establish a private channel via the public issue tracker (do not put exploit details, credentials or sensitive data in a public issue).

For mathematical or scientific errata, use the public issue tracker with a chapter/panel ID and verification source.

## Supported scope
The current source on `master` is the actively maintained reference. Older commits and artifacts are historical snapshots. CI requests read-only repository permissions and pins its compiler wheel and actions. Verify artifact integrity with `sha256sum -c SHA256SUMS`.

This is educational reference material, not a certified engineering design standard. Do not rely solely on it for safety-critical design, operation, legal compliance or medical applications.
