# Research: sources/base-system/coreutils/tests/ln/slash-decorated-nonexistent-dest.sh

Source group: `group-001198-726c487f52aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/coreutils/tests/ln/backup-1.sh`
- **Purpose:** Regression test for `ln` backup behavior when destination exists and the computed backup name is already a hard link to that destination.
- **Important symbols/config:** `ln -f --b=simple a b`; pre-creates `b~` as hard link to `b` via `ln b b~`.
- **Dependencies:** Coreutils test harness (`tests/init.sh`, `path_prepend_`, `print_ver_`, `framework_failure_`, `Exit`), `ln`, `touch`.
- **Integration role:** Guards overwrite+backup edge case in `ln` implementation and inode/link-count handling.
- **Risks covered:** Potential refusal/crash/corruption when backup target aliases destination inode.
- **Study notes:** Minimal test, no explicit postcondition checks beyond command success; behavior is validated by non-failure.

## `sources/base-system/coreutils/tests/ln/backup-suffix-traversal.sh`
- **Purpose:** Security test ensuring backup suffixes with path separators are rejected/sanitized to prevent path traversal.
- **Important symbols/config:** `-S '_/../c'`, env `SIMPLE_BACKUP_SUFFIX='_/../../malicious'`, checks for absence of `c`/`malicious*`, fallback backup `b~`, valid suffix control case `.backup`.
- **Dependencies:** Same harness + `mkdir`, `rm`, `test`.
- **Integration role:** Verifies CLI and environment-input hardening for backup name construction.
- **Risks covered:** Writing backup files outside working directory; inconsistent suffix handling paths.
- **Study notes:** Includes both negative (blocked traversal) and positive (normal custom suffix works) assertions.

## `sources/base-system/coreutils/tests/ln/hard-backup.sh`
- **Purpose:** Ensures `ln --backup f f` fails with correct “same file” diagnostic.
- **Important symbols/config:** Captures stderr to `out`; expected text in `exp`; `compare exp out`.
- **Dependencies:** Harness + `compare`, redirection semantics.
- **Integration role:** Locks user-facing error semantics for invalid self-link operation under backup mode.
- **Risks covered:** Wrong error path, silent success, or diagnostic regressions.
- **Study notes:** String match is exact, so locale/message changes can break this test.

## `sources/base-system/coreutils/tests/ln/hard-to-sym.sh`
- **Purpose:** Behavioral matrix for `ln -L/-P/-s` precedence and hard-linking symlinks/dangling symlinks/dir symlinks.
- **Important symbols/config:** Option-order precedence checks (`-s` overrides `-L/-P`; last of `-L/-P` wins), `ls -lG` pattern checks, expected diagnostics in `err`.
- **Dependencies:** Harness + `ls`, `case`, symlink creation, directory creation.
- **Integration role:** Protects POSIX-ish link-dereference semantics and platform-sensitive hard-link rules.
- **Risks covered:** Misapplied dereference mode, incorrect hard-link-to-directory handling, wrong failures on dangling links.
- **Study notes:** Uses output pattern matching (not inode comparison), so assumes stable `ls` formatting fragments.

## `sources/base-system/coreutils/tests/ln/misc.sh`
- **Purpose:** Broad regression bucket for many `ln` behaviors: symlink creation modes, trailing slash handling, overwrite semantics, backup behavior, option precedence `-f/-i`, and historical bug guards.
- **Important symbols/config:** Variables `t,d,ld,f`; `returns_ 1` for expected failures; loop over `ln cp mv ginstall` for backup consistency; interactive checks with `echo n|y`.
- **Dependencies:** Harness + multiple coreutils commands (`cp`, `mv`, `ginstall`), shell piping.
- **Integration role:** High-coverage integration test validating common and legacy edge flows.
- **Risks covered:** Silent behavioral drift across many flags; regressions around symlink-to-dir dereference and interactive/force conflict.
- **Study notes:** Contains a known weak assertion (`FIXME` ignores exact error text in one case).

## `sources/base-system/coreutils/tests/ln/non-utf8-src.sh`
- **Purpose:** Verifies `ln` handles non-UTF-8 file names in `--target-dir`/`-t` style operations.
- **Important symbols/config:** `bad_unicode` helper, conditional `skip_` if unsupported environment, tests hard link and symlink in `dst`.
- **Dependencies:** Harness function `bad_unicode`, filesystem/shell byte-handling support.
- **Integration role:** Internationalization/encoding robustness coverage at filename-byte level.
- **Risks covered:** Name mangling, failure to locate non-UTF-8 source, target-dir path handling bugs.
- **Study notes:** Portability-aware; gracefully skips on shells/filesystems that cannot represent test bytes.

## `sources/base-system/coreutils/tests/ln/relative.sh`
- **Purpose:** Tests `ln --relative` path computation, update behavior, symlink resolution strategy, and empty-source robustness.
- **Important symbols/config:** `ln -sr ...`; `readlink` equality checks; regression for updating existing link (`<=8.21`), segfault guard with `ln -sr '' F` (`<=8.23`).
- **Dependencies:** Harness + `mkdir`, `readlink`, symlink setup.
- **Integration role:** Validates relative-target canonicalization logic and safety on malformed input.
- **Risks covered:** Incorrect relative path generation, stale/broken relink updates, crash on empty operand.
- **Study notes:** Accepts platform variance for empty operand exit code (`0` or `1`).

## `sources/base-system/coreutils/tests/ln/sf-1.sh`
- **Purpose:** Regression tests for `ln -sf` replacement behavior and same-file detection through symlinked `.` target path.
- **Important symbols/config:** `ln -s . b; ln -sf a b` must fail with “same file”; path-length boundary via `stat -f -c %l .`; creates problematic symlink targets (`ENOENT`, `ENOTDIR`, `ELOOP`, `ENAMETOOLONG`).
- **Dependencies:** Harness + `stat`, `expr`, `printf`, `tr`.
- **Integration role:** Hardens forced-replacement logic across syscall error classes and platform-specific limits.
- **Risks covered:** Failure to replace invalid symlinks, resource blowups from pathological `NAME_MAX` values.
- **Study notes:** Includes safety cap to avoid huge allocations on platforms reporting extreme limits (e.g., AIX).

## `sources/base-system/coreutils/tests/ln/slash-decorated-nonexistent-dest.sh`
- **Purpose:** Ensures `ln -T f no-such-file/` fails and does not create destination when target has trailing slash but does not exist.
- **Important symbols/config:** `returns_ 1 ln -T f no-such-file/`; `test -e no-such-file && fail=1`.
- **Dependencies:** Harness + `returns_`.
- **Integration role:** Prevents pathname normalization bug (historically Solaris/coreutils interaction).
- **Risks covered:** False success and unintended file creation with slash-decorated nonexistent destination.
- **Study notes:** Very focused historical regression test (`pre-7.6`).

## `sources/base-system/coreutils/tests/ln/target-1.sh`
- **Purpose:** Regression for `--target-dir` with a single source operand.
- **Important symbols/config:** `ln -s --target-dir=d ../f`.
- **Dependencies:** Harness + directory setup.
- **Integration role:** Protects argument-parsing/target-dir logic that once linked correctly but still emitted failure.
- **Risks covered:** Spurious “cannot overwrite directory” diagnostics despite successful operation.
- **Study notes:** Validates success-path cleanliness (no false negative exit/diagnostic).

