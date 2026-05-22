# Research: sources/base-system/btrfs-progs/crypto/hash-vectest.c

## Purpose
Vector-based correctness test program for CRC32C, XXH64, SHA256, and BLAKE2b-256 across CPU/provider variants.

## Important symbols/config
- Data models: `hash_testvec`, `hash_testspec`.
- Embedded vectors include short and long (1023-byte) cases for SHA256/BLAKE2b.
- `test_spec` matrix enumerates named backends (ref, ISA-specific, and external providers).
- `test_hash()` handles CPU feature checks, provider gating (`backend == 1` skip), digest compare/report.

## Dependencies
- `crypto/hash.h`, `common/cpu-utils.h`, `common/messages.h`.

## Integration role
- Primary regression checker for hash output equivalence regardless of acceleration/provider.

## Risks
- Mismatch output is printed but test process does not aggregate failures into nonzero exit in all mismatch paths.
- Embedded long vectors are hard to maintain manually.

## Study notes
- Useful for validating runtime dispatch changes; run on hosts with differing ISA support for better coverage.
