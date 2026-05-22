# Research: sources/arch-packaging/packages/gnupg/0023-gpg-Verify-Text-mode-Signatures-over-binary-Literal-.patch

## Purpose
Fix verification of text-mode signatures over binary literal data by normalizing line endings to CRLF during digesting when signature class is text.

## Important Symbols/Config
- `g10/filter.h`: adds `textmode` and `seen_cr` to `md_filter_context_t`.
- `g10/mainproc.c`: sets `mfx.textmode` when signature class `0x01` detected.
- `g10/mdfilter.c` and `g10/plaintext.c`: conditional CRLF normalization on hashing path.
- Adds regression test set `tests/openpgp/issue7539*` and wires into `Makefile.am`.

## Dependencies
- Signature class handling in packet processing.
- Digest filter state lifecycle.

## Integration Role
Improves standards interoperability for uncommon but valid packet/signature combinations.

## Risks
- Mixed-signature-class edge cases still noted as unresolved by patch author.

## Study Notes
- Bug reference `7539`; patch explicitly scoped as incremental improvement.
