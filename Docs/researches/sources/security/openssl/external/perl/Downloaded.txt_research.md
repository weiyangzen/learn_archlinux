# Research: sources/security/openssl/external/perl/Downloaded.txt

Source group: `group-027011-b96aeab5ebb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/external/perl/Downloaded.txt`

- **Purpose**: Provenance ledger for third-party Perl modules vendored into OpenSSL’s source tree under `external/perl/`.
- **Important symbols/configuration**:
  - Declares policy: only “useful” non-core Perl modules may be bundled, kept unmodified, with original copyright/license.
  - Records one concrete artifact:
    - Module/version: `Text::Template 1.56`
    - Source URL: `https://cpan.metacpan.org/authors/id/M/MS/MSCHOUT/Text-Template-1.56.tar.gz`
- **Dependencies**: Documents dependency on CPAN-distributed `Text::Template` (non-core Perl module).
- **Integration role**: Acts as audit/compliance metadata for vendored Perl dependencies, supporting traceability and reproducibility of source origins.
- **Risks**:
  - Staleness: pinned to an older module version unless maintained.
  - Supply-chain trust is historical; integrity verification details (hash/signature) are not shown here.
  - “Unmodified” claim requires external verification against upstream tarball if high assurance is needed.
- **Study notes**:
  - Pair with license files and actual vendored contents to validate compliance.
  - Confirm whether build tooling still requires `Text::Template` and whether version pinning is intentional.

## `sources/security/openssl/external/perl/MODULES.txt`

- **Purpose**: Minimal manifest of bundled Perl module directories included in-tree.
- **Important symbols/configuration**:
  - Single entry: `Text-Template-1.56/lib`
  - Encodes expected path for module lookup/staging in this subtree.
- **Dependencies**: Declares local vendored dependency layout for `Text::Template` library files.
- **Integration role**: Likely consumed by packaging/build helper scripts to locate module paths without relying on system Perl module installation.
- **Risks**:
  - Fragile if directory naming/version changes without updating this manifest.
  - No checksum/version metadata beyond path string; weak for integrity/audit by itself.
- **Study notes**:
  - Cross-check with Perl invocation paths in OpenSSL build scripts to see exactly how this manifest is used.
  - Verify path exists and matches the version documented in `Downloaded.txt` for consistency.

