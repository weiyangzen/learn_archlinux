# Research: sources/arch-packaging/packages/gnupg/0001-gpg-accept-subkeys-with-a-good-revocation-but-no-sel.patch

## Purpose
Fix import logic so a valid subkey revocation can be accepted even when subkey binding self-signature is absent.

## Important Symbols/Config
- Touches `g10/import.c:chk_self_sigs`.
- Sets `NODE_GOOD_SELFSIG` when valid revocation is encountered.

## Dependencies
- GnuPG keyblock/node flag semantics during import.

## Integration Role
Supports incomplete certificate update flows; paired with follow-up import tests/patches.

## Risks
- Broadening acceptance criteria may allow edge-case malformed cert material to pass farther into import pipeline.

## Study Notes
- Bug reference: `GnuPG-Bug-id: 4393`.
