# Research: sources/base-system/shadow/tests/grouptools/groupmod/15_groupmod_change_group_name_error_invalid_name/groupmod.test

Source group: `group-006217-bf61b1e69779`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt`
**Purpose**
- Defines initial group database fixture for this test case.

**Important symbols / configuration**
- `group foo, GID 1000`
- `group bar, GID 1001`
- Minimal setup indicates target group (`foo`) exists and another valid group (`bar`) is present for baseline stability.

**Dependencies**
- Consumed by the shadow test harness (via `change_config` and generated `config/etc/*` files).
- Relies on harness conventions for translating this declarative format into `/etc/group` test state.

**Integration role**
- Provides deterministic pre-state for `groupmod.test`, specifically enabling rename attempt `foo -> to:to`.

**Risks**
- If fixture parsing rules differ from expectation, test intent (invalid new name rejection) could be obscured.
- Sparse fixture may miss edge interactions with larger group datasets.

**Study notes**
- Keep in mind this file is not executable logic; it is test input driving expected unchanged system files after failure.

---

### `groupmod.test`
**Purpose**
- Verifies `groupmod --new-name` rejects an invalid group name (`to:to`) and leaves account files unchanged.

**Important symbols / configuration**
- `set -e`: fail-fast, except for the explicitly handled failing `groupmod` call.
- Sources:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... "FAILURE"; restore_config' 0`
- Core assertion flow:
  - Run: `groupmod --new-name to:to foo 2>tmp/groupmod.err`
  - Expect non-zero exit; capture `status`.
  - Assert `status == 3` (invalid argument/name class in this suite).
  - Diff stderr against golden file: `data/groupmod.err`.
  - Verify no file changes using `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Dependencies**
- External command: `groupmod`.
- Harness scripts and Perl comparator.
- Golden error output file at `data/groupmod.err`.
- Writable `tmp/` directory.

**Integration role**
- Negative-path regression test in shadow’s grouptools suite.
- Confirms both API behavior (exit code + message) and transactional safety (no side effects on auth/group databases).

**Risks**
- Exit-code expectation (`3`) is implementation-specific; may fail across versions/platform patches.
- Error-message diff is brittle to wording/localization changes.
- Uses host-like paths (`/etc/*`) under harness redirection; harness misconfiguration could make this dangerous or flaky.

**Study notes**
- The script intentionally inverts failure logic (`&& exit 1 || { status=$?; }`) to assert rejection.
- Strong invariant here is “failed rename must be non-mutating” across all four account-related files.

