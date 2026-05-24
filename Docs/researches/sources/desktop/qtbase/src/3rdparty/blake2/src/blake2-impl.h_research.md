# Research: sources/desktop/qtbase/src/3rdparty/blake2/src/blake2-impl.h

Source group: `group-013887-2baa736f6913`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/blake2/src/blake2-impl.h`
- **Purpose:** Low-level portability helpers used by BLAKE2 implementations (endianness-safe loads/stores, rotates, secure zeroing).
- **Important symbols/config:**
  - `BLAKE2_INLINE` selects inline syntax for pre-C99/MSVC/GCC/C++.
  - `NATIVE_LITTLE_ENDIAN` gates fast `memcpy` paths in `load16/32/64` and `store16/32/64`.
  - `load48`/`store48` support 48-bit field serialization.
  - `rotr32`/`rotr64` are core round primitives.
  - `secure_zero_memory` uses volatile function pointer to reduce memset-elision risk.
- **Dependencies:** `<stdint.h>`, `<string.h>`.
- **Integration role:** Included by `blake2s-ref.c` and `blake2b-ref.c`; centralizes byte-order and memory-hardening utilities.
- **Risks:** Correctness depends on `NATIVE_LITTLE_ENDIAN` being set correctly; rotate helpers assume valid nonzero shift values used by callers; secure wipe is mitigation, not absolute guarantee under all toolchains/LTO modes.
- **Study notes:** Trace each helper’s call sites in init/compress/final paths to verify endian and serialization assumptions.

### `sources/desktop/qtbase/src/3rdparty/blake2/src/blake2.h`
- **Purpose:** Public API and ABI contract for BLAKE2 variants (s, b, sp, bp, xs, xb), including state and parameter block layouts.
- **Important symbols/config:**
  - Size constants: `BLAKE2S_*`, `BLAKE2B_*`.
  - State structs: `blake2s_state`, `blake2b_state`, parallel/XOF wrappers.
  - Packed param structs via `BLAKE2_PACKED(...)`; compile-time size checks with `BLAKE2_DUMMY_1/2`.
  - Streaming/simple/parallel/XOF function declarations.
- **Dependencies:** `<stddef.h>`, `<stdint.h>`, optional `extern "C"` for C++.
- **Integration role:** Shared contract between callers and reference implementations; struct layout directly feeds parameter-block XOR initialization.
- **Risks:** `static` on several function declarations is unusual for a public header and can affect linkage expectations depending on build organization; packed-struct behavior is compiler-sensitive (macro handles MSVC vs GCC/Clang attributes).
- **Study notes:** Validate where this header is included and how symbols are exported to confirm intended linkage model.

### `sources/desktop/qtbase/src/3rdparty/blake2/src/blake2b-ref.c`
- **Purpose:** Reference C implementation of BLAKE2b (64-bit word variant), including streaming API, one-shot API, and optional self-test entrypoints.
- **Important symbols/config:**
  - Constants: `blake2b_IV`, `blake2b_sigma`.
  - State helpers: `blake2b_set_lastnode`, `blake2b_set_lastblock`, `blake2b_increment_counter`, `blake2b_init0`.
  - Core compression macros: `G`, `ROUND`; function `blake2b_compress`.
  - API: `blake2b_init(_key/_param)`, `blake2b_update`, `blake2b_final`, `blake2b`, alias `blake2`.
  - Conditional blocks: `SUPERCOP`, `BLAKE2B_SELFTEST`.
- **Dependencies:** `blake2.h`, `blake2-impl.h`, plus libc (`memcpy/memset`), `stdio` only for self-test output.
- **Integration role:** Main executable hashing logic for BLAKE2b-backed consumers in this vendored third-party module.
- **Risks:** Reference implementation prioritizes clarity over vectorized performance; misuse hazards include calling `final` twice (explicitly rejected) and incorrect caller-provided output buffer sizing; side-channel posture is not hardened beyond key-buffer zeroization.
- **Study notes:** Follow lifecycle `init -> update* -> final`; compare with `blake2s-ref.c` to isolate 64-bit-specific differences (round count, rotations, block size, counter width).

### `sources/desktop/qtbase/src/3rdparty/blake2/src/blake2s-ref.c`
- **Purpose:** Reference C implementation of BLAKE2s (32-bit word variant), parallel in structure to BLAKE2b but tuned for smaller-word platforms/outputs.
- **Important symbols/config:**
  - Constants: `blake2s_IV`, `blake2s_sigma`.
  - Helpers and control flags mirror b-variant (`*_set_lastblock`, counter increment, init0).
  - Core compression macros `G`, `ROUND`; function `blake2s_compress`.
  - API: `blake2s_init(_key/_param)`, `blake2s_update`, `blake2s_final`, `blake2s`.
  - Conditional: `SUPERCOP`, `BLAKE2S_SELFTEST`.
- **Dependencies:** `blake2.h`, `blake2-impl.h`, libc routines; `stdio` only for self-test.
- **Integration role:** 32-bit BLAKE2 implementation used wherever BLAKE2s semantics or output constraints are required.
- **Risks:** Same API misuse risks as BLAKE2b; this variant uses 32-bit counter words with carry, so very large-input handling correctness relies on proper multiword counter progression; performance is reference-grade, not optimized.
- **Study notes:** Diff against BLAKE2b path to understand algorithm family invariants vs variant-specific parameters (10 rounds vs 12, rotation constants, block/output/key sizes).

