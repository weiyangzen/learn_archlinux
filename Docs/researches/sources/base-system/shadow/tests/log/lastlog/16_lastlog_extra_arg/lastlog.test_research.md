# Research: sources/base-system/shadow/tests/log/lastlog/16_lastlog_extra_arg/lastlog.test

Source group: `group-006565-54bde1506323`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/16_lastlog_extra_arg/config.txt`

**Purpose**
Defines account/group fixture context for the `lastlog` extra-argument test case.

**Important symbols / configuration**
- Commented credentials indicate known test passwords:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- User/group fixture statements for `foo` capture edge placement across files:
  - Membership in `users` only via `/etc/group`
  - Membership in `tty` only via `/etc/gshadow`
  - Membership in `floppy`
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only via `/etc/gshadow`

**Dependencies**
- Consumed indirectly by common test harness helpers (via `change_config` / config restore flow in test script).
- Assumes shadow test environment can materialize `/etc/group` and `/etc/gshadow` variants.

**Integration role**
- Provides deterministic identity/group topology so `lastlog` invocation behavior is tested in a controlled account database state.
- Belongs to `shadow` logging test tree under `tests/log/lastlog`.

**Risks**
- If fixture application logic diverges between `/etc/group` and `/etc/gshadow`, test outcomes may vary unexpectedly.
- Password comments can mislead if reused outside isolated test environment.

**Study notes**
- This case appears focused on CLI argument validation, so rich group fixture data may be shared template context rather than directly asserted here.
- The “only in …” markers are useful clues for other tests that exercise parser/lookup precedence.

---

### FILE: `sources/base-system/shadow/tests/log/lastlog/16_lastlog_extra_arg/lastlog.test`

**Purpose**
Verifies `lastlog` rejects extra positional arguments (`lastlog foo`) and returns expected error status and usage text.

**Important symbols / configuration**
- `set -e`: aborts on unhandled failures.
- `cd $(dirname $0)`: anchors relative paths to test directory.
- Sources harness scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Harness calls:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Trap on exit:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core assertion flow:
  - Run `lastlog foo 2>tmp/usage.out` expecting failure.
  - Capture `$status` and assert `test "$status" = "1"`.
  - Compare stderr with golden file: `diff -au data/usage.out tmp/usage.out`.
  - Cleanup `tmp/usage.out`.
  - Mark success and disable trap (`trap '' 0`).

**Dependencies**
- External binary: `lastlog`.
- POSIX shell utilities: `test`, `cat`, `diff`, `rm`.
- Test harness library functions in `common/*.sh`.
- Golden output file: `data/usage.out` (not shown in provided chunk).

**Integration role**
- Negative-argument contract test within the `lastlog` suite.
- Protects CLI UX and exit-code behavior against regressions in option/argument parsing.

**Risks**
- Strict text diff on usage output is brittle across localization, formatting changes, or version-specific wording.
- Hardcoded expected exit code `1` may fail if upstream normalizes argument errors differently.
- Uses `trap ... 0` pattern; relies on explicit trap clearing at end to avoid false failure logging on success.

**Study notes**
- Test is intentionally narrow: it checks both machine-consumable signal (exit status) and human-facing diagnostic (usage text).
- Good candidate to pair with tests for other invalid invocation shapes (multiple extras, invalid flags, mixed valid+extra).

