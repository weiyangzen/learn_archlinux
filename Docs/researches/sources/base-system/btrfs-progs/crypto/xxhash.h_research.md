# Research: sources/base-system/btrfs-progs/crypto/xxhash.h

## Purpose
Single-header xxHash library containing public API declarations and optional in-header implementation (v0.8.1).

## Important symbols/config
- Public APIs include `XXH32` and `XXH64` families, canonical conversion helpers, version query.
- Compile/visibility controls: `XXH_INLINE_ALL`, `XXH_PRIVATE_API`, `XXH_STATIC_LINKING_ONLY`, `XXH_IMPLEMENTATION`, `XXH_NAMESPACE`.
- Tuning knobs: `XXH_FORCE_MEMORY_ACCESS`, `XXH_SIZE_OPT`, `XXH_FORCE_ALIGN_CHECK`, `XXH_NO_INLINE_HINTS`, `XXH_CPU_LITTLE_ENDIAN`.
- Portability helpers for compiler attributes, rotation/byteswap intrinsics, alignment-safe reads.
- Streaming state structs exposed only under static-linking/implementation modes.
- In this tree snapshot, implementation section includes full XXH64 logic (primes, rounds, finalize, endian/align paths).

## Dependencies
- Standard C headers (`stddef.h`, `stdint.h`, `string.h`, `limits.h`) and compiler builtins/intrinsics where available.

## Integration role
- Backing non-cryptographic hash (`XXH64`) used by `hash_xxhash` in `hash.c`.

## Risks
- Large configurable header increases risk of ODR/symbol conflicts if macros differ across translation units.
- Performance and behavior can vary by compile-time tuning macros and architecture assumptions.

## Study notes
- Treat macro configuration as part of ABI/perf contract; document chosen flags in build system for reproducibility.
