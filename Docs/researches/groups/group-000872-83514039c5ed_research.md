# Group Research Trace: group-000872-83514039c5ed

## Scope summary
This group covers the `sources/base-system/btrfs-progs/crypto/` subtree focused on hash primitives, SIMD/ISA acceleration, runtime dispatch, and validation tools.

## Technical synthesis
- BLAKE2b uses a reference implementation with runtime function-pointer dispatch to SSE2/SSE4.1/AVX2 compressors.
- CRC32C uses layered fallback and x86 acceleration (SSE4.2 + PCLMUL assembly), with alignment-sensitive entry behavior.
- SHA-224/256 uses reference logic with optional SHA-NI block acceleration.
- `hash.c` unifies algorithm entry points and supports multiple external crypto providers, but provider branches show lifecycle/error-handling inconsistencies.
- Test tooling is split between correctness vectors (`hash-vectest.c`) and performance profiling (`hash-speedtest.c`).

## Per-file docs written
- `Docs/researches/sources/base-system/btrfs-progs/crypto/blake2-config.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/blake2-impl.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/blake2.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/blake2b-avx2.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/blake2b-load-avx2-simple.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/blake2b-load-avx2.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/blake2b-load-sse2.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/blake2b-load-sse41.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/blake2b-ref.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/blake2b-round.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/blake2b-sse2.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/blake2b-sse41.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/crc32c-pcl-intel-asm_64.S_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/crc32c.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/crc32c.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/hash-speedtest.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/hash-vectest.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/hash.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/hash.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/sha-private.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/sha.h_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/sha224-256.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/sha256-x86.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/xxhash.c_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/crypto/xxhash.h_research.md`
