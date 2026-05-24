# Folder Research: sources/base-system/btrfs-progs/crypto

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 25
- Recursive files: 25
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/crypto/blake2-config.h`

- Status: `OK`
- Compile-time CPU feature normalization for BLAKE2 SIMD backends.
- - `HAVE_SSE2`, `HAVE_SSSE3`, `HAVE_SSE41`, `HAVE_AVX`, `HAVE_AVX2`, `HAVE_XOP` are derived from compiler predefined macros.

### `sources/base-system/btrfs-progs/crypto/blake2-impl.h`

- Status: `OK`
- Low-level helpers for endian-safe loads/stores, rotations, and secure zeroization used by BLAKE2 code.
- - `BLAKE2_INLINE` portability macro for C89/C99/MSVC/GCC.

### `sources/base-system/btrfs-progs/crypto/blake2.h`

- Status: `OK`
- Public API and ABI structures for BLAKE2b hashing and accelerator hooks.
- - Constants: `BLAKE2B_BLOCKBYTES`, `BLAKE2B_OUTBYTES`, `BLAKE2B_KEYBYTES`, `BLAKE2B_SALTBYTES`, `BLAKE2B_PERSONALBYTES`.

### `sources/base-system/btrfs-progs/crypto/blake2b-avx2.c`

- Status: `OK`
- AVX2-accelerated BLAKE2b compression function implementation.
- - Enabled under `HAVE_AVX2`.

### `sources/base-system/btrfs-progs/crypto/blake2b-load-avx2-simple.h`

- Status: `OK`
- Simple AVX2 message permutation macros for BLAKE2b rounds using `_mm256_set_epi64x`.
- - Defines `BLAKE2B_LOAD_MSG_<round>_<step>(b0)` for rounds 0..11.

### `sources/base-system/btrfs-progs/crypto/blake2b-load-avx2.h`

- Status: `OK`
- High-performance AVX2 shuffle/blend-based BLAKE2b message schedule macros.
- - Defines `BLAKE2B_LOAD_MSG_<round>_<step>` using unpack/alignr/blend/shuffle operations.

### `sources/base-system/btrfs-progs/crypto/blake2b-load-sse2.h`

- Status: `OK`
- SSE2 message schedule macros for BLAKE2b compression.
- - Provides `LOAD_MSG_<round>_<step>(b0,b1)` for rounds 0..11.

### `sources/base-system/btrfs-progs/crypto/blake2b-load-sse41.h`

- Status: `OK`
- SSE4.1/SSSE3 optimized message schedule macros for BLAKE2b rounds.
- - Defines `LOAD_MSG_<round>_<step>(b0,b1)` using `_mm_unpack*`, `_mm_alignr_epi8`, `_mm_blend_epi16`, and shuffles.

### `sources/base-system/btrfs-progs/crypto/blake2b-ref.c`

- Status: `OK`
- Primary BLAKE2b implementation: reference compressor, streaming API, keyed init, and runtime SIMD dispatch.
- - Constants: `blake2b_IV`, `blake2b_sigma`.

### `sources/base-system/btrfs-progs/crypto/blake2b-round.h`

- Status: `OK`
- Shared SIMD round/diagonalization macro framework for SSE2/SSE4.1 BLAKE2b compressors.
- - Load/store helpers (`LOADU`, `STOREU`) and rotate abstraction `_mm_roti_epi64`.

### `sources/base-system/btrfs-progs/crypto/blake2b-sse2.c`

- Status: `OK`
- SSE2-accelerated BLAKE2b compression implementation.
- - Enabled under `HAVE_SSE2`.

### `sources/base-system/btrfs-progs/crypto/blake2b-sse41.c`

- Status: `OK`
- SSE4.1-accelerated BLAKE2b compression implementation.
- - Enabled under `HAVE_SSE41`.

### `sources/base-system/btrfs-progs/crypto/crc32c-pcl-intel-asm_64.S`

- Status: `OK`
- x86_64 assembly implementation of fast CRC32C using interleaved `crc32*` plus PCLMUL reduction.
- - Exported symbol: `crc_pcl`.

### `sources/base-system/btrfs-progs/crypto/crc32c.c`

- Status: `OK`
- CRC32C implementation hub: reference table path plus x86 runtime-accelerated backends.
- - Dispatch pointer: `crc32c_impl` initialized to `crc32c_ref`.

### `sources/base-system/btrfs-progs/crypto/crc32c.h`

- Status: `OK`
- Public CRC32C interface used across the crypto/hash layer.
- - Functions: `crc32c_le()`, `crc32c_init_accel()`.

### `sources/base-system/btrfs-progs/crypto/hash-speedtest.c`

- Status: `OK`
- CLI benchmark utility for comparing hash backend throughput and cycle cost.
- - Modes: `UNITS_CYCLES`, `UNITS_TIME`, optional `UNITS_PERF`.

### `sources/base-system/btrfs-progs/crypto/hash-vectest.c`

- Status: `OK`
- Vector-based correctness test program for CRC32C, XXH64, SHA256, and BLAKE2b-256 across CPU/provider variants.
- - Data models: `hash_testvec`, `hash_testspec`.

### `sources/base-system/btrfs-progs/crypto/hash.c`

- Status: `OK`
- Unified hash abstraction layer mapping generic functions to CRC32C/XXH64/SHA256/BLAKE2b implementations across crypto providers.
- - Always-available wrappers: `hash_crc32c`, `hash_xxhash`, `hash_init_crc32c`.

### `sources/base-system/btrfs-progs/crypto/hash.h`

- Status: `OK`
- Public facade for hash operations used by the btrfs-progs codebase.
- - `CRYPTO_HASH_SIZE_MAX` fixed at 32 bytes.

### `sources/base-system/btrfs-progs/crypto/sha-private.h`

- Status: `OK`
- Internal macro definitions for SHA boolean functions used by SHA-224/256 implementation.
- - `SHA_Ch`, `SHA_Maj`, and `SHA_Parity`.

### `sources/base-system/btrfs-progs/crypto/sha.h`

- Status: `OK`
- Public API/types for SHA-224/SHA-256 and HMAC contexts (RFC 6234-derived interface).
- - Error enum: `shaSuccess`, `shaNull`, `shaInputTooLong`, `shaStateError`, `shaBadParam`.

### `sources/base-system/btrfs-progs/crypto/sha224-256.c`

- Status: `OK`
- Reference SHA-224/SHA-256 implementation plus runtime dispatch to x86 SHA-extension block processor.
- - Core macros: `SHA256_SIGMA*`, `SHA256_sigma*`, rotations/shifts.

### `sources/base-system/btrfs-progs/crypto/sha256-x86.c`

- Status: `OK`
- x86 SHA-extension intrinsic implementation for processing SHA-256 message blocks.
- - Compiled only when `__SHA__` is defined.

### `sources/base-system/btrfs-progs/crypto/xxhash.c`

- Status: `OK`
- Translation unit that instantiates xxHash implementation from `xxhash.h`.
- - Defines `XXH_STATIC_LINKING_ONLY` and `XXH_IMPLEMENTATION` before including header.

### `sources/base-system/btrfs-progs/crypto/xxhash.h`

- Status: `OK`
- Single-header xxHash library containing public API declarations and optional in-header implementation (v0.8.1).
- - Public APIs include `XXH32` and `XXH64` families, canonical conversion helpers, version query.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
