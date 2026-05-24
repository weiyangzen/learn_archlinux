# Research: sources/base-system/shadow/tests/chage/12_chsh_usage-l_invalid_user2/chage.test

Source group: `group-004581-b5b34f4109bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/12_chsh_usage-l_invalid_user2/chage.test`

**Purpose**
- Regression/behavior test for `chage -l` with an invalid username (`foo`).
- Verifies `chage` fails cleanly, returns exit code `1`, emits expected usage/error output, and does not mutate account databases.

**Important symbols / configuration**
- `set -e`: fail fast on unexpected command errors.
- `log_start`, `log_status`: test lifecycle logging (from `../../common/log.sh`).
- `save_config`, `change_config`, `restore_config`: test fixture isolation/setup/teardown (from `../../common/config.sh`).
- `trap '...restore_config' 0`: ensures cleanup on exit, marking failure unless success path resets trap.
- Output golden check: `diff -au data/usage.out tmp/usage.out`.
- Integrity checks: `../../common/compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- Shell environment with `sh`, `diff`, `cat`, `test`, `rm`.
- Test harness scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Expected output fixture: `data/usage.out`.
- Writable `tmp/` directory.
- Functional `chage` binary in PATH.

**Integration role**
- Part of Shadow’s `chage` CLI test suite validating negative-path UX and safety.
- Confirms both interface contract (exit code/output) and side-effect contract (no account file changes).

**Risks / fragility**
- Output diff is strict; small wording/localization/version changes in `chage` messages can cause false failures.
- Relies on exact exit code `1`; implementation changes in error mapping could break test.
- Uses real `/etc/*` paths (likely sandboxed by harness); misconfigured harness could risk host-state coupling.
- `set -e` plus compound command logic is deliberate but brittle if command structure is edited.

**Study notes**
- The `chage -l foo && exit 1 || { status=$?; }` idiom captures expected failure while preserving status.
- Success condition requires both semantic failure and unchanged system account files.
- The test name mentions `chsh`, but content targets `chage`; likely naming legacy/typo worth noting during suite curation.

---

### FILE: `sources/base-system/shadow/tests/chage/12_chsh_usage-l_invalid_user2/config.txt`

**Purpose**
- No explicit per-test config overrides provided.

**Important symbols / configuration**
- Empty file.

**Dependencies**
- None directly; implicitly part of harness directory structure.

**Integration role**
- Placeholder indicating this case relies on default/shared configuration from common harness logic.

**Risks / fragility**
- Empty config can be confusing if readers expect custom setup; intent is implicit rather than documented.

**Study notes**
- Verify in surrounding suite whether empty `config.txt` is conventional for default-fixture tests.

