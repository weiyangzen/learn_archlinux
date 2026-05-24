# Research: sources/base-system/coreutils/tests/chmod/ignore-symlink.sh

Source group: `group-001174-4a50a9e7c485`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/tests/chmod/c-option.sh`
- **Purpose:** Verifies `chmod -c/--changes` only reports when a mode actually changes, and regression-checks a historical recursive/stat bug with setgid directories.
- **Important symbols/config:** `umask 0`; `chmod -c g=rwx`; output files `out`, `empty`; `skip_if_setgid_`; recursive case `chmod -c -R g+w a`.
- **Dependencies:** Test harness from `tests/init.sh` (`framework_failure_`, `compare`, `Exit`), local built `chmod`, shell tools (`cat`, `mkdir`).
- **Integration role:** Guards user-visible reporting semantics and ensures no spurious ENOENT warning during recursive traversal with special bits.
- **Risks:** String match on diagnostic text is format-sensitive; setgid behavior differs across FS/platforms (partially handled via comment and loose setup).
- **Study notes:** Good example of mixing behavior checks (mode change report) with targeted historical regression reproduction.

### `sources/base-system/coreutils/tests/chmod/equal-x.sh`
- **Purpose:** Tests symbolic modes like `=x`, `=xX`, `=Xx`, and comma combinations to ensure execute-bit semantics are correct.
- **Important symbols/config:** `umask 005`; loop over mode variants; baseline `chmod a=r,$mode`; validation via `ls -l` pattern `---x--x---*`.
- **Dependencies:** `tests/init.sh` helpers; `chmod`; `ls`.
- **Integration role:** Covers parser/evaluator correctness for symbolic mode grammar involving `x`/`X`.
- **Risks:** Relies on `ls -l` textual format; environment locale/format differences could affect fragility.
- **Study notes:** Demonstrates how umask interacts with `=` operations and uppercase `X` behavior paths.

### `sources/base-system/coreutils/tests/chmod/equals.sh`
- **Purpose:** Ensures `A=B` symbolic copying (e.g., `g=u`) works across all u/g/o combinations; includes regression for `=[ugo]`.
- **Important symbols/config:** `expected_u/g/o` strings; nested loops over `src` and `dest`; command `chmod a=,$src=rwx,$dest=$src,$src=`; umask case `chmod a=,u=rwx,=u`.
- **Dependencies:** Harness helpers; `chmod`; `ls`; `cut`; `eval`.
- **Integration role:** Validates core symbolic mode copy semantics and ordering effects in mode clause lists.
- **Risks:** Uses `eval` for expected var expansion and `ls -l|cut` parsing; both are brittle if format changes.
- **Study notes:** Useful for understanding clause sequencing in symbolic mode expressions.

### `sources/base-system/coreutils/tests/chmod/ignore-symlink.sh`
- **Purpose:** Confirms recursive chmod ignores symlink objects without treating that as failure.
- **Important symbols/config:** Creates `dir/f` and symlink `dir/l -> f`; runs `chmod u+w -R dir`; expects empty stderr.
- **Dependencies:** Harness compare helpers; `chmod`; filesystem symlink support.
- **Integration role:** Ensures traversal policy around symlinks yields success exit code when links are skipped.
- **Risks:** Behavior depends on recursive default symlink policy; test is narrow (single link shape).
- **Study notes:** Minimal regression for exit-code correctness rather than detailed permission outcomes.

### `sources/base-system/coreutils/tests/chmod/inaccessible.sh`
- **Purpose:** Regression test for a 2006 bug: chmod should still succeed when changing permissions on currently inaccessible directories.
- **Important symbols/config:** Builds `d/e`, sets both to mode `0`, then `chmod u+rwx d d/e`.
- **Dependencies:** Harness + `chmod`, `mkdir`.
- **Integration role:** Protects direct-argument handling independent of preexisting traversability.
- **Risks:** Very compact test; does not inspect diagnostics, only command success.
- **Study notes:** Highlights distinction between operating on explicit paths vs traversing through them.

### `sources/base-system/coreutils/tests/chmod/no-x.sh`
- **Purpose:** Validates diagnostics and exit behavior when recursive chmod hits a readable but non-searchable directory (`no execute` bit).
- **Important symbols/config:** `skip_if_root_`; `getlimits_` (for `$EACCES`); canonicalizes variant diagnostics via `sed`; expects exact normalized message; `returns_ 1 chmod a-x . b` regression for abort bug.
- **Dependencies:** Harness helpers, especially `returns_`, `compare`, `skip_if_root_`; `chmod`; `sed`.
- **Integration role:** Covers error-path stability across libc/fts implementations and ensures nonzero status, not abort.
- **Risks:** Strong dependence on diagnostic wording normalization; multiple sed passes assume known message variants.
- **Study notes:** Good template for cross-platform diagnostic normalization in coreutils tests.

### `sources/base-system/coreutils/tests/chmod/octal.sh`
- **Purpose:** Ensures invalid mode strings that look octal-ish are rejected (`0-anything`, `7-anything`, `8`).
- **Important symbols/config:** Loop of invalid modes; `returns_ 1 chmod "$mode" .`.
- **Dependencies:** Harness `returns_`; `chmod`.
- **Integration role:** Protects parser strictness for numeric mode syntax.
- **Risks:** Only checks exit code, not error text category.
- **Study notes:** Targets a historical acceptance bug where invalid strings behaved like `chmod 0`.

### `sources/base-system/coreutils/tests/chmod/only-op.sh`
- **Purpose:** Ensures operator-only modes (`+`, `-`, `=`) still trigger chmod syscall path and return permission error on `/`, rather than being optimized away.
- **Important symbols/config:** `skip_if_root_`; verifies `/` owned by root via `stat --format=%U /`; loops over `op` and checks stderr contains `changing permissions of '/'`.
- **Dependencies:** Harness helpers; `chmod`; `stat`; `grep`.
- **Integration role:** Guards against no-op short-circuiting that would hide expected permission failures.
- **Risks:** Diagnostic substring matching may break if message text changes.
- **Study notes:** Focuses on syscall-side effects, not final mode bits.

### `sources/base-system/coreutils/tests/chmod/partial-fail.sh`
- **Purpose:** Confirms `chmod` exits failure when a multi-file invocation partially succeeds.
- **Important symbols/config:** `returns_ 1 chmod 0 missing_file file`; then makes `unreadable` mode `0` and conditionally asserts `file` readability not unexpectedly changed.
- **Dependencies:** Harness helpers; `chmod`; `test`.
- **Integration role:** Verifies aggregate exit-status semantics for mixed-success argument lists.
- **Risks:** Postcondition is indirect and environment-dependent (`test -r unreadable` branch), so coverage is limited.
- **Study notes:** Captures command-level contract: any operand failure must propagate failure status.

### `sources/base-system/coreutils/tests/chmod/setgid.sh`
- **Purpose:** Checks setgid-directory behavior compatibility (Solaris/HPUX/AIX expectations) and octal notation handling.
- **Important symbols/config:** `umask 0`; setup with fallback `chgrp` loop over `id -g`/`id -G`; mode matrix including symbolic and octal forms (`+2000`, `-5022`, `=7777,-5022`); expected mode switches between `drwxr-sr-x` and `drwxr-xr-x`.
- **Dependencies:** Harness helpers including `skip_`; `chmod`; `chgrp`; `id`; `ls`.
- **Integration role:** Broad compatibility regression suite for sticky/special-bit semantics on directories.
- **Risks:** Sensitive to filesystem/NFS behavior and group ownership constraints; mitigated with fallback logic and skip.
- **Study notes:** One of the richer portability tests; demonstrates defensive setup for platform variance.

### `sources/base-system/coreutils/tests/chmod/silent.sh`
- **Purpose:** Verifies `-f` suppresses diagnostics for missing files in `chmod`, `chgrp`, and `chown` while still returning failure.
- **Important symbols/config:** Runs each command with `-f` on `no-such`, appends stderr to `out`, then compares against empty file `exp`.
- **Dependencies:** Harness compare helpers; `chmod`; `chgrp`; `chown`.
- **Integration role:** Enforces consistency of “silent failure” UX across ownership/permission tools.
- **Risks:** Does not verify exact exit codes beyond nonzero (`&& fail=1` pattern).
- **Study notes:** Cross-command consistency check lives under chmod tests because behavior is shared/related.

### `sources/base-system/coreutils/tests/chmod/symlinks.sh`
- **Purpose:** Comprehensive coverage of symlink traversal/dereference options (`-R`, `-L`, `-P`, `-H` default, `--dereference`, `--no-dereference`) including dangling links.
- **Important symbols/config:** Structured tree with real files, file symlink, dir symlink, and dangling symlink; helper functions `reset_modes` and `count_755`; cases validate whether target files become `755`; dangling-link loops for expected success/failure.
- **Dependencies:** Harness helpers (`returns_`, `framework_failure_`); `chmod`; `ls`; `grep`; `wc`.
- **Integration role:** Central policy test for symlink semantics in recursive and non-recursive chmod paths.
- **Risks:** Counting `rwxr-xr-x` lines in `ls` output is format-sensitive; some stderr checks are implicit (exit status only for dangling cases).
- **Study notes:** High-value behavioral map for option interaction; good starting point for symlink-related regressions.

### `sources/base-system/coreutils/tests/chmod/thru-dangling.sh`
- **Purpose:** Ensures chmod on a dangling symlink fails with the specific diagnostic and nonzero exit.
- **Important symbols/config:** `ln -s non-existent dangle`; `chmod 644 dangle` must fail; exact `exp` message comparison.
- **Dependencies:** Harness `compare`; `chmod`.
- **Integration role:** Locks down user-facing error contract for dangling symlink operands.
- **Risks:** Exact-string assertion may need updates if message wording changes intentionally.
- **Study notes:** Complements broader symlink suite with strict diagnostic check.

### `sources/base-system/coreutils/tests/chmod/umask-x.sh`
- **Purpose:** Tests that `chmod -x file` is rejected when umask-driven interpretation would still leave execute bits (historical corner case).
- **Important symbols/config:** Starts from `chmod 755 file`; subshell `umask 77 && returns_ 1 chmod -x file`.
- **Dependencies:** Harness `returns_`; `chmod`; shell umask behavior.
- **Integration role:** Protects parser/semantics around ambiguous operator-only symbolic modes and umask interaction.
- **Risks:** Narrow assertion (exit status only, stderr discarded).
- **Study notes:** Documents unusual but important rule boundary for symbolic modes lacking `ugoa` classes.

### `sources/base-system/coreutils/tests/chmod/usage.sh`
- **Purpose:** Exercises odd/ambiguous argument combinations (`--`, `-w`, positional ordering, malformed modes) to ensure correct parse, target-file selection, and failure behavior.
- **Important symbols/config:** `cases` table encoding `args : files`; derives `all_files`; for valid cases, reruns after removing each expected file to detect misparse; invalid cases must return status 1.
- **Dependencies:** Harness (`returns_`, `framework_failure_`); `chmod`; `expr`; `sed`; `sort`; shell IFS manipulation.
- **Integration role:** Parser/CLI contract test, especially for GNU-specific option handling edge cases.
- **Risks:** Complex shell parsing/IFS state can be brittle; table maintenance requires care to keep expectations aligned with parser rules.
- **Study notes:** Strong pattern for table-driven CLI tests that validate both syntax and operand resolution.

