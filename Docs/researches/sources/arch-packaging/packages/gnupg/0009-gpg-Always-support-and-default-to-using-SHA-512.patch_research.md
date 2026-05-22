# Research: sources/arch-packaging/packages/gnupg/0009-gpg-Always-support-and-default-to-using-SHA-512.patch

## Purpose
Make SHA-512 mandatory/always-supported and switch default digest selection toward SHA-512 (except older compatibility modes).

## Important Symbols/Config
- `configure.ac`: removes ability to disable SHA-512.
- `g10/main.h`: `DEFAULT_DIGEST_ALGO` now:
  - SHA1 for `PGP7||RFC2440`
  - SHA256 for `PGP8`
  - SHA512 otherwise.
- `g10/misc.c`: maps SHA512 unconditionally.

## Dependencies
- Libgcrypt digest availability.
- Compliance mode macros in options.

## Integration Role
Establishes stronger modern hash baseline across signatures/preferences.

## Risks
- Could affect interoperability with very old non-compliant tooling.

## Study Notes
- Precedes preference-order patch `0010`.
