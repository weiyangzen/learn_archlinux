# Research: sources/base-system/glibc/sysdeps/arm/armv6t2/math-use-builtins-ffs.h

Source group: `group-002652-9e16d54e85ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/arm/armv6t2/Implies`
- **Purpose:** Declares sysdeps inheritance: `arm/armv6t2` reuses everything from `arm/armv6`.
- **Important symbols/config:** Single line `arm/armv6`; this is a build-system selection rule, not runtime code.
- **Dependencies:** Glibc sysdeps resolver logic.
- **Integration role:** Ensures ARMv6T2 variant automatically sees ARMv6 implementations unless overridden locally.
- **Risks:** Wrong inheritance order can silently pick unintended implementations.
- **Study notes:** This file is a capability/dependency declaration point for architecture layering.

### `sources/base-system/glibc/sysdeps/arm/armv6t2/math-use-builtins-ffs.h`
- **Purpose:** Configures use of compiler builtins for bit-scan helpers in math/string internals.
- **Important symbols/config:** `USE_FFS_BUILTIN 1`, `USE_FFSLL_BUILTIN 0`.
- **Dependencies:** Code paths that conditionally compile on these macros; compiler builtin support for `ffs`.
- **Integration role:** Enables 32-bit builtin path, disables 64-bit builtin path for this target profile.
- **Risks:** If callers expect `ffsll` builtin optimization, this target won’t use it; performance/consistency differences possible.
- **Study notes:** Indicates target-tuned tradeoff between available instructions and compiler lowering quality.

### `sources/base-system/glibc/sysdeps/arm/armv6t2/memchr.S`
- **Purpose:** Thumb assembly implementation of `memchr`, optimized for Cortex-A9 and intended for ARMv6T2/ARMv7.
- **Important symbols/config:** `CHARTSTMASK` (endianness-aware byte test mask), `ENTRY(memchr)`, `DO_RET`, `libc_hidden_builtin_def(memchr)`.
- **Dependencies:** `sysdep.h` macros, ARM DSP-like instructions (`uadd8`, `sel`), doubleword loads (`ldrd`), Thumb-only branch-zero ops (`cbz/cbnz`).
- **Integration role:** Provides architecture-specific fast `memchr` in glibc string routines, replacing generic C where selected by sysdeps.
- **Risks:** Strong ISA/mode assumptions (Thumb + ARMv6T2 features); subtle correctness dependence on GE-flag behavior and endianness masking; alignment/remaining-byte transitions are error-prone maintenance zones.
- **Study notes:** Core technique is vector-like byte matching via `xor` + saturating add + `sel`, then fallback localization of the exact matching byte.

### `sources/base-system/glibc/sysdeps/arm/armv6t2/string-fza.h`
- **Purpose:** Supplies inline zero/equality byte-detection primitives for ARM using per-byte arithmetic.
- **Important symbols/config:** `find_t` typedef (`op_t`), `find_zero_all`, `find_eq_all`, `find_zero_eq_all`, `find_zero_ne_all`, low-variant macro aliases.
- **Dependencies:** `string-misc.h`, `string-optype.h`, inline asm `uqsub8`, helper `repeat_bytes`.
- **Integration role:** Shared primitive layer used by higher-level string/memory routines needing byte-mask detection.
- **Risks:** Inline asm constraints and instruction availability are architecture-sensitive; semantics rely on exact per-byte saturating behavior.
- **Study notes:** `uqsub8(0x01..., x)` yields per-byte nonzero masks for zero bytes; other predicates are composed via XOR/OR around this primitive.

### `sources/base-system/glibc/sysdeps/arm/armv6t2/strlen.S`
- **Purpose:** ARMv6T2 Thumb-optimized `strlen` scanning 32-byte chunks with fast zero-byte detection.
- **Important symbols/config:** Endianness macros `S2LO/S2HI`, labels `.Lloop_aligned/.Lmisaligned8/.Lnull_found`, hidden def `libc_hidden_builtin_def(strlen)`.
- **Dependencies:** `arm-features.h`, `sysdep.h`, ARM instructions (`uadd8`, `sel`, `clz`, `rev`, `ldrd`, `pld`).
- **Integration role:** Architecture-specific high-performance `strlen` selected through sysdeps for ARMv6T2.
- **Risks:** Thumb/ISA dependency; correctness hinges on misalignment masking and endian-specific bit handling; prefetch and unrolled loops add complexity for debugging.
- **Study notes:** Uses the same GE-flag/`sel` zero-byte detection pattern as optimized `memchr`; resolves byte index via `rev`+`clz` (little-endian path) after detecting a nonzero mask.

