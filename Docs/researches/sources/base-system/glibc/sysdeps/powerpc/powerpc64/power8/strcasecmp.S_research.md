# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/power8/strcasecmp.S

Source group: `group-002977-939cbda57608`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `memchr.S`
- **Purpose:** POWER8-optimized `memchr` scanning forward for a byte in a bounded range, returning pointer or `NULL`.
- **Key symbols/config:** `ENTRY_TOCLESS(MEMCHR)`, `cmpb` for DW byte match, VMX path (`lvx`, `vcmpequb`, `vbpermq`) for 16B/64B blocks, endian-specific bit-position handling.
- **Dependencies:** `sysdep.h` ABI/macros, POWER8 VMX/VSX instructions, glibc symbol plumbing (`weak_alias`, `libc_hidden_builtin_def`).
- **Integration role:** Architecture-specific fast path under `sysdeps/powerpc/.../power8`, used by generic libc symbol resolution for `memchr`.
- **Risks/study notes:** Heavy alignment and tail logic; correctness depends on careful range-end checks and endian branches. Good file to study `vbpermq`-based first-match extraction.

### `memcmp.S`
- **Purpose:** Highly optimized POWER8 `memcmp` with multiple paths for equal/unequal alignment, vectorized QW loops, and byte fallback.
- **Key symbols/config:** Large register map (`rWORD*`, `rOFF*`, `rSHL/rSHR`), `LD` macro selects `ldx` vs `ldbrx`, labels split into aligned, unaligned-QW, DW, and byte-scheduled loops.
- **Dependencies:** `sysdep.h`, condition-register choreography, VMX compare/permute ops, ABI save/restore for non-volatile GPRs.
- **Integration role:** Core byte-compare primitive; also aliased to `bcmp` and `__memcmpeq`.
- **Risks/study notes:** Extremely branch-dense and hard to modify safely; page-cross avoidance and unaligned merge math are major regression hotspots.

### `memrchr.S`
- **Purpose:** Reverse scan (`memrchr`) optimized for POWER8, including vectorized backward 64B stepping.
- **Key symbols/config:** Backward prefetch hint (`dcbt` stream form), initial end/padding mask, VMX compare path mirroring `memchr` but reverse indexing.
- **Dependencies:** `sysdep.h`, endian-specific load style (`ldx`/`ldbrx` usage), VMX bit-extraction via `vbpermq`.
- **Integration role:** Reverse-search counterpart to `memchr` in POWER8 string/memory set.
- **Risks/study notes:** Reverse boundary masking is subtle; verify start-of-range clamping and “found in partial first block” behavior.

### `memset.S`
- **Purpose:** POWER8 `memset` with size-tiered strategies: short unrolled stores, medium DW stores, large vector stores, and zero-specialized `dcbz`.
- **Key symbols/config:** `L(big_aligned)`, `L(huge_vector)`, `L(huge_dcbz)`, many CR-bit driven tail writers.
- **Dependencies:** `sysdep.h`, VMX stores (`stvx`), cache-block zero instruction semantics.
- **Integration role:** Central fill primitive; performance-critical for allocators/string APIs.
- **Risks/study notes:** `dcbz` path depends on cache-line assumptions and alignment. Excerpt shows some operand forms that look malformed; verify against canonical source before patching.

### `stpcpy.S`
- **Purpose:** Thin wrapper building `stpcpy` from shared `strcpy` implementation.
- **Key symbols/config:** `#define USE_AS_STPCPY` then include `strcpy.S`; exports aliases for `stpcpy`.
- **Dependencies:** Included `strcpy.S` macroized code path.
- **Integration role:** Avoids code duplication; one core copy engine serves `strcpy`/`stpcpy`.
- **Risks/study notes:** Behavior differences are entirely macro-controlled return semantics; review include-time defines when changing shared file.

### `stpncpy.S`
- **Purpose:** Thin wrapper building `stpncpy` from shared `strncpy` implementation.
- **Key symbols/config:** `#define USE_AS_STPNCPY` then include `strncpy.S`.
- **Dependencies:** Included `strncpy.S` and its optional local `MEMSET` call path.
- **Integration role:** Macro-specialized variant with different return convention.
- **Risks/study notes:** Any `strncpy.S` change affects both `strncpy` and `stpncpy`; verify return-pointer behavior in both modes.

### `strcasecmp.S`
- **Purpose:** POWER8 `strcasecmp`/`strncasecmp` engine with vector ASCII fast path and locale-aware fallback.
- **Key symbols/config:** Macros `TOLOWER`, `GET16BYTES`, `CHECKNULLANDCONVERT`; dual-mode via `USE_AS_STRNCASECMP`.
- **Dependencies:** `sysdep.h`, `locale-defines.h`, TLS locale pointer (`__libc_tsd_LOCALE`), tolower table lookup for non-ASCII/slow path.
- **Integration role:** Case-insensitive compare with locale correctness guard.
- **Risks/study notes:** Fast path assumes ASCII-case mapping only when locale flags allow; locale state and null-termination interactions are key audit points.

### `strchr.S`
- **Purpose:** POWER8 `strchr` core, also reused for `strchrnul` via macro.
- **Key symbols/config:** `FUNC_NAME` macro switch, initial GPR `cmpb` scan then VMX 32B loop, optional null-before-match rejection for `strchr`.
- **Dependencies:** `sysdep.h`, endianness branches for bit index extraction.
- **Integration role:** Shared implementation base for two APIs.
- **Risks/study notes:** Must preserve semantic split (`strchr` returns `NULL` when `'\0'` occurs first, `strchrnul` does not).

### `strchrnul.S`
- **Purpose:** Wrapper specialization of `strchr.S` for `strchrnul`.
- **Key symbols/config:** `#define USE_AS_STRCHRNUL 1` before including `strchr.S`.
- **Dependencies:** Shared `strchr.S` logic.
- **Integration role:** Reuses scanning engine, alters endpoint semantics and exported symbol.
- **Risks/study notes:** Keep alias/export macros aligned with libc-hidden symbol policy.

### `strcmp.S`
- **Purpose:** POWER8 `strcmp` with unaligned DW loads, fast loops, and 4K page-cross-safe fallback.
- **Key symbols/config:** Early 16B probe, equal-alignment vs diff-alignment loops, `pagecross` byte loop, cmpb-based first-diff extraction.
- **Dependencies:** `sysdep.h`, page-size assumption minimum 4K (explicit in comments).
- **Integration role:** Foundational string compare used broadly across libc/app code.
- **Risks/study notes:** Page-cross handling is correctness-critical; many offset/shift steps are endian-sensitive and easy to break.

### `strcpy.S`
- **Purpose:** Shared POWER8 implementation for `strcpy` and `stpcpy`, combining unaligned probes, DW loop, and VMX bulk copy.
- **Key symbols/config:** `FUNC_NAME` macro, `USE_AS_STPCPY` return handling, pagecross-safe prelude, vector 64B copy loop.
- **Dependencies:** `sysdep.h`, VMX ops, endian-specific null-bit localization.
- **Integration role:** High-throughput null-terminated copy backend for two APIs.
- **Risks/study notes:** Overlap is undefined by API but still a common misuse; vector path and final short-copy tail are typical bug surfaces.

### `strcspn.S`
- **Purpose:** Implements `strcspn` by reusing `strspn.S` with inverted mask semantics.
- **Key symbols/config:** `#define USE_AS_STRCSPN 1` then include shared file.
- **Dependencies:** Shared strspn core’s macro hooks (`INITIAL_MASK`, `UPDATE_MASK`).
- **Integration role:** Compile-time specialization, zero duplication.
- **Risks/study notes:** Any mask-logic change in shared file must be validated for both acceptance and rejection semantics.

### `strlen.S`
- **Purpose:** POWER8 `strlen` with hybrid strategy: initial DW checks, then optional VMX 64B loop.
- **Key symbols/config:** `cmpb` short/medium path, 64B alignment gate, `vbpermq` reduction for vector match index.
- **Dependencies:** `sysdep.h`, VMX instructions, endian-specific zero-bit counting.
- **Integration role:** Fundamental primitive used by many string functions.
- **Risks/study notes:** Tradeoff logic around 64B alignment can impact medium-size performance; correctness hinges on precise pointer rollback at match.

### `strncase.S`
- **Purpose:** Wrapper for `strncasecmp` based on `strcasecmp.S`.
- **Key symbols/config:** `#define USE_AS_STRNCASECMP 1` include pattern.
- **Dependencies:** Shared `strcasecmp.S`.
- **Integration role:** Reuses same locale-aware/vectorized core with length limit.
- **Risks/study notes:** Bounded-length termination behavior must be cross-checked against unbounded mode after edits.

### `strncmp.S`
- **Purpose:** POWER8 `strncmp` with mixed DW/vector-style techniques and strict `n` bound checks.
- **Key symbols/config:** Size-zero fast return, 4K page-cross branches, equal/unequal alignment loops, cmpb-driven diff-byte extraction bounded by `n`.
- **Dependencies:** `sysdep.h`, endian-dependent shift/index logic.
- **Integration role:** Bounded compare counterpart to `strcmp`.
- **Risks/study notes:** Many edge paths (`n<8`, page tail, boundary byte loops); ensure no reads past allowed page/crossing conditions.

### `strncpy.S`
- **Purpose:** Shared implementation for `strncpy`/`stpncpy`, with bulk copy plus zero-padding via `memset` when source ends early.
- **Key symbols/config:** `FUNC_NAME` macro mode, optional local `MEMSET` binding for non-IFUNC builds, delayed frame setup until padding call needed.
- **Dependencies:** `sysdep.h`, ABI frame/cfi handling, external/internal `memset` symbol choice.
- **Integration role:** Bounded copy + pad primitive and backend for `stpncpy`.
- **Risks/study notes:** Complexity comes from many short/long/pagecross transitions and call-out to `memset`; verify stack/LR handling and return semantics per mode.

### `strnlen.S`
- **Purpose:** POWER8 `strnlen` using heuristic tiers: small-range DW logic, medium 16B VMX loop, large 64B VMX loop.
- **Key symbols/config:** Explicit 4K-page safety gate for initial unaligned 16B reads, `early_find`, `found_64B`, `small_range` paths.
- **Dependencies:** `sysdep.h`, VMX (`vminub`, `vbpermq`) and GPR fallback.
- **Integration role:** Length-bounded null scan, often used for safe string handling.
- **Risks/study notes:** Heuristic transitions are performance-sensitive; page-boundary safety assumptions should be preserved if refactoring.

### `strrchr.S`
- **Purpose:** POWER8 `strrchr` reverse-last-match search with forward scan tracking last seen match; includes vector acceleration.
- **Key symbols/config:** Macros `CALCULATE_MATCH` and `FIND_NULL_POS` with endian-specific implementations; special null-character mode.
- **Dependencies:** `sysdep.h`, `cmpb` + VMX compare/permutation pipeline.
- **Integration role:** Last-occurrence search primitive; alias to `rindex`.
- **Risks/study notes:** Interaction between null detection and “last match before null” masking is subtle; endian macro logic is nontrivial.

### `strspn.S`
- **Purpose:** POWER8 `strspn`/`strcspn` shared engine building a 256-bit accept/reject bitmap and scanning with VMX `vbpermq`.
- **Key symbols/config:** `USE_AS_STRCSPN` controls mask init/update, `INITIAL_MASK` and `UPDATE_MASK` macros, `XXVR` helper for VSX syntax.
- **Dependencies:** `sysdep.h`, VMX/VSX instructions, bitmap-in-GPR then packed into vectors.
- **Integration role:** Single optimized core for both accept-set (`strspn`) and reject-set (`strcspn`) APIs.
- **Risks/study notes:** Bitmap construction correctness (especially NUL handling in `strcspn`) is central; excellent file for studying branch-light table-free set membership on POWER8.

