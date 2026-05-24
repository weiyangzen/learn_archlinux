# Research: sources/base-system/coreutils/gl/modules/rename-tests.diff

Source group: `group-001146-e2233a793a8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: sources/base-system/coreutils/gl/modules/buffer-lcm
- Purpose: Computes an I/O buffer size compatible with two block sizes, capped by a caller limit.
- Important symbols/configuration: `buffer_lcm(size_t a, size_t b, size_t lcm_max)`; uses GCD/LCM math with overflow check `lcm / b == q`; fallback defaults include `8 * 1024` when both sizes are zero.
- Dependencies/integration: `stddef-h`; used as a low-level utility where dual-file block alignment matters.
- Risks: If caller passes a too-small `lcm_max`, alignment benefit is lost; if one block size is zero, behavior intentionally degrades to fallback.
- Study notes: Good example of “best-effort alignment + hard cap” API design.

## FILE: sources/base-system/coreutils/gl/modules/cl-strtod
- Purpose: Locale-robust floating parsing: try current locale first, then C locale if needed.
- Important symbols/configuration: `cl_strtod`; parse preference is “longer successful parse wins”, ties favor current locale; keeps/restores `errno` carefully.
- Dependencies/integration: depends on `c-strtod`; `AC_REQUIRE([AC_C_RESTRICT])`; exported via `cl-strtod.h`.
- Risks: Mixed-locale numeric input can still be surprising if both locales parse different prefixes.
- Study notes: Good pattern for tolerant parsing while preserving locale semantics.

## FILE: sources/base-system/coreutils/gl/modules/cl-strtold
- Purpose: Same strategy as `cl-strtod`, but for `long double`.
- Important symbols/configuration: `cl_strtold`; implemented by compiling `cl-strtod.c` with `#define LONG 1` in `cl-strtold.c`.
- Dependencies/integration: depends on `c-strtold`; same `AC_REQUIRE([AC_C_RESTRICT])`; shares header `cl-strtod.h`.
- Risks: Macro-based dual build means behavior coupling with `cl_strtod` is tight; changes in shared template affect both.
- Study notes: Template-by-`#define` reuse minimizes duplication but requires careful review discipline.

## FILE: sources/base-system/coreutils/gl/modules/dtimespec-bound
- Purpose: Produces a safe floating bound suitable for later conversion to `timespec`-style values.
- Important symbols/configuration: inline `dtimespec_bound(double c, int err)`; special underflow handling (`ERANGE` + `0`) returns `±DBL_TRUE_MIN`; uses Rump/Zimmermann/Boldo/Melquiond successor-style adjustment.
- Dependencies/integration: `float-h`, `signbit`; implemented inline in header with extern-inline companion `.c`.
- Risks: Assumes round-to-even; behavior around NaN/Inf/underflow is deliberate and must match callers’ expectations.
- Study notes: Designed to avoid linking with `-lm` via avoiding `nextafter/copysign`.

## FILE: sources/base-system/coreutils/gl/modules/fadvise
- Purpose: Thin advisory wrapper for file access pattern hints.
- Important symbols/configuration: `fadvice_t` enum (mapped to `POSIX_FADV_*` when available), `fdadvise`, `fadvise`; errors are intentionally ignored.
- Dependencies/integration: `AC_CHECK_FUNCS_ONCE([posix_fadvise])`; depends on `ignore-value`.
- Risks: Silent failure by design; invalid enum values are possible in C and not diagnosed.
- Study notes: API prioritizes portability and “hint-only” semantics over strict correctness reporting.

## FILE: sources/base-system/coreutils/gl/modules/fadvise-tests
- Purpose: Smoke test for advisory API behavior and tolerance.
- Important symbols/configuration: `tests/test-fadvise.c` exercises valid, ignored (`NULL` stream), and intentionally invalid calls.
- Dependencies/integration: added to `TESTS`/`check_PROGRAMS`.
- Risks: Does not assert kernel-level caching effects; only checks call-path robustness.
- Study notes: This is interface-contract testing, not performance/semantic verification of OS hint handling.

## FILE: sources/base-system/coreutils/gl/modules/fd-reopen
- Purpose: Open a path and force result onto a specific file descriptor.
- Important symbols/configuration: `fd_reopen(int desired_fd, char const *file, int flags, mode_t mode)`; `open` + `dup2` + close original fd; preserves `errno`.
- Dependencies/integration: depends on `fcntl-h`; common utility for stdio fd redirection workflows.
- Risks: Caller must manage target fd lifecycle and mode/flags correctness; thread races possible if shared fds are manipulated elsewhere.
- Study notes: Clean encapsulation of a common “reopen onto exact fd” pattern.

## FILE: sources/base-system/coreutils/gl/modules/heap
- Purpose: Minimal binary heap abstraction used by sort-like logic.
- Important symbols/configuration: opaque `struct heap`; APIs `heap_alloc`, `heap_insert`, `heap_remove_top`, `heap_free`; 1-based internal array indexing; default comparator returns 0.
- Dependencies/integration: `idx`, `stdlib-safer`, `xalloc`; growth via `xpalloc`.
- Risks: Default comparator gives degenerate ordering if caller forgets to provide one; no remove-arbitrary/decrease-key APIs.
- Study notes: Lightweight max-heap tuned for simple push/pop workloads.

## FILE: sources/base-system/coreutils/gl/modules/link-tests.diff
- Purpose: Patch to test module metadata, adding gettext/intl linkage for `test-link`.
- Important symbols/configuration: `test_link_LDADD = $(LDADD) @LIBINTL@`.
- Dependencies/integration: ensures test binary links when intl symbols are required.
- Risks: If omitted, link failures can appear only on configurations needing `LIBINTL`.
- Study notes: Build-system portability fix, not runtime logic.

## FILE: sources/base-system/coreutils/gl/modules/mbbuf
- Purpose: Buffered multi-byte character reader with error-tolerant scanning.
- Important symbols/configuration: `mbbuf_t`, `mbbuf_init`, `mbbuf_topup`, `mbbuf_fill`, `mbbuf_get_char`; sentinel `MBBUF_EOF`; fallback on encoding error returns raw byte with error flag.
- Dependencies/integration: `c99`, `extern-inline`, `idx`, `mcel`, `stddef-h`; uses `read(fileno(fp),...)` and `fseterr`.
- Risks: Bypasses stdio buffering (`read` directly on fd), so mixed stdio/raw I/O use must be controlled.
- Study notes: Optimized for streaming scanners that need multibyte-aware progress with graceful corruption handling.

## FILE: sources/base-system/coreutils/gl/modules/randint
- Purpose: Uniform random integer generation over bounded ranges.
- Important symbols/configuration: `randint_source`, `randint_genmax`, `randint_choose`; rejection-sampling logic preserves uniformity and reuses leftover entropy.
- Dependencies/integration: depends on `randread`; wrappers `randint_all_new/free` manage underlying byte source lifecycle.
- Risks: Correctness depends on careful bound math; large-range behavior has entropy-loss tradeoff noted in comments.
- Study notes: Good reference implementation of bias-free bounded RNG atop byte streams.

## FILE: sources/base-system/coreutils/gl/modules/randperm
- Purpose: Generates first `h` elements of a random permutation of `0..n-1`.
- Important symbols/configuration: `randperm_new`, `randperm_bound`; uses Fisher-Yates style prefix shuffling; switches between dense array and sparse hash-backed swap strategy for large-sparse cases.
- Dependencies/integration: `randint`, `stdc_bit_width`, `stdint-h`, `xalloc`, `hash`.
- Risks: Sparse mode has frequent malloc/free churn (explicit FIXME), which can impact performance.
- Study notes: Hybrid memory/performance strategy chosen empirically (documented thresholds).

## FILE: sources/base-system/coreutils/gl/modules/randread
- Purpose: Random byte source abstraction with file-backed or internal ISAAC-backed generation.
- Important symbols/configuration: `randread_new`, `randread`, `randread_free`, handler hooks; `bytes_bound==0` selects ISAAC path; nonce seeding via `getrandom`.
- Dependencies/integration: `getrandom`, `fopen-safer`, `error`, `quote`, `unlocked-io`, `xalloc`, `rand-isaac`, etc.
- Risks: If entropy acquisition fails, construction fails; custom error handler must resolve read/EOF issues correctly if it returns.
- Study notes: Internal PRNG path is explicit fallback/estimate-aware design, with security caveats discussed in comments.

## FILE: sources/base-system/coreutils/gl/modules/randread-tests
- Purpose: Deterministic verification of ISAAC/ISAAC64 output sequence.
- Important symbols/configuration: `tests/test-rand-isaac.c` compares generated blocks against known expected vectors.
- Dependencies/integration: depends on `stringeq`; wired into `TESTS` and `check_PROGRAMS`.
- Risks: Vector drift from algorithm/seed changes will break tests; portability assumptions around reference vectors are documented.
- Study notes: Strong regression guard for PRNG core implementation stability.

## FILE: sources/base-system/coreutils/gl/modules/rename-tests.diff
- Purpose: Build patch adding intl linkage for `test-rename`.
- Important symbols/configuration: `test_rename_LDADD = $(LDADD) @LIBINTL@`.
- Dependencies/integration: avoids locale/gettext-related unresolved symbols during test linking.
- Risks: Missing this can produce platform-dependent test build failures.
- Study notes: Same class of fix as `link-tests.diff`.

## FILE: sources/base-system/coreutils/gl/modules/root-dev-ino
- Purpose: Captures and checks root directory device/inode identity for preserve-root safety.
- Important symbols/configuration: `get_root_dev_ino`, macros `ROOT_DEV_INO_CHECK` and `ROOT_DEV_INO_WARN`.
- Dependencies/integration: `dev-ino`, `lstat`, `same-inode`; supports recursive-destructive command guardrails.
- Risks: Safety depends on reliable inode/device identity semantics on target filesystem.
- Study notes: Central to `--preserve-root` fail-safe messaging and checks.

## FILE: sources/base-system/coreutils/gl/modules/skipchars
- Purpose: Skip leading character runs (or non-runs) over multibyte text/buffers.
- Important symbols/configuration: inline `skip_str_matching` and `skip_buf_matching`; predicate-driven with `mcel_scan/mcel_scanz`.
- Dependencies/integration: `extern-inline`, `mcel`; exported as header-inline utility with extern-inline `.c`.
- Risks: Predicate must tolerate `mcel_t` error cases correctly; caller must ensure valid `lim` bounds for buffer mode.
- Study notes: Compact reusable primitive for tokenization/parsing passes.

## FILE: sources/base-system/coreutils/gl/modules/smack
- Purpose: Feature-gating wrapper for Linux SMACK labeling APIs.
- Important symbols/configuration: Autoconf probes `libsmack` + header; defines `HAVE_SMACK` and `LIB_SMACK`; fallback inline stubs return `-1`; helper `is_smack_enabled()`.
- Dependencies/integration: optional link-time dependency (`-lsmack`) with `--disable-libsmack` switch and hard-fail when explicitly required.
- Risks: Runtime behavior differs significantly by build configuration; callers must handle stub failures.
- Study notes: Clean optional-security-feature pattern with compile-time and runtime checks.

## FILE: sources/base-system/coreutils/gl/modules/strnumcmp
- Purpose: Numeric string comparison without numeric conversion/overflow.
- Important symbols/configuration: public `strnumcmp`, `strintcmp`; internal `numcompare`/`fraccompare` in `strnumcmp-in.h`; handles signs, leading zeros, thousands separators, and decimal points.
- Dependencies/integration: `c-ctype`, `inline`, `stddef-h`; integer mode disables separators via out-of-range sentinels.
- Risks: Behavior is lexical-numeric hybrid and format-sensitive; malformed strings map to defined but non-obvious outcomes.
- Study notes: Algorithm trades conversion cost/overflow risk for direct string-walk logic.

## FILE: sources/base-system/coreutils/gl/modules/targetdir
- Purpose: Resolve/validate target directory operands and return usable dirfd for `openat` workflows.
- Important symbols/configuration: `target_directory_operand`, `target_dirfd_valid`; recognizes `.`-equivalent paths and returns `AT_FDCWD` optimization; uses `O_PATH` or `O_SEARCH`.
- Dependencies/integration: `attribute`, `bool`, `fcntl-h`; errno remapping improves diagnostics (`ENOTDIR` vs `EACCES`) on some platforms.
- Risks: Subtle platform differences in `O_PATH/O_SEARCH` semantics; caller must use `target_dirfd_valid` rather than raw `>=0` assumptions.
- Study notes: Good example of portability-normalized fd-return contract.

## FILE: sources/base-system/coreutils/gl/modules/xdectoint
- Purpose: Strict numeric parsing with bounds, suffix support, diagnostics, and optional quiet saturation.
- Important symbols/configuration: `xdectoimax`, `xdectoumax`, `xnumtoimax`, `xnumtoumax`; flags `XTOINT_*` control quietness and `ERANGE` vs `EOVERFLOW` semantics.
- Dependencies/integration: `error`, `quote`, `xstrtoimax/xstrtoumax`, `verify`; implementation templated via macro includes for signed/unsigned variants.
- Risks: Callers must choose flags carefully or may misreport range-vs-overflow class; default path exits on error.
- Study notes: This is “parse-or-die” infrastructure with nuanced errno policy.

## FILE: sources/base-system/coreutils/gl/modules/xfts
- Purpose: Safer wrapper around `fts_open` plus cycle-warning policy helper.
- Important symbols/configuration: `xfts_open` forces `FTS_CWDFD`, aborts via `xalloc_die` on failure; `cycle_warning_required` checks `FTS_PHYSICAL`/`FTS_COMFOLLOW` and level.
- Dependencies/integration: `stddef-h`; used by recursive traversal tools needing predictable failure behavior and cycle diagnostics.
- Risks: `xfts_open` is non-recoverable on allocation/invalid-option failures by design.
- Study notes: Separates traversal setup hard-failure policy from caller-facing cycle warning decisions.

