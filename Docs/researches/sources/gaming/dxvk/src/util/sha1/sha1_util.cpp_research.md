# Research: sources/gaming/dxvk/src/util/sha1/sha1_util.cpp

Source group: `group-017828-2bb082c6cd4e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk/src/util/sha1/sha1.c`

- **Purpose:** C implementation of SHA-1 core and streaming API (`Init`/`Update`/`Final`) derived from OpenBSD public-domain code.
- **Important symbols/config:**
  - `rol`, `blk0`, `blk`, `R0..R4`: macro-based round/message-schedule logic, fully unrolled 80 rounds in `SHA1Transform`.
  - `CHAR64LONG16`: 64-byte block view as `uint8_t[64]` and `uint32_t[16]`.
  - `SHA1Transform`: processes one 512-bit block and mutates `state[5]`.
  - `SHA1Init`: sets SHA-1 IV constants.
  - `SHA1Update`: buffered streaming input, tracks bit count in `context->count`.
  - `SHA1Pad`/`SHA1Final`: standard SHA-1 padding and big-endian digest emission.
- **Dependencies:** `<stdint.h>`, `<string.h>`, local `sha1.h`; no external crypto library dependency.
- **Integration role:** Low-level hashing primitive consumed by C++ utility wrapper (`sha1_util.cpp`) for DXVK internal hashing tasks.
- **Risks/edge cases:**
  - SHA-1 is cryptographically broken for collision resistance; safe only for non-adversarial identity/fingerprinting use.
  - Heavy macro/unrolled style hurts readability and can be brittle for maintenance.
  - `count += (len << 3)` can overflow modulo 2^64 for very large streams (expected SHA-1 behavior, but worth noting).
  - Cast-based block reinterpretation and endian-swapping macros rely on implementation assumptions that are common but low-level.
- **Study notes:** Good reference for classic SHA-1 streaming design: byte buffer fill, block transform loop, final length append in big-endian.

## `sources/gaming/dxvk/src/util/sha1/sha1.h`

- **Purpose:** Public C header defining SHA-1 constants, context structure, and function prototypes.
- **Important symbols/config:**
  - `SHA1_BLOCK_LENGTH=64`, `SHA1_DIGEST_LENGTH=20`, `SHA1_DIGEST_STRING_LENGTH=41`.
  - `SHA1_CTX` with `state[5]`, 64-bit `count` (bit length), and `buffer[64]`.
  - API: `SHA1Init`, `SHA1Update`, `SHA1Final`, plus exposed `SHA1Pad`, `SHA1Transform`.
  - `HTONDIGEST` / `NTOHDIGEST` macros for 5-word digest byte-order conversion.
  - `extern "C"` guard for C++ linkage compatibility.
- **Dependencies:** `<stddef.h>`, `<stdint.h>`; macros require `htonl`/`ntohl` availability from networking headers at call sites.
- **Integration role:** ABI boundary between C implementation and C++ callers in DXVK.
- **Risks/edge cases:**
  - Header exposes internal-ish functions (`Pad`, `Transform`) that could be misused.
  - Endian conversion macros can fail to compile if caller lacks proper network-byte-order includes.
- **Study notes:** Small, stable interface; useful to map data ownership (`SHA1_CTX` lifecycle is caller-managed).

## `sources/gaming/dxvk/src/util/sha1/sha1_util.cpp`

- **Purpose:** C++ convenience layer around C SHA-1 API, returning typed digest object and hex string.
- **Important symbols/config:**
  - `Sha1Hash::toString()`: lower-case hex encoder using static nibble lookup.
  - `Sha1Hash::compute(const void*, size_t)`: single-chunk helper delegating to multi-chunk path.
  - `Sha1Hash::compute(size_t, const Sha1Data*)`: streaming update over chunk array, finalizes into `Sha1Digest`.
- **Dependencies:** local `sha1.h` (C API), `sha1_util.h`; uses `reinterpret_cast<const uint8_t*>` for byte feeding.
- **Integration role:** Primary DXVK-facing API for hashing arbitrary buffers/chunked payloads without exposing C context handling.
- **Risks/edge cases:**
  - No null/size validation for chunk pointers; assumes caller correctness.
  - `toString()` uses `std::string::at` in loop (safe bounds checks, slight overhead).
- **Study notes:** Multi-chunk compute is useful for hashing non-contiguous structures without buffer concatenation.

## `sources/gaming/dxvk/src/util/sha1/sha1_util.h`

- **Purpose:** Defines DXVK SHA-1 digest types and `Sha1Hash` utility interface.
- **Important symbols/config:**
  - `Sha1Digest = std::array<uint8_t, 20>`.
  - `Sha1Data { const void* data; size_t size; }` for chunked hashing.
  - `Sha1Hash` methods:
    - `toString()` hex output.
    - `dword(uint32_t id)` packs 4 digest bytes into little-endian `uint32_t`.
    - `operator==`/`operator!=` via `std::memcmp`.
    - `compute` overloads including templated `compute(const T&)` hashing raw object bytes.
    - `digest()` / `digestLength()` accessors.
- **Dependencies:** `<array>`, `<cstring>`, `<string>`.
- **Integration role:** Typed hashing abstraction used by higher-level DXVK code for IDs/cache keys/content fingerprints.
- **Risks/edge cases:**
  - `dword(id)` has no bounds check (`id` must be 0..4).
  - Template `compute(const T&)` hashes object memory layout directly (padding/endianness/ABI-dependent, unsuitable for stable cross-platform serialization unless controlled).
  - Equality uses full-byte compare via `memcmp` (fine for non-secret data; not constant-time).
- **Study notes:** The class is intentionally lightweight; callers must enforce deterministic input encoding when hash stability matters across compilers/platforms.

