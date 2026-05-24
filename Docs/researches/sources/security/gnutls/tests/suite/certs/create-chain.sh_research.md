# Research: sources/security/gnutls/tests/suite/certs/create-chain.sh

Source group: `group-026737-3f382f84e02b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/tests/suite/certs/create-chain.sh`

### Purpose
Generates a synthetic X.509 chain for GnuTLS test use, including:
- one root CA (`CA-0`)
- zero or more intermediate CAs (`CA-i`)
- one leaf/server cert (`server-LAST`)
- one CRL for the root
- a concatenated `out/chain` PEM bundle

`NUM` controls chain length and is required (`usage: $0 number`).

### Important symbols / configuration
- `CERTTOOL`: path to `certtool` binary (override via env).
- `OUTPUT=out`, `TEMPLATE=tmpl`: output dir and temporary template file.
- `LAST=NUM-1`: final index becomes server cert.
- Key algorithm settings:
  - `KEY_TYPE_ROOT` defined but not actually used.
  - `KEY_TYPE_SUBCA`: RSA-PSS (2048, SHA-256, salt 64).
  - `KEY_TYPE`: ECDSA `secp521r1` (used for root and leaf).
- Template fields used:
  - CA certs: `ca`, `cert_signing_key`, `crl_signing_key`/`signing_key`
  - leaf: `dns_name=localhost`, `signing_key`, `encryption_key`
  - all: `expiration_days = -1`

### Dependencies
- POSIX shell (`/bin/sh`), `expr`, `cat`, `rm`, `mkdir`.
- GnuTLS `certtool` with support for ECDSA/RSA-PSS/CRL generation.
- Writable working directory (creates `out/` and `tmpl` in cwd).

### Integration role
- Test fixture generator under `tests/suite/certs`.
- Produces deterministic file naming (`CA-i`, `server-i`) for downstream test scripts.
- Builds `out/chain` by concatenating certs from leaf to root (server first, then issuers).

### Risks / quirks
- `KEY_TYPE_ROOT` appears dead/unused; root currently uses `KEY_TYPE` (ECDSA), not its own variable.
- Mixed algorithms across chain (ECDSA root/leaf, RSA-PSS intermediates) may intentionally stress compatibility, but can surprise consumers.
- `expiration_days = -1` may rely on certtool-specific semantics and could behave differently across versions.
- `tmpl` is reused/mutated in-place; easy to misread and fragile if future edits append unintended fields.
- Some commands run with debug `-d 4`; stderr suppression is inconsistent.
- No `set -e`; failures may continue and yield partial artifacts.

### Study notes
- If validating chain consumers, check whether they expect leaf-first bundle order (`out/chain` is leaf→root).
- Confirm intended key-policy design: either remove `KEY_TYPE_ROOT` or use it for root generation.
- For robust automation, consider explicit error handling and separate template files per cert type.

