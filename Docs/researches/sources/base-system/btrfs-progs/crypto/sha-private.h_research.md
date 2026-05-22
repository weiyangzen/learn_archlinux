# Research: sources/base-system/btrfs-progs/crypto/sha-private.h

## Purpose
Internal macro definitions for SHA boolean functions used by SHA-224/256 implementation.

## Important symbols/config
- `SHA_Ch`, `SHA_Maj`, and `SHA_Parity`.
- Optional `USE_MODIFIED_MACROS` swaps in algebraically equivalent forms.

## Dependencies
- Consumed by `sha224-256.c`.

## Integration role
- Encapsulates core logical primitives to keep the main SHA file concise and tunable.

## Risks
- Macro changes can affect constant-time characteristics and optimizer behavior.

## Study notes
- Keep macro equivalence proofs documented if variants are changed for performance reasons.
