# Research: sources/security/openssl/test/recipes/95-test_external_rpki-client-portable_data/rpki-client-portable.sh

Source group: `group-027217-41a06618e8cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/95-test_external_rpki-client-portable_data/rpki-client-portable.sh`

**Purpose**
- End-to-end external compatibility test script: downloads `rpki-client`, verifies its release signature, applies a local portability patch, then builds and runs its tests against the current OpenSSL build tree.

**Important Symbols / Configuration**
- `#!/bin/sh -ex`: fail fast and echo commands.
- `LDFLAGS`, `CFLAGS`: point include/lib paths to `"$BLDTOP"` and `"$SRCTOP"` so `rpki-client` links to the in-tree OpenSSL, not system OpenSSL.
- `WGET_OPTS='--no-check-certificate'`: disables TLS cert validation for downloads.
- `RPKI_TARBALL`, `RPKI_DOWNLOAD_URL`: expected environment-provided artifact name and URL.
- Inline `gpg --import` public key and `gpg --verify ...`: enforces signed tarball verification before build.
- `./configure --with-openssl-cflags=... --with-openssl-ldflags=...`: explicit OpenSSL integration.
- `make`, `make check`: compile and run upstream test suite.

**Patch Content (key integration logic)**
- `ip.c` patch:
  - switches `length` from `int` to `size_t`.
  - uses `ASN1_STRING_length` + direct `flags` path when `ASN1_STRING_FLAG_BITS_LEFT` exists.
  - otherwise falls back to `ASN1_BIT_STRING_get_length(abs, &length, &unused)`.
- `ccr.c` patch:
  - conditionally sets bit-string flags for unused bits.
  - guard macro shown as `ASN1_STRING_FLAGS_BITS_LEFT` (note plural `FLAGS`) while assignment uses `ASN1_STRING_FLAG_BITS_LEFT`.

**Dependencies**
- External tools: `wget`, `tar`, `gpg`, `patch`, compiler toolchain, `make`.
- Build env variables: at least `BLDTOP`, `SRCTOP`, `RPKI_TARBALL`, `RPKI_DOWNLOAD_URL`.
- Network access to OpenBSD CDN (or configured mirror).

**Integration Role in OpenSSL**
- Validates real-world consumer compatibility (RPKI software) against OpenSSL changes, especially ASN.1 BIT STRING API/structure behavior.
- Acts as a regression detector for OpenSSL API/ABI shifts that break external projects.

**Risks / Fragility**
- Live network dependency and remote artifact availability can make tests flaky.
- `--no-check-certificate` weakens transport security; integrity relies mainly on GPG signature verification.
- Hardcoded inline signing key must stay current; key rotation will break verification.
- Macro-name mismatch risk in patch (`ASN1_STRING_FLAGS_BITS_LEFT` vs `ASN1_STRING_FLAG_BITS_LEFT`) may disable intended code path depending on headers.

**Study Notes**
- This recipe is a good reference for how OpenSSL tests external portability with patch-on-fetch workflows.
- The ASN.1 bit-string handling patch highlights compatibility strategy between direct struct-flag access and accessor APIs.

