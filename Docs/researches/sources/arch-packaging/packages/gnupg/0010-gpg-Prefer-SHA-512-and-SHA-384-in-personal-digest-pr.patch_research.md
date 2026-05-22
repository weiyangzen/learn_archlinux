# Research: sources/arch-packaging/packages/gnupg/0010-gpg-Prefer-SHA-512-and-SHA-384-in-personal-digest-pr.patch

## Purpose
Reorder advertised personal digest preferences to prefer SHA-512 then SHA-384 over SHA-256.

## Important Symbols/Config
- `g10/keygen.c:keygen_set_std_prefs` modifies personal hash preference emission order (`H10`, `H9`, `H8`).

## Dependencies
- Hash capability checks via `openpgp_md_test_algo`.

## Integration Role
Aligns personal digest preference ordering with modern stronger/faster-on-64-bit policy.

## Risks
- Peers may pick different digest than before, changing signature/hash algorithm distribution.

## Study Notes
- Works with `0009` to align defaults and advertised capabilities.
