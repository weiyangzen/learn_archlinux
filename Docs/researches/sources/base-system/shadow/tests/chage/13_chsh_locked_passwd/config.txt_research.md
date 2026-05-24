# Research: sources/base-system/shadow/tests/chage/13_chsh_locked_passwd/config.txt

Source group: `group-004584-0ac29d58aa9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/13_chsh_locked_passwd/chage.test`

**Purpose**
- Regression/behavior test for `chage` when `/etc/passwd` is already lock-file protected.
- Verifies `chage` fails safely and emits the expected usage/error output without mutating account databases.

**Important symbols / configuration**
- `set -e`: aborts on unhandled command failure.
- Shared test harness imports:
  - `../../common/config.sh` (environment/config save/restore helpers).
  - `../../common/log.sh` (logging helpers).
- Key harness calls:
  - `log_start`, `log_status`
  - `save_config`, `change_config`, `restore_config`
- Failure trap:
  - `trap '... restore_config; rm -f /etc/passwd.lock' 0`
  - Ensures cleanup/logging on any early exit.
- Test action:
  - `touch /etc/passwd.lock`
  - `chage -I 12 bin 2>tmp/usage.out`
- Assertions:
  - Exit status must be `1`.
  - `tmp/usage.out` must match golden file `data/usage.out` via `diff -au`.
  - `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` must match baseline `config/etc/*` using `../../common/compare_file.pl`.

**Dependencies**
- Runtime tools: `sh`, `touch`, `diff`, `cat`, `rm`, `test`, `chage`.
- Local test infra: `config.sh`, `log.sh`, `compare_file.pl`, baseline files under `config/etc`, expected output under `data/usage.out`.
- Requires privileges/environment where `/etc/passwd.lock` can be created and system account files are controlled by the test harness.

**Integration role**
- Part of `shadow` test suite for `chage`; specifically validates lock-handling/error-path behavior and filesystem integrity guarantees.
- Guards against regressions where lock contention might corrupt account DB files or produce incorrect diagnostics/status.

**Risks / fragility**
- Writes under `/etc`; unsafe outside isolated test environments.
- Hard-coded expected status (`1`) and full stderr match can break with benign message wording/format changes.
- Trap logs `FAILURE` by default unless explicitly cleared at end; depends on final `trap '' 0` path being reached.

**Study notes**
- This test checks two dimensions simultaneously: user-facing contract (status + stderr) and side-effect contract (no DB modifications).
- Despite description text mentioning “invalid user,” target `bin` may exist; failure here is driven by lock-file condition, not user validity.

---

### FILE: `sources/base-system/shadow/tests/chage/13_chsh_locked_passwd/config.txt`

**Purpose**
- Present but empty in this work item.

**Important symbols / configuration**
- No content; no declared parameters or directives.

**Dependencies**
- None visible from file contents.

**Integration role**
- Likely placeholder/optional metadata file for test directory conventions, but no active behavior can be inferred from this file alone.

**Risks / fragility**
- Empty file can be misleading if readers expect scenario metadata here.

**Study notes**
- Treat as non-functional artifact unless referenced elsewhere in the suite.

