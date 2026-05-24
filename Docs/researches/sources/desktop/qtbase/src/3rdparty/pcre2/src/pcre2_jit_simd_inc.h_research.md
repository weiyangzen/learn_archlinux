# Research: sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_jit_simd_inc.h

Source group: `group-014032-833dc69bc1a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_jit_simd_inc.h`

**Purpose**
Provides architecture-specific SIMD JIT helpers for PCRE2 “fast forward” scanning (find next candidate char / char-pair quickly before full match logic).

**Important symbols and configuration**
- `vector_compare_type`: comparison strategy selector.
  - `vector_compare_match1`: direct equality to one value.
  - `vector_compare_match1i`: OR-mask then compare (optimized when `char1 ^ char2` is power-of-two).
  - `vector_compare_match2`: two explicit compares OR’ed.
- Feature/arch gating:
  - Entire file disabled under `SUPPORT_VALGRIND`.
  - ISA branches: x86, ARM64+NEON, s390x, LoongArch64(+LSX runtime check).
- Capability macros:
  - `JIT_HAS_FAST_FORWARD_CHAR_SIMD`
  - `JIT_HAS_FAST_REQUESTED_CHAR_SIMD`
  - `JIT_HAS_FAST_FORWARD_CHAR_PAIR_SIMD`
- Key helpers:
  - `max_fast_forward_char_pair_offset()`
  - `jump_if_utf_char_start()` (for UTF boundary correction when unit width != 32)
  - Per-arch implementations of:
    - `fast_forward_char_simd(...)`
    - `fast_requested_char_simd(...)`
    - `fast_forward_char_pair_simd(...)`

**Dependencies**
- Heavily coupled to SLJIT JIT emitter API/macros (`OP1/OP2`, `CMP`, `JUMPTO`, `sljit_emit_simd_*`, `sljit_emit_op_custom`, register-index helpers).
- Depends on PCRE2 JIT context/state (`compiler_common`, `STR_PTR`, `STR_END`, `TMP*`, `common->mode`, `common->utf`, `common->failed_match`, `common->match_end_ptr`).
- Uses raw ISA encodings for SSE/NEON/s390x vector/LSX instructions.

**Integration role**
This is a low-level include used by the JIT compiler path to accelerate prefilter scans. It narrows candidate positions fast, then normal PCRE2 matching continues from that location.

**Risks**
- High maintenance/brittleness due to handwritten opcode encodings and per-ISA divergence.
- AVX2 paths are explicitly disabled; performance ceiling is intentionally limited on x86.
- Correctness is sensitive to alignment, offset bounds, and UTF restart logic.
- Some paths are conditionally excluded (for example `_WIN64` branch around x86 pair scan).
- LoongArch path is Linux-runtime-feature dependent (`getauxval(AT_HWCAP)`).

**Study notes**
- Read by architecture block (x86 → ARM64 → s390x → LoongArch) and compare algorithmic equivalence.
- Track the common two-phase scan pattern: unaligned prologue + aligned loop + bit-scan/ctz index extraction.
- Verify char-pair combine ops carefully in each ISA path when auditing correctness/perf.

---

## `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_maketables.c`

**Purpose**
Builds locale-dependent 8-bit character tables used by PCRE2 (case maps + character-class bitsets + compact ctype table).

**Important symbols and configuration**
- Library entry points:
  - `pcre2_maketables(pcre2_general_context *gcontext)`
  - `pcre2_maketables_free(pcre2_general_context *gcontext, const uint8_t *tables)`
- Freestanding mode (`PCRE2_DFTABLES`):
  - Uses `static maketables(int (*charfn_to)(int), int (*charfn_from)(int))`
  - Uses plain `malloc`.
- Table layout in one contiguous `TABLES_LENGTH` block:
  1. lowercasing table (256)
  2. case-flip table (256)
  3. class bitmaps (`cbit_*`, length `cbit_length`)
  4. type table (`ctype_*`, 256)
- Notable constants: `CHAR_UNDERSCORE`, `cbit_*`, `ctype_*`.

**Dependencies**
- C locale/ctype functions: `tolower`, `toupper`, `islower`, `isupper`, `isalnum`, `isspace`, etc.
- Allocation via `gcontext->memctl` or libc `malloc/free`.
- Internal headers/macros when compiled as part of library (`pcre2_internal.h`).

**Integration role**
Supplies runtime character tables that downstream PCRE2 compile/match logic uses for byte-oriented character classes and case handling in the active locale.

**Risks**
- Locale-sensitive output: behavior changes with current C locale.
- 8-bit scope only (0..255); not a Unicode property table generator.
- If allocator context is mismatched at free time, memory-management bugs are possible.
- `ctype` behavior can vary by platform/locale definitions, so reproducibility across environments is limited.

**Study notes**
- Confirm exact table offsets/lengths against consumers in `pcre2_internal.h` and match-time class checks.
- When debugging locale issues, regenerate tables under the target locale and diff against defaults.
- Pair `pcre2_maketables()` with `pcre2_maketables_free()` from the same general context.

