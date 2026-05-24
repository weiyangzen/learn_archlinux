# Research: sources/base-system/util-linux/tests/ts/rename/exit_codes

Source group: `group-009486-4459c73a3250`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/rename/basic`
- **Purpose**: Core behavioral smoke test for `rename` across common replacement modes: default first match, `--all`, `--last`, empty `from` string, and directory-name replacement in a path.
- **Important symbols/config**: `TS_TOPDIR`, `TS_DESC`, `ts_init`, `ts_check_test_command "$TS_CMD_RENAME"`, `ts_cd "$TS_OUTDIR"`, `ts_finalize`; output routed to `"$TS_OUTPUT"`/`"$TS_ERRLOG"`.
- **Dependencies**: util-linux test harness (`functions.sh`), shell utilities (`touch`, `rm`, `mkdir`, `rmdir`), glob/brace expansion behavior.
- **Integration role**: Baseline regression net for rename semantics and filename edge cases (spaces, repeated substrings, empty pattern, path component changes).
- **Risks**: Relies on shell glob expansion patterns; unquoted loop vars (`[ ! -f $i ]`) can be fragile with unusual filenames; behavior for empty pattern and path slash handling can be platform-sensitive.
- **Study notes**: Good map of intended option semantics; especially useful for understanding how `--all`/`--last` differ and how rename interacts with directory path fragments.

### `sources/base-system/util-linux/tests/ts/rename/copy`
- **Purpose**: Validates `--copy` mode: regular files, symlinks, unsupported types (directory), and interaction with `--no-overwrite`.
- **Important symbols/config**: `--copy`, `--verbose`, `--no-overwrite`; explicit content checks (`cat`), symlink target checks (`readlink`), and negative assertion for directory copy.
- **Dependencies**: same harness plus `echo`, `cat`, `ln -s`, `readlink`, `mkdir/rmdir`.
- **Integration role**: Extends rename coverage from pure rename to duplication semantics and safety behavior.
- **Risks**: Newer test (2026) may assume newer CLI behavior; unquoted redirections/vars are mostly safe here but stylistically inconsistent with other tests.
- **Study notes**: Key for understanding expected copy semantics parity (data/link target preserved) and non-overwrite guarantees.

### `sources/base-system/util-linux/tests/ts/rename/exit_codes`
- **Purpose**: Confirms exit-status contract for no matches, full success, and partial success/failure conditions.
- **Important symbols/config**: Captures `$?` after each rename and logs labels (`RENAME_EXIT_NOTHING`, `EXIT_SUCCESS`, `RENAME_EXIT_SOMEOK`).
- **Dependencies**: harness + `touch`, `mkdir/rmdir`, `rm`.
- **Integration role**: Guards scripting/API compatibility where callers rely on precise exit codes rather than only stdout/stderr text.
- **Risks**: Outcome depends on filesystem state manipulations (creating conflicting dir); if setup drifts, expected partial-success path may not trigger.
- **Study notes**: Useful reference for operational semantics; combine with rename source constants to map numeric meanings.

### `sources/base-system/util-linux/tests/ts/rename/overwrite`
- **Purpose**: Minimal check that `--no-overwrite` prevents replacing an existing target.
- **Important symbols/config**: `--no-overwrite` with source `rename_from` and existing `rename_to`.
- **Dependencies**: harness + `touch`, `rm`.
- **Integration role**: Focused guardrail test for destructive-write prevention.
- **Risks**: Very thin assertions (does not explicitly inspect contents/exit code in-script), so relies on harness log diff expectations.
- **Study notes**: Pair with `copy` test’s `--no-overwrite` case for broader overwrite policy coverage.

### `sources/base-system/util-linux/tests/ts/rename/subdir`
- **Purpose**: Exercises rename behavior in subdirectories, full-path substitutions, symlink-target rewriting in nested paths, and empty-`from` behavior with relative paths.
- **Important symbols/config**: `--symlink`, path-like replacements (`./rename_path1` -> `./rename_path2`, `rename_path_a/test2` -> `rename_path_b/test2`), `find` output snapshots for state verification.
- **Dependencies**: harness + `mkdir`, `touch`, `find`, `ln -s`, `readlink`, `rm/rmdir`.
- **Integration role**: High-value path-handling regression suite covering interactions between name substitution and directory separators.
- **Risks**: Heavily path/glob dependent; assumes predictable `find` output ordering and shell expansion; can be sensitive across OS/filesystem nuances.
- **Study notes**: Best file for understanding rename’s treatment of whole paths vs basename fragments and symlink payload rewriting.

### `sources/base-system/util-linux/tests/ts/rename/symlink`
- **Purpose**: Validates symlink-specific behavior with `--symlink` and default behavior without it, including broken-link and missing-file error normalization.
- **Important symbols/config**: `--symlink --verbose`, `readlink` checks, `sed -i` normalization of platform-specific error strings in `"$TS_ERRLOG"`.
- **Dependencies**: harness + `ln -s`, `readlink`, `sed`, `rm`, `touch`.
- **Integration role**: Cross-platform stability test for link-target editing and error reporting when targets/files are absent.
- **Risks**: `sed -i` portability differs between GNU/BSD sed; script comments acknowledge macOS variance, but in-place edit flags remain environment-sensitive.
- **Study notes**: Important for distinguishing “rename symlink itself” vs “rewrite symlink target” semantics and for test portability strategy (error normalization).

