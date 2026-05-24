# Research: sources/base-system/zstd/tests/cli-tests/progress/no-progress.sh.stderr.glob

Source group: `group-009621-8a37a77c8b86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/tests/cli-tests/progress/no-progress.sh`
- **Purpose:** Exercises CLI cases where progress output must *not* appear, across compression and decompression, file/pipe combinations, and single/multi-file modes.
- **Important symbols/configuration:** Uses `set -e`; sources `"$COMMON/platform.sh"`; relies on `println` and `$INTOVOID`; argument matrix includes `-q`, `-qq --progress`, `--no-progress`, and `-v` combinations.
- **Dependencies:** `zstd` executable and the shared CLI test harness utilities from `platform.sh`.
- **Integration role:** Driver script for stderr golden matching (`no-progress.sh.stderr.glob`), validating precedence/interaction between verbosity, quiet, and progress flags.
- **Risks:** Duplicate shebang line is harmless but noisy; behavior is sensitive to CLI output wording/order; tests can become brittle if status text changes.
- **Study notes:** The matrix checks precedence expectations, especially that `--no-progress` suppresses progress even when stderr is treated as console and verbosity is enabled.

### `sources/base-system/zstd/tests/cli-tests/progress/no-progress.sh.stderr.glob`
- **Purpose:** Golden stderr pattern file for `no-progress.sh`, asserting which non-progress messages are allowed.
- **Important symbols/configuration:** Glob wildcards (`*`) absorb variable text; sections are keyed by `args = ...` and per-operation labels.
- **Dependencies:** Consumed by the CLI test runner’s stderr glob matcher.
- **Integration role:** Encodes expected absence of progress lines while still permitting normal result/status lines (file names, `2 files compressed/decompressed`, verbose banner under `-v`).
- **Risks:** Tight coupling to stderr phrasing can cause false failures after benign message-format updates.
- **Study notes:** Useful for reading precedence behavior: `-q`/`-qq` cases are mostly silent; `--no-progress ... -v` still shows verbose metadata but not progress meter lines.

### `sources/base-system/zstd/tests/cli-tests/progress/progress.sh`
- **Purpose:** Exercises CLI cases where progress information *should* be printed.
- **Important symbols/configuration:** Sources `platform.sh`; `set -e`; test arg sets include `--progress`, `--fake-stderr-is-console`, and `--progress --fake-stderr-is-console -q`.
- **Dependencies:** `zstd` plus shared harness helpers (`println`, `$INTOVOID`).
- **Integration role:** Companion to `no-progress.sh`; validates positive progress-output paths for the same operation matrix (file↔pipe, compress/decompress, multi-file).
- **Risks:** Depends on stderr behavior under pseudo-console mode; fragile against output-format changes.
- **Study notes:** Includes `-q` with explicit `--progress` to verify progress output can still be expected under quiet mode when progress is requested.

### `sources/base-system/zstd/tests/cli-tests/progress/progress.sh.stderr.glob`
- **Purpose:** Golden stderr pattern file for `progress.sh`, asserting presence of progress-related output patterns.
- **Important symbols/configuration:** Uses wildcard patterns like `*Read:*...` and operation markers to confirm progress/status emission by scenario.
- **Dependencies:** Test harness glob matcher and exact operation ordering from `progress.sh`.
- **Integration role:** Defines acceptance criteria for progress-visible behavior, including differences between explicit `--progress` and console-detection simulation.
- **Risks:** Highly output-text dependent; progress label/token changes can invalidate expectations quickly.
- **Study notes:** Shows nuanced behavior: with only `--fake-stderr-is-console`, progress appears for some file-based operations but not every pipe path; explicit `--progress` broadens expected progress visibility.

