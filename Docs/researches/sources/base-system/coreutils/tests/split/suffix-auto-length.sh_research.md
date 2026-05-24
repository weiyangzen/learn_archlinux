# Research: sources/base-system/coreutils/tests/split/suffix-auto-length.sh

Source group: `group-001223-e2eb8c7edd03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/split/additional-suffix.sh`
- Purpose: Verifies `split --additional-suffix=...` appends suffixes correctly and rejects suffixes containing `/`.
- Important symbols/config: `split --lines=2 --additional-suffix=.txt`; expected files `xaa.txt/xab.txt/xac.txt`; negative cases `a/b` and `a/`.
- Dependencies: test harness from `tests/init.sh` (`path_prepend_`, `print_ver_`, `returns_`, `compare`, `Exit`), shell utilities `grep`, heredocs.
- Integration role: Protects filename-construction and path-safety logic in `split`.
- Risks: Error text match (`contains directory separator`) is message-fragile; relies on stderr wording.
- Study notes: Map to argument validation and output filename builder in `split` implementation.

### `sources/base-system/coreutils/tests/split/b-chunk.sh`
- Purpose: Exercises `split -n N` byte-chunk splitting and `K/N` extraction behavior across normal files and pseudo-files.
- Important symbols/config: `-n 10`, `-n 4`, `-n 2`, `-n 2/3`; `-e` (`--elide-empty-files`); varied `---io-blksize` values `1,2,4096`.
- Dependencies: `stat`, `uniq`, `sed`, `/proc/version`, `/sys/kernel/profiling` (optional), harness helpers.
- Integration role: Validates chunk sizing, extraction consistency (`xaa` vs `1/3` outputs), concatenation reconstruction, and empty-file policy.
- Risks: Kernel/proc/sys availability and behavior differ by platform; relies on GNU `stat -c`.
- Study notes: Good reference for boundaries when `N > file size` and for internal size-detection paths on non-regular files.

### `sources/base-system/coreutils/tests/split/fail.sh`
- Purpose: Confirms `split` rejects zero/invalid counts and handles extreme numeric limits safely.
- Important symbols/config: invalid forms `-b0`, `-C0`, `-l0`, `-n0`, `-n1/0`, `-n0/1`, `-n2/1`, obsolete `-0`; large limits from `getlimits_` (`$UINTMAX_MAX`, `$OFF_T_MAX`, overflow constants).
- Dependencies: harness `getlimits_`; `truncate`; environment-dependent large-file support.
- Integration role: Regression guard for CLI parsing/validation, legacy option compatibility, and overflow-safe arithmetic.
- Risks: Some large-value cases depend on FS/tool support (`truncate -s$SIZE_OFLOW`); behavior may vary on constrained systems.
- Study notes: Key for understanding numeric parser, obsolete-option compatibility (`-N`), and early failure guarantees.

### `sources/base-system/coreutils/tests/split/filter.sh`
- Purpose: Tests `split --filter=CMD` pipeline semantics, including correctness, error cases, and termination on infinite input.
- Important symbols/config: filter command uses `$FILE`; compressed roundtrip via `xz`; invalid combo check `-n 1/2 --filter`; timeout-based endless-input tests; `-e` interaction.
- Dependencies: `xz`, `timeout`, `yes`, `head`, sparse support (`require_sparse_support_`), harness.
- Integration role: Covers process management and IPC behavior when child filters consume/close early; ensures split exits correctly under SIGPIPE pressure.
- Risks: Timing-sensitive (`timeout .5`/`10`), external command availability, potential flakiness on slow CI.
- Study notes: Strong entry point for child-process lifecycle, signal handling, and bounded vs unbounded filter scheduling logic.

### `sources/base-system/coreutils/tests/split/guard-input.sh`
- Purpose: Ensures `split` refuses outputs that would overwrite input (direct file, symlink, hardlink, stdin redirection case).
- Important symbols/config: creates `xaa` then `in2` (symlink) and `in3` (hardlink); checks `split -C 6 ...` fails with exit 1.
- Dependencies: `ln`, `tee`, harness compare/returns helpers.
- Integration role: Protects data-safety guard against self-clobbering output path resolution.
- Risks: Link semantics vary on unusual FS setups; assumes default output prefix conflicts with existing `xaa`.
- Study notes: Useful for inode/path identity checks in output-open logic.

### `sources/base-system/coreutils/tests/split/l-chunk-root.sh`
- Purpose: Root-only stress test for `-n l/...` on infinite input, expecting eventual failure due to storage exhaustion.
- Important symbols/config: requires root; creates/mounts loopback ext2 image; sets isolated `TMPDIR`; tests `-n l/2` and `-n 1/2` on `/dev/zero`.
- Dependencies: `require_root_`, `dd`, `mkfs.ext2`, `mount -oloop`, `umount`, cleanup hook.
- Integration role: Verifies failure-path robustness for unbounded newline-chunk modes and temp/output filesystem interactions.
- Risks: Highly environment-dependent (mount/ext2 support, root privileges), can be slow and brittle.
- Study notes: Targets extreme “infinite producer + finite FS” behavior not covered by normal unit-sized fixtures.

### `sources/base-system/coreutils/tests/split/l-chunk.sh`
- Purpose: Comprehensive tests for newline-delineated chunk mode `-n l/N` and extraction `-n l/K/N`.
- Important symbols/config: invalid input checks (`l/1o`, invalid chunk `16/15`), expected partition tables (`exp`, `exp.elide_empty`), loop over `IO_BLKSIZE` and `N`, `-e` behavior.
- Dependencies: `stat`, `sed`, `wc`, shell arithmetic, harness utilities.
- Integration role: Core behavioral spec for line-aware partitioning, empty-chunk handling, and deterministic chunk-size patterns across buffer sizes.
- Risks: Heavy use of glob `x*`/cleanup can collide with unrelated files in unsafe dirs; debug branches add complexity.
- Study notes: Best artifact for understanding exact partition algorithm and extraction semantics, including no-trailing-newline input.

### `sources/base-system/coreutils/tests/split/line-bytes.sh`
- Purpose: Validates `-C` (`--line-bytes`) splitting correctness, memory behavior, and regression for historical hold-buffer overflow.
- Important symbols/config: memory test with `get_min_ulimit_v_`; matrix over IO size `---io=$b` and split sizes `-C1..11`; separate expectations for newline-terminated vs no-EOL input; ASAN-regression fixture around `131072`.
- Dependencies: harness memory helpers, `stat`, `paste`, `seq`.
- Integration role: Protects line-preserving byte-limit logic and buffer boundary correctness across many configurations.
- Risks: Memory-limit behavior can be platform-specific; contains a debug `cat xaa` side-effect in loop (no assertion impact).
- Study notes: Critical for off-by-one and realloc/hold-buffer edge cases in line-bytes code paths.

### `sources/base-system/coreutils/tests/split/lines.sh`
- Purpose: Baseline correctness test for `split --lines=2`.
- Important symbols/config: 5-line input; expects `xaa/xab/xac`; asserts no `xad`.
- Dependencies: harness `compare`, heredoc expected files.
- Integration role: Minimal sanity test for standard line-count mode.
- Risks: Low; straightforward deterministic fixture.
- Study notes: Good first test to run when debugging broad regressions in split output sequencing.

### `sources/base-system/coreutils/tests/split/non-utf8.sh`
- Purpose: Verifies non-UTF-8 bytes in output prefix and `--additional-suffix` are preserved byte-for-byte.
- Important symbols/config: `bad_unicode` helper generates non-UTF-8 name components; tests `split -b1` with custom prefix and suffix.
- Dependencies: harness-provided `bad_unicode`; FS/shell support for such filenames.
- Integration role: Guards against unintended Unicode normalization/replacement in filename handling.
- Risks: Skips on systems lacking invalid-byte filename support; shell quoting must remain exact.
- Study notes: Relevant to multibyte/locale boundary between CLI parsing and raw filesystem byte APIs.

### `sources/base-system/coreutils/tests/split/numeric.sh`
- Purpose: Tests `--numeric-suffixes[=from]` and `--hex-suffixes[=from]` generation and validation.
- Important symbols/config: modes `numeric`/`hex`; starts `0` and `9`; format checks `x%02d`/`x%02x`; invalid start/width cases (`-a 3 ...=1000`, `=-1`, `=one`).
- Dependencies: `seq`, harness compare/returns.
- Integration role: Ensures suffix-base conversion, start-offset handling, and early width validation are correct.
- Risks: Depends on exact suffix width behavior (`%02` expectation) and filename patterns.
- Study notes: Directly maps to suffix counter/base logic shared with autosizing behavior.

### `sources/base-system/coreutils/tests/split/r-chunk.sh`
- Purpose: Validates round-robin chunk mode `-n r/...` including extraction `r/K/N`, no-EOL input, and low-FD fallback.
- Important symbols/config: `r/10` empty-file behavior with/without `-e`; main case `r/3`; extraction files `r1/r2/r3`; FD-stress via `(ulimit -n 20; ... -n r/30)`.
- Dependencies: `yes`, `head`, `ulimit`, `stat`, harness.
- Integration role: Covers distribution algorithm, chunk extraction equivalence, and append-mode fallback when many outputs exceed open-FD limits.
- Risks: `ulimit` behavior may differ by shell/OS; assumes GNU utilities for `stat -c`.
- Study notes: Primary reference for file-descriptor pressure path and round-robin ordering.

### `sources/base-system/coreutils/tests/split/record-sep.sh`
- Purpose: Tests custom record separator `-t` across several split modes and validates separator option edge cases.
- Important symbols/config: separators newline, NUL (`'\0'`), and `:`; modes `--lines`, `--line-bytes`, `--number=l/3`, `--number=r/3`; negative CLI cases (`-t` missing arg, multi-char, conflicting repeats).
- Dependencies: `tr`, harness `warn_`, `returns_`, `compare`.
- Integration role: Ensures delimiter abstraction is honored consistently across splitting algorithms and option parsing.
- Risks: Handling of NUL in shell variables/`tr` can be subtle; tests rely on implementation-specific escape handling.
- Study notes: Useful for understanding how “record” generalizes beyond newline in split internals.

### `sources/base-system/coreutils/tests/split/split-io-err.sh`
- Purpose: Ensures write-side I/O errors are reported correctly and abort further outputs.
- Important symbols/config: symlink `xaa -> /dev/full` to force `ENOSPC`; expected stderr `split: xaa: $ENOSPC`; directory collision case `mkdir xaa`.
- Dependencies: `/dev/full`, `getlimits_` for `$ENOSPC`, harness compare/returns.
- Integration role: Regression coverage for error propagation/exit code and stop-on-first-output-failure semantics.
- Risks: `/dev/full` may be unavailable (test skips); message comparison depends on localized/system error string.
- Study notes: Focus on error-path behavior differences vs related tools (`csplit` cleanup note in comments).

### `sources/base-system/coreutils/tests/split/suffix-auto-length.sh`
- Purpose: Tests automatic suffix width expansion behavior, especially with numeric suffixes and `--number`.
- Important symbols/config: verifies no auto-widening when explicit start used (`--numeric=89`), widening when start omitted, matrix over prefixes/additional suffixes, `--number=r/100` with starts `1` vs `100`, regression for divisible-by-base case (`--number=110`).
- Dependencies: `truncate`, `ls|wc`, harness.
- Integration role: Protects nuanced filename-ordering semantics across single-run vs multi-run usage patterns.
- Risks: Filename glob patterns (`$prefix*[0-9]*`) can overmatch in dirty dirs; relies on deterministic file counts.
- Study notes: Important for understanding interaction between suffix generation policy and user workflows spanning multiple runs.

### `sources/base-system/coreutils/tests/split/suffix-length.sh`
- Purpose: Verifies explicit suffix length `-a` behavior, exhaustion errors, verbose creation output, and independence from split mode options.
- Important symbols/config: 27-byte input forcing suffix-space exhaustion at `-a1`; expected error `output file suffixes exhausted`; success at `-a2`; checks byte-by-byte file contents; early fail for `-a2 -n1000`.
- Dependencies: `cut`, `expr`, `tr`, harness compare/returns.
- Integration role: Canonical coverage for suffix namespace sizing and early validation before output creation.
- Risks: Relies on exact error message text; cleanup with `x*` patterns assumes isolated test dir.
- Study notes: Connects suffix-width constraints with mode-agnostic behavior (`-b`, `-l`, `-C`, `-n`).

