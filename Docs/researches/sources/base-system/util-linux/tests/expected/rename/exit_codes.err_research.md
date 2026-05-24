# Research: sources/base-system/util-linux/tests/expected/rename/exit_codes.err

Source group: `group-009366-fa1e23df1b79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/rename/basic`
- **Purpose:** Golden stdout for the “basic” rename scenario set; validates default rename transformations across plain files, spaces, wildcard-like names, repeated-substring replacement, empty-pattern behavior, and directory rename.
- **Important symbols/config:** Literal lines like `` `old' -> `new' `` define exact expected formatting; probe lines (`what is ... doing here?`) likely assert pattern matching edge cases are handled, not shell-expanded unexpectedly.
- **Dependencies:** Relies on pre-created fixture files/dirs with specific names (`rename_basic.*`, `rename_all file with spaces.*`, `rename_zz_last_*`, `rename_dir`).
- **Integration role:** Acts as regression oracle for rename output and substitution semantics (including “last occurrence” style cases and empty-pattern expansion).
- **Risks:** Highly brittle to output-format changes (quoting/backticks), locale differences, or altered rename algorithm details.
- **Study notes:** Cross-check with the corresponding test driver to confirm which rename options are active for each block and why probe text is intentionally present.

### `sources/base-system/util-linux/tests/expected/rename/copy`
- **Purpose:** Expected stdout for copy-mode behavior: successful copies and skip-on-existing handling.
- **Important symbols/config:** `Skipping existing file:` confirms non-overwrite policy in this scenario.
- **Dependencies:** Fixture files where `.1` and `.2` are copyable and destination `.3` already exists.
- **Integration role:** Verifies copy path does not blindly overwrite and reports skipped targets consistently.
- **Risks:** If overwrite defaults/options change, this fixture will fail even if behavior is intentional.
- **Study notes:** Pair with `copy.err` to understand full copy-mode matrix (success + unsupported type failure).

### `sources/base-system/util-linux/tests/expected/rename/copy.err`
- **Purpose:** Golden stderr for unsupported file-type copy failure.
- **Important symbols/config:** `cannot copy (unsupported file type)` is the key diagnostic string.
- **Dependencies:** Requires a fixture object `rename_copy_unsupported_foo` of a non-copy-supported type.
- **Integration role:** Ensures error classification and user-facing message are stable for unsupported copy inputs.
- **Risks:** Errno/message wording changes can break test without semantic regression.
- **Study notes:** Confirm whether test asserts exact text or pattern; exact-match tests are fragile across platforms.

### `sources/base-system/util-linux/tests/expected/rename/exit_codes`
- **Purpose:** Expected stdout validating rename exit-code semantics for no-op, partial success, and success cases.
- **Important symbols/config:** `RENAME_EXIT_NOTHING: 4`, `RENAME_EXIT_SOMEOK: 2`, `EXIT_SUCCESS: 0` expose command-specific status contract.
- **Dependencies:** Scenario needs mixed outcomes (some renamed, some blocked) to trigger each code.
- **Integration role:** Guards CLI contract relied on by scripts/automation that branch on return codes.
- **Risks:** Exit-code policy changes are high-impact; stale fixtures can mask intended contract updates if not synchronized with docs.
- **Study notes:** Verify constants against rename source/header definitions and man page behavior notes.

### `sources/base-system/util-linux/tests/expected/rename/exit_codes.err`
- **Purpose:** Golden stderr for the failing item in the partial-success exit-code scenario.
- **Important symbols/config:** `failed: Is a directory` indicates attempted rename collision/type mismatch.
- **Dependencies:** Destination path prepared as directory (`rename_exit_codes.2`) to force failure.
- **Integration role:** Complements `exit_codes` stdout by proving one member fails while overall run returns “some ok”.
- **Risks:** Filesystem/OS message variations may differ (`Is a directory` text).
- **Study notes:** Check whether test harness normalizes stderr or requires exact OS-dependent string.

### `sources/base-system/util-linux/tests/expected/rename/overwrite`
- **Purpose:** Expected stdout for overwrite policy test.
- **Important symbols/config:** Single line `Skipping existing file: 'rename_to'` signals default non-destructive behavior.
- **Dependencies:** Existing target path `rename_to`.
- **Integration role:** Regression check that rename does not overwrite without explicit force option.
- **Risks:** Any default-policy shift (or option parsing regression) will surface here quickly.
- **Study notes:** Compare with tests for explicit overwrite/force flags to map full policy surface.

### `sources/base-system/util-linux/tests/expected/rename/subdir`
- **Purpose:** Broad integration fixture covering renames in subdirectories, symlink payload changes, fullpath operations, and empty-`from` transformations.
- **Important symbols/config:** Structured blocks (`== files ==`, `== symlinks ==`, `== fullpath ==`, `== empty 'from' ==`) indicate multi-phase assertions in one test.
- **Dependencies:** Complex fixture tree with directories (`rename_aa`, `rename_ab`, path test dirs), symlinks (`sublink.*`, `rename_link`), and relative/full path invocations.
- **Integration role:** High-value end-to-end oracle for path handling, link text substitution, and behavior with `./` prefixes and destination subdirs.
- **Risks:** Most platform-sensitive fixture: symlink semantics, path normalization, and exact listing order can vary.
- **Study notes:** Inspect generating test script for ordering guarantees and whether lines like repeated `rename/xa` are from multiple symlink reads.

### `sources/base-system/util-linux/tests/expected/rename/symlink`
- **Purpose:** Expected stdout for symlink-focused rename behavior.
- **Important symbols/config:** `rename_slink.N: 'old' -> 'new'` appears to validate link-content rewrite; later file rename lines validate symlink filename rename.
- **Dependencies:** Symlink fixtures `rename_slink.1..3`, expected targets (`target` output confirms link resolution/readback).
- **Integration role:** Separates symlink-content operations from normal file rename semantics.
- **Risks:** Symlink handling differs by mode/options; ambiguous behavior if test context (follow vs no-follow) is unclear.
- **Study notes:** Correlate with `symlink.err` to identify intentionally broken symlink/path case.

### `sources/base-system/util-linux/tests/expected/rename/symlink.err`
- **Purpose:** Golden stderr for failing symlink case.
- **Important symbols/config:** `No such file or directory` on `rename_slink.3` confirms missing target/path handling.
- **Dependencies:** Fixture where one symlink operation should fail while others succeed.
- **Integration role:** Ensures error reporting remains precise in mixed-success symlink runs.
- **Risks:** Exact errno text can vary by locale/platform.
- **Study notes:** Verify whether this failure contributes to a non-zero aggregate exit code in the paired test case.

