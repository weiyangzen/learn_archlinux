# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc32/405/strncmp.S

Source group: `group-002857-4b6d325c1fe9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/405/memcmp.S`
- **Purpose:** PowerPC476-tuned `memcmp` for bytewise lexicographic compare with fast 32-byte and 8-byte block paths, then byte tail.
- **Important symbols/config:**
  - `EALIGN (memcmp, 5, 0)` entry alignment.
  - Loop labels: `word8_compare_loop` (32B), `word2_count_loop` (8B), `byte_count_loop` (tail).
  - Return paths: `end_memcmp` returns `0`; `st1/st2/l_r` return sign (`1` or `-1`).
  - Aliases: `weak_alias (memcmp,bcmp)`, `strong_alias (memcmp, __memcmpeq)`.
- **Dependencies:** `sysdep.h` macros, PPC integer load/compare/CTR loop instructions.
- **Integration role:** Architecture-specific override in glibc `sysdeps` selection for PPC32/405-family optimized builds.
- **Risks:** Uses `lwz` on potentially unaligned pointers; correctness/perf depend on PPC476 unaligned behavior assumptions. Return is sign-only, not difference magnitude (valid C behavior).
- **Study notes:** Three-tier decomposition (`32B -> 8B -> 1B`) is a recurring pattern across this directory.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/405/memcpy.S`
- **Purpose:** Optimized non-overlap copy (`memcpy`) with large-copy alignment handling and bulk word loops.
- **Important symbols/config:**
  - Large fast path gated by `cmpwi r5,0x0100`.
  - Optional prologue copies `0-3` bytes to align destination.
  - Main forward `word8_count_loop_no_dcbt` copies 32B chunks.
  - Alternate `string_count_loop`/`word4_count_loop_no_dcbt` handles smaller/odd cases from end side.
  - Returns original dest via saved `r0`.
- **Dependencies:** `sysdep.h`; PPC string ops `lswx/stswx` plus CTR loops.
- **Integration role:** Core libc hot path for memory copy on this micro-architecture.
- **Risks:** `memcpy` overlap UB is not defended; mixed forward/backward strategies are delicate and rely on exact pointer/count math.
- **Study notes:** Threshold-based specialization (`>256`) and use of XER-string instructions are key tuning choices.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/405/memset.S`
- **Purpose:** Optimized fill routine with special zero-fill acceleration via cache-block zeroing.
- **Important symbols/config:**
  - Builds replicated byte pattern in `r11` (`rlwinm/rlwimi` sequence).
  - For large zero fills (`r4==0` and count >255), uses `dcbz` path (`use_dcbz`).
  - Non-`dcbz` path does 16-byte store loop then string-store tail (`stswx`).
- **Dependencies:** `sysdep.h`; PPC `dcbz`, `stswx`, XER/CTR behavior.
- **Integration role:** Performance-critical libc primitive; cacheline-aware (comment notes 32-byte cacheline targets 405/440/464).
- **Risks:** `dcbz` behavior is CPU/cache-policy sensitive; correctness assumes standard zeroing semantics and proper alignment/tail handling.
- **Study notes:** Distinct “zero vs non-zero” algorithm split is the central optimization.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/405/strcmp.S`
- **Purpose:** Fast C-string compare using paired-word scanning and null-byte detection.
- **Important symbols/config:**
  - Alignment-informed precheck, then unrolled 32B-style loop.
  - Uses `dlmzb.` to detect null position across two words.
  - `end_check/end_check2` isolate bytes around detected null before final decision.
  - `st1` returns `mfcr r3` after compare mismatch; equal path returns `0`.
- **Dependencies:** `sysdep.h`; PPC476-specific `dlmzb.` instruction.
- **Integration role:** Replaces generic `strcmp` for this target.
- **Risks:** Return on mismatch is CR-derived value, not normalized `-1/1`; valid for `<0/>0` contracts but surprising to code expecting exact constants.
- **Study notes:** Null-detection-assisted wide scanning is the core trick; byte loop is fallback.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/405/strcpy.S`
- **Purpose:** Optimized null-terminated copy with word-pair scanning and targeted final-byte copy.
- **Important symbols/config:**
  - Small pre-byte loop aligns source.
  - Main `word8_loop` loads two words at a time and checks null with `dlmzb.`.
  - `byte_copy` / `last_bytes_copy` handle final partial region when null is found.
- **Dependencies:** `sysdep.h`; PPC `dlmzb.`, update-form loads/stores (`lwzu/stwu`, `lbzu/stbu`).
- **Integration role:** Architecture-specific `strcpy` fast path.
- **Risks:** Like all `strcpy`, no bounds checking; unrolled pointer arithmetic is error-prone if modified.
- **Study notes:** Control flow hinges on interpreting `dlmzb.` result to choose whether null is in first or second word.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/405/strlen.S`
- **Purpose:** Optimized length scan using 8-byte probes with null-byte detection.
- **Important symbols/config:**
  - Optional initial byte loop for alignment.
  - Repeated `lwz` pairs + `dlmzb.` accumulate byte count in `r4`.
  - Returns `r4-1` to exclude terminating null.
- **Dependencies:** `sysdep.h`; PPC `dlmzb.` semantics.
- **Integration role:** Hot libc primitive for string-heavy workloads.
- **Risks:** Assumes readable memory until first null; wide probing can fault earlier if string crosses into unmapped page (standard C caveat for `strlen` implementations).
- **Study notes:** Straightforward pattern: accumulate detector offset each probe, branch on found-null.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/405/strncmp.S`
- **Purpose:** Bounded string compare combining count limit with null-aware word scanning.
- **Important symbols/config:**
  - Pre-align/count setup, then 8-byte loop (`word2_count_loop`).
  - `dlmzb.` handles early null detection; `set_count_loop` adjusts residual count.
  - Byte tail loop enforces exact `n` limit.
  - Mismatch returns `mfcr r3`; equality/limit exhaustion returns `0`.
- **Dependencies:** `sysdep.h`; PPC `dlmzb.`, CTR/XER-style looping.
- **Integration role:** PPC-optimized bounded comparator used by libc and dependent routines.
- **Risks:** Same CR-value return nuance as `strcmp`; complex count/ctr interaction is a maintenance hazard.
- **Study notes:** Good file to study bounded-loop correctness around transitions: block loop -> byte loop -> null/mismatch exits.

