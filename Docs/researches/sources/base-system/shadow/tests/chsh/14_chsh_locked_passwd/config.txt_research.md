# Research: sources/base-system/shadow/tests/chsh/14_chsh_locked_passwd/config.txt

Source group: `group-004821-db9664f016a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chsh/14_chsh_locked_passwd/chsh.test`

**Purpose**
- Regression test for `chsh` behavior when `/etc/passwd` is already locked.
- Verifies `chsh -s /bin/bash bin` fails safely, returns expected exit status, emits expected error text, and leaves account databases unchanged.

**Important symbols / configuration**
- `set -e`: fail fast on unexpected command failures.
- `save_config` / `change_config` / `restore_config`: test harness state management from `../../common/config.sh`.
- `log_start` / `log_status`: structured test logging from `../../common/log.sh`.
- `trap '... restore_config; rm -f /etc/passwd.lock' 0`: cleanup and failure logging on script exit.
- Lock simulation: `touch /etc/passwd.lock`.
- Expected failure capture:
  - `chsh ... 2>tmp/chsh.err && exit 1 || { status=$?; }`
  - Asserts `status == 1`.
- Output validation: `diff -au data/chsh.err tmp/chsh.err`.
- File integrity checks:
  - `compare_file.pl config/etc/{passwd,group,shadow,gshadow}` against live `/etc/*`.

**Dependencies**
- Shell environment with permissions to touch/remove `/etc/passwd.lock` and run `chsh`.
- Common test libs: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
- Fixture files: `data/chsh.err`, `config/etc/passwd`, `config/etc/group`, `config/etc/shadow`, `config/etc/gshadow`.
- Writable `tmp/` directory for `tmp/chsh.err`.

**Integration role**
- Part of shadow `chsh` test suite, specifically lock-contention handling for passwd updates.
- Confirms failure path does not mutate passwd/group/shadow/gshadow state.

**Risks / caveats**
- Operates on `/etc/passwd.lock`; if run outside isolated test env, may interfere with system account operations.
- `set -e` plus compound `&& ... || ...` flow is intentional but brittle if command semantics change.
- Error-message diff is exact-match sensitive (locale/text changes can fail test without behavioral regression).

**Study notes**
- Good example of negative-path testing with explicit lockfile precondition.
- Cleanup robustness is central: trap ensures lockfile and config restoration even on failure.
- Test asserts both user-visible contract (stderr + exit code) and backend invariants (no file changes).

---

### `sources/base-system/shadow/tests/chsh/14_chsh_locked_passwd/config.txt`

**Purpose**
- Present but empty in provided content.

**Important symbols / configuration**
- No entries; no explicit per-test configuration defined here.

**Dependencies**
- None observable from file contents.

**Integration role**
- Likely placeholder for test-specific configuration in this harness layout, but currently unused based on available text.

**Risks / caveats**
- Empty config can be misleading if maintainers expect overrides here.

**Study notes**
- For this work item, behavioral setup is fully in `chsh.test` plus shared `common/` scripts and fixture files.

