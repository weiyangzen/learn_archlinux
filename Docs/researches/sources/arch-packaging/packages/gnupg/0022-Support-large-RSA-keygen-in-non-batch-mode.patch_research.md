# Research: sources/arch-packaging/packages/gnupg/0022-Support-large-RSA-keygen-in-non-batch-mode.patch

## Purpose
Permit large RSA (up to 8192) key generation outside `--batch` when `--enable-large-rsa` is set.

## Important Symbols/Config
- `g10/keygen.c:get_keysize_range` sets max RSA size to 8192 when `opt.flags.large_rsa == 1`.
- `doc/gpg.texi` removes batch-only wording.
- Adds regression test in `tests/openpgp/quick-key-manipulation.scm` for `--quick-generate-key ... rsa8192`.

## Dependencies
- Build uses `--enable-large-secmem` (configured in `PKGBUILD`).

## Integration Role
Aligns CLI behavior with configured large-RSA capability for interactive/non-batch workflows.

## Risks
- 8192-bit operations are expensive and may impact UX/performance.

## Study Notes
- Packaging already opts into prerequisite configure flag, so patch is actionable here.
