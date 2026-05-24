# Research: sources/base-system/cryptsetup/lib/crypto_backend/argon2/blake2/blamka-round-ref.h

Source group: `group-001253-cf3b86c737aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/cryptsetup/lib/crypto_backend/argon2/blake2/blake2-impl.h](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/lib/crypto_backend/argon2/blake2/blake2-impl.h)
- **Purpose:** Portable low-level helpers for BLAKE2/Argon2: endian-safe loads/stores and rotate operations.
- **Important symbols/config:** `BLAKE2_INLINE`, `NATIVE_LITTLE_ENDIAN` detection, `load32/64/48`, `store32/64/48`, `rotr32/rotr64`.
- **Dependencies:** `stdint.h`, `string.h`, compiler/arch predefined macros.
- **Integration role:** Shared utility layer consumed by both hash core (`blake2b.c`) and BlaMka round headers (ref/optimized).
- **Risks:** Endianness detection is heuristic (performance hint); wrong detection could hurt correctness on unusual targets. Rotate helpers rely on valid shift counts (safe in current call sites with fixed constants).
- **Study notes:** `memcpy` on little-endian paths avoids aliasing/unaligned UB while still optimizing well.

## [sources/base-system/cryptsetup/lib/crypto_backend/argon2/blake2/blake2.h](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/lib/crypto_backend/argon2/blake2/blake2.h)
- **Purpose:** Public interface/types for BLAKE2b used by Argon2 backend.
- **Important symbols/config:** `blake2b_constant` sizes; packed `blake2b_param`; `blake2b_state`; streaming API (`init/update/final`), one-shot `blake2b`, and Argon2 extension `blake2b_long`.
- **Dependencies:** `../argon2.h` (for `ARGON2_LOCAL` and core types/macros), C/C++ linkage guards, `#pragma pack(push,1)`.
- **Integration role:** Contract boundary between Argon2 code and BLAKE2 implementation; includes size-check enums to guard ABI/layout assumptions.
- **Risks:** Struct packing pragmas and compile-time size assertions are compiler-sensitive; any layout drift breaks parameter block hashing semantics.
- **Study notes:** `blake2b_param` must be exactly 64 bytes because it is XORed into IV as 8x64-bit words.

## [sources/base-system/cryptsetup/lib/crypto_backend/argon2/blake2/blake2b.c](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/lib/crypto_backend/argon2/blake2/blake2b.c)
- **Purpose:** Full BLAKE2b implementation plus Argon2-specific variable-length output function `blake2b_long`.
- **Important symbols/config:** `blake2b_IV`, `blake2b_sigma`, state flag/counter helpers, compression macro pair `G/ROUND`, APIs from header, local `TRY` macro in `blake2b_long`.
- **Dependencies:** `blake2.h`, `blake2-impl.h`, external `clear_internal_memory()` for secure wiping.
- **Integration role:** Cryptographic primitive backing Argon2 initialization, block hashing, and long-output expansion used by Argon2’s H' function behavior.
- **Risks:** Security depends on `clear_internal_memory` actually being non-optimized wipe; misuse protection is stateful (`S->f[0]` reuse checks) but caller discipline still matters. `blake2b_long` output loop correctness is subtle and high-impact.
- **Study notes:** `blake2b_long` prepends little-endian output length (`store32`) to domain-separate outputs; for `outlen > 64`, it chains half-block emissions from repeated BLAKE2b.

## [sources/base-system/cryptsetup/lib/crypto_backend/argon2/blake2/blamka-round-opt.h](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/lib/crypto_backend/argon2/blake2/blamka-round-opt.h)
- **Purpose:** SIMD-optimized BlaMka/BLAKE round macros for Argon2 block-mixing on x86 vector ISAs.
- **Important symbols/config:** ISA-gated paths (`__SSSE3__`, `__AVX2__`, `__AVX512F__`, optional `__XOP__`), vector `fBlaMka`/`muladd`, round macros (`G1/G2`, `BLAKE2_ROUND*`, diagonalize/undiagonalize, swap helpers).
- **Dependencies:** `blake2-impl.h`, x86 intrinsic headers (`emmintrin.h`, `tmmintrin.h`, `immintrin.h`, `x86intrin.h`).
- **Integration role:** Performance backend for Argon2 compression rounds; same algebra as reference path, different data-lane choreography.
- **Risks:** Very high macro complexity and ISA-specific shuffle logic; easy to introduce silent miscompilation/regressions when changing compile flags or porting compilers.
- **Study notes:** There are distinct round forms (`_1`, `_2`) for different lane permutations, especially in AVX2/AVX512 paths.

## [sources/base-system/cryptsetup/lib/crypto_backend/argon2/blake2/blamka-round-ref.h](/home/sansha/Github/learn_archlinux/sources/base-system/cryptsetup/lib/crypto_backend/argon2/blake2/blamka-round-ref.h)
- **Purpose:** Scalar reference BlaMka round definition (no SIMD), used as correctness baseline/fallback.
- **Important symbols/config:** scalar `fBlaMka(x,y)=x+y+2*(low32(x)*low32(y))`, `G` macro, `BLAKE2_ROUND_NOMSG`.
- **Dependencies:** `blake2.h`, `blake2-impl.h` (`rotr64`).
- **Integration role:** Canonical Argon2 round semantics independent of vector ISA; useful for portability and cross-checking optimized variants.
- **Risks:** Macro-based expressions can be hard to debug; performance is much lower than optimized path on modern CPUs.
- **Study notes:** “NOMSG” round omits message injection, matching Argon2’s internal block-mixing style rather than full BLAKE2 message schedule use.

