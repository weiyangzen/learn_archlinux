# Research: sources/base-system/shadow/tests/usertools/useradd/26_useradd_usage-o_without-u/useradd.test

Source group: `group-007797-61f2341fc28b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/26_useradd_usage-o_without-u/config.txt`

**Purpose**
- Defines the fixture state for this test case: baseline account/group metadata used to validate that a failed `useradd` invocation does not mutate system auth/group files.

**Important symbols / configuration**
- Commented passwords indicate expected known credentials for test environment (`root`, `myuser`), but not directly consumed in this test script.
- Group-membership/admin lines for `foo` describe a deliberately mixed state across `/etc/group` and `/etc/gshadow`:
  - Membership only in one backend file (e.g., `users` only in group, `tty` only in gshadow).
  - Admin/member combinations (`disk`, `fax`, `cdrom`).
- This asymmetry is useful as a high-sensitivity baseline for detecting unintended writes.

**Dependencies**
- Consumed indirectly by shared test harness (`change_config` + expected files under `config/etc/*`).
- Relies on Shadow test framework conventions for generating/restoring `/etc/{passwd,group,shadow,gshadow}` snapshots.

**Integration role**
- Acts as ground-truth fixture data for file-compare checks at end of `useradd.test`.
- Ensures the negative-path command (`useradd -o foo`) is side-effect free across all auth/group databases.

**Risks**
- Fixture comments and semantics may drift from actual generated `config/etc/*` files if test data is edited inconsistently.
- Split membership/admin definitions across `/etc/group` and `/etc/gshadow` can be hard to reason about for new contributors.

**Study notes**
- Treat this file as declarative scenario input, not executable logic.
- When debugging failures, verify `config/etc/*` artifacts correspond to these declarations before blaming `useradd`.

---

### FILE: `sources/base-system/shadow/tests/usertools/useradd/26_useradd_usage-o_without-u/useradd.test`

**Purpose**
- Verifies `useradd` rejects `-o` when `-u` is missing, with correct exit status and usage output, and no changes to account/group files.

**Important symbols / configuration**
- `set -e`: fail fast for unexpected command failures.
- `log_start`, `log_status`: standardized test logging.
- `save_config` / `restore_config` / `change_config`: harness lifecycle for test isolation.
- Trap on exit:
  - Default trap marks `FAILURE` and restores config.
  - Cleared only on success path.
- Core assertion flow:
  1. Run `useradd -o foo` and require failure.
  2. Assert exit code `2` (usage error class).
  3. Diff stderr against golden file `data/usage.out`.
  4. Confirm `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged via `compare_file.pl`.

**Dependencies**
- Shell + Shadow test harness scripts:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- Expected-output artifact: `data/usage.out`.
- Writable temp path: `tmp/usage.out`.

**Integration role**
- Negative CLI-contract test in Shadow’s `useradd` suite.
- Guards argument-validation behavior and transactional safety (no partial writes on invalid invocation).

**Risks**
- Exit-code assumption (`2`) is implementation-specific; could break if CLI error taxonomy changes.
- Usage text diffs are brittle across localization, wording, or formatting changes.
- Uses real `/etc/*` within harness-controlled environment; misconfigured harness could make this unsafe/noisy.

**Study notes**
- This test checks both API behavior (error + status) and persistence invariants (no file mutation), which is stronger than output-only checks.
- If it fails on usage diff but status/file checks pass, likely a message-format change rather than behavioral regression.

