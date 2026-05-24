# Research: sources/base-system/coreutils/tests/shred/shred-passes.sh

Source group: `group-001220-784b905cbc5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/shred/fifo.sh`
- **Purpose:** Verifies `shred` behavior on FIFO/special-file paths, especially error selection when `open*` and `stat*` fail in sequence, and FIFO handling with/without readers.
- **Important symbols/configuration:** `uses_strace_`, dynamic `stats` list (`stat`, `statx`, `lstat`, `stat64`, `newfstatat`, etc.), `open_stat_fail()` (injects `ENXIO` for `open/openat` and `ENOSYS` for stat calls), `mkfifo_or_skip_`, `timeout`, custom `cleanup_`.
- **Dependencies:** `tests/init.sh` harness helpers (`returns_`, `compare`, `framework_failure_`, `Exit`), `strace` with `-e inject=...` support, `timeout`, FIFO support.
- **Integration role:** Regression coverage for error-propagation logic and non-regular-file rejection paths in `shred`; ensures diagnostics remain stable.
- **Risks/edge observations:** Conditional `if open_stat_fail true; then ... fi` means parts are skipped on platforms lacking required strace features; test uses `cat pipe` while FIFO name is `fifo`, which looks suspicious and may reduce reader-synchronization coverage.
- **Study notes:** Focus on how test enforces precedence of `open` errno (`ENXIO`) over follow-up stat failures and how stderr golden text locks user-visible behavior.

### `sources/base-system/coreutils/tests/shred/shred-exact.sh`
- **Purpose:** Tests `--exact` behavior and argument parsing interactions with `--remove`/`--zero`; exercises direct-I/O edge handling near file boundaries.
- **Important symbols/configuration:** loop over `opt in --exact --zero`; `truncate` to create `1MiB+1` and `1-byte` files; `shred --exact -n2`.
- **Dependencies:** shell, `truncate`, `shred`, harness helpers from `tests/init.sh`.
- **Integration role:** Guards CLI parsing correctness (options not consuming filenames) plus low-level overwrite behavior for small/misaligned sizes.
- **Risks:** No content-pattern verification after shredding; mostly pass/fail by exit code and file existence, so silent behavioral drift in overwrite data may not be caught.
- **Study notes:** File is primarily regression-oriented for historical direct-I/O corner cases and option parsing safety.

### `sources/base-system/coreutils/tests/shred/shred-passes.sh`
- **Purpose:** Validates verbose pass sequencing, remove/rename messaging, deterministic pass patterns with fixed random source, and historical uninitialized-pattern bug cases.
- **Important symbols/configuration:** golden stderr files (`exp`), `shred -v -u`, `-n20 -s4096 --random-source=Us`, loop over sizes `1 2 6 7 8` for pattern-space UMR regression.
- **Dependencies:** `dd`, `tr`, `/dev/zero`, harness compare/assert helpers.
- **Integration role:** Strong behavior lock for user-visible verbose output and internal pass order; regression net for pre-8.27 pattern initialization bug.
- **Risks:** Output-string exact matching can be brittle across wording changes/localization; reliance on deterministic random source correctness.
- **Study notes:** This is the most specification-like test in the set: it encodes expected pass schedule and lifecycle messages as contract.

### `sources/base-system/coreutils/tests/shred/shred-remove.sh`
- **Purpose:** Exercises `--remove` semantics across modes, error handling, rename strategy depth/length reduction, stdin/stdout (`-`) behavior, and retry conditions.
- **Important symbols/configuration:** `skip_if_root_`; long basename stress (`0123456789`); modes `'' '=unlink' '=wipe' '=wipesync'`; invalid `--remove=none`; rename-chain golden output; read-only dir case with `timeout`.
- **Dependencies:** filesystem permission behavior, `timeout`, harness helpers.
- **Integration role:** Regression coverage for historical infinite/very-long rename loops and filename-length leakage concerns; ensures unlink/deallocation paths are distinct and robust.
- **Risks:** Permission/ownership semantics can vary by platform/filesystem; some assertions depend on exact rename progression text.
- **Study notes:** Useful for understanding how `shred` separates overwrite/deallocate/unlink and how rename retries are constrained (only `EEXIST`).

### `sources/base-system/coreutils/tests/shred/shred-size.sh`
- **Purpose:** Tests `--size` parsing and application: rejects negative values, accepts octal/hex numeric forms.
- **Important symbols/configuration:** expected error text for `-s-2`; `-s010` and `-s0x10`; size checks via `stat --printf=%s`.
- **Dependencies:** `stat` supporting `--printf`, harness compare/fail helpers.
- **Integration role:** CLI numeric parsing regression coverage for size argument handling.
- **Risks:** Exact error-message compare may fail on formatting changes; limited to a small subset of numeric formats.
- **Study notes:** Compact parser-focused test; complements broader behavioral tests by locking conversion semantics (octal/hex).

