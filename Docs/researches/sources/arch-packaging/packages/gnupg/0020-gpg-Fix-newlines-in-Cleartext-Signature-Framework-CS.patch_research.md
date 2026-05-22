# Research: sources/arch-packaging/packages/gnupg/0020-gpg-Fix-newlines-in-Cleartext-Signature-Framework-CS.patch

## Purpose
Correct Cleartext Signature Framework newline handling so signed material and verified output align with RFC expectations.

## Important Symbols/Config
- `g10/armor.c`: trims final pre-signature newline/trailing whitespace from synthetic literal packet.
- `g10/plaintext.c`: reworks cleartext hashing newline logic.
- `g10/textfilter.c`: digests each logical newline properly and always emits structural newline before signature block.
- `tests/openpgp/clearsig.scm`: strengthens identity checks and edge cases.

## Dependencies
- Cleartext parse/filter/hash pipeline.
- Tests depending on exact text round-tripping.

## Integration Role
Fixes spurious newline discrepancies in clear-signed generation/verification output.

## Risks
- Line-ending handling is subtle; regressions possible on unusual CR/LF combinations.

## Study Notes
- References RFC4880/RFC9580 section 7.1 behavior.
