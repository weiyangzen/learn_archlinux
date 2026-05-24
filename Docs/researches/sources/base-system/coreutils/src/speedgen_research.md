# Research: sources/base-system/coreutils/src/speedgen

Source group: `group-001164-919b64c2fa59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/src/shuf.c`

- **Purpose:** Implements `shuf` line permutation and random sampling for three input modes: stdin/file lines, `-e` argv lines, and `-i LO-HI` numeric ranges.
- **Important symbols/config:** `RESERVOIR_MIN_INPUT` (8 MiB heuristic), `read_input_reservoir_sampling`, `read_input`, `write_permuted_*`, `write_random_*`, options `-n/-r/-z/--random-source/-o`.
- **Dependencies:** `randint`/`randperm` for RNG and permutations, `linebuffer` for streaming lines, `read-file` for full-buffer reads, `xstrtol` parsing, `fadvise`/`stdio--` wrappers, gettext/error helpers.
- **Integration role:** Bridges CLI policy to two data paths: full in-memory permutation vs reservoir sampling when `-n` on large non-repeating input; central random source initialized via `randint_all_new`.
- **Risks:** Reservoir path complexity (off-by-one/overflow sensitivity), mixed `size_t`/`idx_t`/`randint` conversions, full-read path can consume large memory, TODO notes unresolved pipe-threshold optimization.
- **Study notes:** Key decision point is `repeat || unlimited-head || input_size<=threshold`; `ahead_lines` clamps output count; `-r` bypasses permutation and samples with replacement.

## `sources/base-system/coreutils/src/sleep.c`

- **Purpose:** Implements `sleep` with one or more duration operands and suffixes (`s/m/h/d`), summing to one total delay.
- **Important symbols/config:** `apply_suffix`, `dtimespec_bound` saturation/validation, `cl_strtod` parsing, `xnanosleep` runtime sleep.
- **Dependencies:** `long-options` standard GNU option handling, locale/error/quote helpers, timespec-bound helpers.
- **Integration role:** Thin CLI utility: parse all args, validate nonnegative intervals, compute bounded total seconds, execute one sleep syscall wrapper.
- **Risks:** Floating-point rounding behavior for large/precise durations; locale-dependent parsing interactions are mediated by `cl_strtod` but still worth confirming in tests.
- **Study notes:** Invalid token detection is strict (`*p && *(p+1)` disallows extra junk beyond optional single suffix); failures are accumulated then reported via `usage(EXIT_FAILURE)`.

## `sources/base-system/coreutils/src/sort.c`

- **Purpose:** Full GNU `sort` engine: key parsing, locale-aware comparisons, in-memory and external merge sort, check mode, unique mode, random/hash mode, parallel sorting.
- **Important symbols/config:** `struct line`, `struct buffer`, `struct keyfield`, `merge_node` tree, `sort_buffer_policy`, `nmerge`, `sort_size`, `eolchar`, `tab`, `unique/stable/reverse/debug`.
- **Dependencies:** Heavy gnulib/system stack: collation (`xmemcoll`), numeric/version compare (`strnumcmp`, `filevercmp`), memory/CPU probes (`physmem`, `nproc`), hashing/heap, temp/process management (`spawn`, `waitpid`, signals), optional OpenSSL MD5 dynamic link for `-R`.
- **Integration role:** Coreutils high-complexity component coordinating CLI semantics, locale behavior, temporary-file lifecycle, multiprocess compression/decompression pipelines, and multithreaded merge scheduling.
- **Risks:** Very high complexity and statefulness (signals, temp files, child processes, thread queueing); locale corner cases (multibyte separators/known FIXME limits); FD exhaustion paths and retry logic are subtle.
- **Study notes:** Main architectural split is: parse/inherit key options → choose check/merge/sort path → internal sort runs sequential or threaded divide+merge tree → external merge if data exceeds memory; cleanup robustness is signal-aware (`cs_enter/cs_leave`, `exit_cleanup`).

## `sources/base-system/coreutils/src/speedgen`

- **Purpose:** Build-time shell generator that emits a C header mapping `speed_t` baud constants to numeric values and back.
- **Important symbols/config:** `defspeeds` fallback list, generated `TERMIOS_SPEED_T_SANE` macro, generated `baud_to_value` and `value_to_baud`.
- **Dependencies:** POSIX shell utilities (`sed`, `sort`, `uniq`, `printf`), compiler-preprocessed `#define B...` inputs from `termios.h` context.
- **Integration role:** Produces portable compatibility glue used by serial/terminal-related code where `Bnnn` may not be identity-mapped.
- **Risks:** Assumes toolchain availability and predictable preprocessing patterns; fallback list can lag platform-specific baud additions.
- **Study notes:** Script is defensive: traps cleanup, merges discovered and fallback speeds, and emits fast-path identity behavior when all available `B*` constants map to numeric equivalents.

## `sources/base-system/coreutils/src/splice.h`

- **Purpose:** Shared helper for splice/vmsplice-enabled code paths, including pipe-size tuning.
- **Important symbols/config:** `HAVE_VMSPLICE` gate, implied `HAVE_SPLICE`, `SPLICE_PIPE_SIZE` (512 KiB), `increase_pipe_size`.
- **Dependencies:** Compile-time feature macros and `fcntl` support for `F_SETPIPE_SZ`/`F_GETPIPE_SZ`.
- **Integration role:** Centralizes conditional availability and runtime pipe-capacity probing, returning a usable capacity fallback (64 KiB).
- **Risks:** Linux-/kernel-specific assumptions around pipe sizing and `/proc` limits; portability relies entirely on feature guards.
- **Study notes:** Designed to fail soft: attempts to raise size, falls back to querying current, then to static default if both fail.

## `sources/base-system/coreutils/src/split.c`

- **Purpose:** Implements `split` across multiple strategies: fixed bytes, fixed lines, line-bytes cap, chunk-based extraction/distribution, and round-robin.
- **Important symbols/config:** `Split_type` enum, suffix machinery (`suffix_length`, `suffix_alphabet`, `numeric_suffix_start`, `next_file_name`), `--filter` pipeline state (`filter_pid`, `open_pipes`), separator `eolchar`.
- **Dependencies:** low-level I/O and portability helpers (`full-write`, `fd-reopen`, `ioblksize`, `temp-stream`, `xalignalloc`, `xstrtol/xdectoint`), process control (`posix_spawn`, `waitpid`, signals), advisory I/O (`fadvise`).
- **Integration role:** Converts CLI mode to one of several streaming algorithms (`bytes_split`, `lines_split`, `line_bytes_split`, `lines_chunk_split`, `bytes_chunk_extract`, `lines_rr`) and coordinates output naming/filter execution.
- **Risks:** Many mode-specific edge cases (FD pressure in round-robin, filter EPIPE behavior, suffix exhaustion/widening, chunk math overflow boundaries); filter mode adds process lifecycle failure surfaces.
- **Study notes:** Notable robustness features: input-size fallback to temp file when unknown, anti-self-overwrite checks, and explicit creation/truncation of expected output slots even when empty files are possible.

