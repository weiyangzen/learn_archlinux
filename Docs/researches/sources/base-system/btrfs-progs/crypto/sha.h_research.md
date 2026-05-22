# Research: sources/base-system/btrfs-progs/crypto/sha.h

## Purpose
Public API/types for SHA-224/SHA-256 and HMAC contexts (RFC 6234-derived interface).

## Important symbols/config
- Error enum: `shaSuccess`, `shaNull`, `shaInputTooLong`, `shaStateError`, `shaBadParam`.
- Size constants and `SHAversion` enum.
- Context structs: `SHA256Context`, `SHA224Context` alias, `USHAContext`, `HMACContext`.
- API prototypes for reset/input/finalbits/result for SHA224/256, plus HMAC APIs.
- Accelerator hook: `sha256_init_accel()` and exported `sha256_process_x86()`.

## Dependencies
- `<stdint.h>`.

## Integration role
- Contract used by `hash.c` builtin SHA path and by optimized SHA extension implementation.

## Risks
- API uses `unsigned int` lengths, constraining direct handling of very large streaming chunks per call.

## Study notes
- This is a partial SHA family surface (224/256 only in this tree segment), tailored to current btrfs-progs needs.
