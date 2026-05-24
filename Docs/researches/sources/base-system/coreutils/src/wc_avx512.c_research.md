# Research: sources/base-system/coreutils/src/wc_avx512.c

Source group: `group-001167-982df6f65335`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `unexpand.c`
- **Purpose**: Implements `unexpand`, converting blanks to tabs (default: leading blanks only; `-a` converts throughout line; `-t/--tabs` custom stops; `--first-only` overrides `-a`).
- **Important symbols/config**: `convert_entire_line` and tab-stop APIs from `expand-common.h`; multibyte path via `mbbuf_t`, `mcel_t`, `c32issep`, `c32width`; `pending_blank` buffer tracks actual blank bytes (locale-safe).
- **Dependencies**: `expand-common.h` (tab parsing/iteration and file list), gnulib/system helpers (`xmalloc`, `error`, i18n, `close_stdout`), multibyte scanning modules.
- **Integration role**: Front-end CLI wrapper around shared expand/unexpand tab-stop logic; processes multiple files via `next_file`.
- **Risks**: Complex state machine (`column`, `tab_index`, `one_blank_before_tab_stop`, backspace handling) is regression-prone; very long lines guarded by checked arithmetic but still sensitive to width semantics for unusual Unicode.
- **Study notes**: Option interaction is key: `-t` implies `convert_entire_line=true`, then `--first-only` can force false afterward.

### `uniq.c`
- **Purpose**: Implements `uniq`: filters adjacent duplicate lines with modes for unique-only, repeated-only, all repeated, grouped display, counting, case-insensitive compare, field/char skipping.
- **Important symbols/config**: Global mode flags (`output_unique`, `output_first_repeated`, `output_later_repeated`, `count_occurrences`); enums `delimit_method` and `grouping_method`; `find_field()` + `different()` drive comparison domain.
- **Dependencies**: `linebuffer` for delimited line reads, `skipchars`/`mcel` for multibyte-aware skipping, `memcasecmp`, `xstrtol`, `argmatch`, `posixver`.
- **Integration role**: Standalone text filter but follows coreutils conventions for diagnostics, i18n, and option parsing (including obsolete `+N`/digit style handling).
- **Risks**: Many mutually exclusive/meaningless option combinations; subtle behavior differences between optimized “print immediately” path and general path; overflow guard on `match_count`.
- **Study notes**: Grouping (`--group`) is intentionally separate from `-D/--all-repeated`; not all combinations are allowed by design.

### `unlink.c`
- **Purpose**: Minimal `unlink` utility calling system `unlink(2)` on exactly one operand.
- **Important symbols/config**: `parse_gnu_standard_options_only` for `--help/--version`; strict operand count checks.
- **Dependencies**: `system.h`, `long-options.h`, `quote.h`, libc `unlink`.
- **Integration role**: Thin compatibility CLI exposing syscall semantics in coreutils style.
- **Risks**: No recursive or safeguard logic by design; behavior entirely OS/filesystem dependent.
- **Study notes**: Good reference for smallest “coreutils program skeleton.”

### `uptime.c`
- **Purpose**: Prints current time, uptime duration, logged-in user count, and load averages.
- **Important symbols/config**: `print_uptime()` computes user entries and boot time from UTMP records; fallback diagnostics when boot time/time/load unavailable.
- **Dependencies**: `readutmp`, `fprintftime`, `getloadavg`, localization/plural helpers.
- **Integration role**: Reuses UTMP parsing infrastructure shared with `who`/`users`.
- **Risks**: Assumes `readutmp` provides BOOT_TIME entry; platform differences in UTMP quality can degrade output/status.
- **Study notes**: Exit status is max of read failure and print-time failure, so partial output may still return failure.

### `users.c`
- **Purpose**: Prints currently logged-in usernames from UTMP, sorted lexicographically.
- **Important symbols/config**: `list_entries_users()` collects `extract_trimmed_name()` output, `qsort`s via `userid_compare`, prints space-separated line.
- **Dependencies**: `readutmp` (with `READ_UTMP_USER_PROCESS`), coreutils alloc/error helpers.
- **Integration role**: Lightweight UTMP consumer focused only on user names.
- **Risks**: Sorting all names requires memory proportional to sessions; no deduplication (matches traditional behavior).
- **Study notes**: Shares CLI structure and FILE override behavior with `uptime`/`who`.

### `wc.c`
- **Purpose**: Full `wc` implementation for lines/words/chars/bytes/max-line-length, totals, and `--files0-from`.
- **Important symbols/config**: Global print flags and totals; `total_mode` (`auto/always/only/never`); `wc()` has multiple fast/slow paths (bytes-only, linecount-only, multibyte word scan); SIMD linecount dispatch hooks.
- **Dependencies**: gnulib modules (`argv-iter`, `readtokens0`, `physmem`, `fadvise`, `stat-size`, `xbinary-io`, `cpu-supports`) and local `wc.h`.
- **Integration role**: Performance-critical text counter with architecture-specific acceleration integration and robust stream/file handling.
- **Risks**: High complexity in multibyte decoding and fallback behavior on encoding errors; many edge cases (`--files0-from=-`, zero-length filenames, procfs size quirks, overflow of totals).
- **Study notes**: `print_chars` may piggyback on bytes in single-byte locales; non-breaking-space handling intentionally depends on `POSIXLY_CORRECT`.

### `wc.h`
- **Purpose**: Declares SIMD linecount interface and `struct wc_lines`.
- **Important symbols/config**: `struct wc_lines { err, lines, bytes }`; function prototypes for AVX2/AVX512/NEON implementations.
- **Dependencies**: `<stdint.h>` and architecture-specific compilation units.
- **Integration role**: Contract between `wc.c` dispatcher and ISA-specialized counters.
- **Risks**: ABI mismatch risk if struct/prototypes diverge across files.
- **Study notes**: Keeps accelerated modules isolated behind a tiny, stable API.

### `wc_avx2.c`
- **Purpose**: AVX2 newline counter backend for `wc` line/byte path.
- **Important symbols/config**: `_mm256_cmpeq_epi8` + `_mm256_movemask_epi8` + `__builtin_popcount`; scalar tail loop for remainder bytes.
- **Dependencies**: `x86intrin.h`, `IO_BUFSIZE`, `read(2)`, `wc.h`.
- **Integration role**: Selected at runtime by `wc.c` when AVX2 is supported.
- **Risks**: Uses aligned vector loads (`_mm256_load_si256`) on stack buffer; relies on compiler/ABI alignment of `__m256i` array.
- **Study notes**: Returns errno in `wc_lines.err`; does not handle words/chars, only lines+bytes.

### `wc_avx512.c`
- **Purpose**: AVX-512 variant of SIMD newline counting.
- **Important symbols/config**: `_mm512_cmpeq_epi8_mask` and `__builtin_popcountll` on 64-byte chunks; scalar remainder.
- **Dependencies**: `x86intrin.h`, `wc.h`, low-level I/O.
- **Integration role**: Preferred over AVX2 when runtime detects `avx512f` + `avx512bw`.
- **Risks**: Same alignment sensitivity as AVX2; AVX-512 throttling/platform variance may affect real gains.
- **Study notes**: Simple structure mirrors AVX2 backend, easing comparative maintenance.

### `wc_neon.c`
- **Purpose**: AArch64 NEON newline counter backend.
- **Important symbols/config**: 8192-byte chunk processing; compares bytes to `'\n'`, accumulates `-1` masks in signed vectors, then subtracts reduced sums from `lines`.
- **Dependencies**: `arm_neon.h`, `alignas(16)` buffer, `wc.h`.
- **Integration role**: Runtime-selected on ARM when ASIMD appears available/enabled.
- **Risks**: Signed-accumulator trick is subtle; correctness depends on fixed chunking (128 iterations) avoiding int8 overflow.
- **Study notes**: More aggressive reduction strategy than x86 versions, likely tuned for ARM throughput.

### `who.c`
- **Purpose**: Implements `who` with many output modes (`-a/-b/-d/-l/-p/-r/-t/-u/-q/-m/-T`, `--lookup`) and UTMP record type rendering.
- **Important symbols/config**: Many global mode flags (`need_*`, `include_*`); `scan_entries()` dispatches per UTMP type; `print_user()` computes tty writability/idle and optional host canonicalization.
- **Dependencies**: `readutmp`, `canon-host`, `hard-locale`, `xvasprintf`, tty/stat APIs, optional group lookup for `TTY_GROUP_NAME`.
- **Integration role**: Most feature-rich UTMP viewer; foundational for understanding session/process record formatting in coreutils.
- **Risks**: Complex mode interactions and historical compatibility behavior (`ARG1 ARG2` implies `-m`); DNS lookup (`--lookup`) can add latency/failure variability.
- **Study notes**: Time format switches between locale-sensitive and fixed numeric format based on `hard_locale(LC_TIME)`.

### `whoami.c`
- **Purpose**: Prints effective username (`id -un` equivalent).
- **Important symbols/config**: `geteuid()` + `getpwuid()` lookup; strict no-extra-operand enforcement.
- **Dependencies**: libc passwd APIs, coreutils option/error scaffolding.
- **Integration role**: Minimal identity utility in coreutils suite.
- **Risks**: NSS/user database failures propagate as fatal error.
- **Study notes**: Tiny reference for EUID-to-name resolution path.

### `yes.c`
- **Purpose**: Repeatedly emits a line (`"y"` or provided strings) until write failure/signal.
- **Important symbols/config**: `repeat_pattern()` grows pattern buffer exponentially; optional zero-copy fast path `splice_write()` using `vmsplice`/`splice` and pipe size tuning.
- **Dependencies**: `full-write`, `isapipe`, `splice` helpers, aligned allocation, low-level fd I/O.
- **Integration role**: Throughput-focused producer utility; showcases Linux-specific optimization behind portable fallback.
- **Risks**: Splice path is platform/FS dependent and falls back silently by return value; infinite output semantics mean any unexpected write-side behavior becomes user-visible immediately.
- **Study notes**: First does minimal direct write before expensive setup; also tries to reuse argv string storage to avoid extra allocation.

