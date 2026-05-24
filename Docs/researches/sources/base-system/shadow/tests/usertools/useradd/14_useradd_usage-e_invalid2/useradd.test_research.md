# Research: sources/base-system/shadow/tests/usertools/useradd/14_useradd_usage-e_invalid2/useradd.test

Source group: `group-007749-a499f651ef79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/14_useradd_usage-e_invalid2/config.txt`

**Purpose**
- Documents the synthetic account/group state used by this test case before `useradd` invocation.
- Captures edge-case group membership/admin inconsistencies across `/etc/group` vs `/etc/gshadow` to ensure the test runs in a non-trivial but controlled fixture.

**Important symbols/configuration**
- Commented credentials indicate known test passwords for `root` and `myuser`.
- User fixture focus: `foo` with mixed memberships:
  - In `users` only via `/etc/group`
  - In `tty` only via `/etc/gshadow`
  - Member of `floppy`
  - Admin of `disk`
  - Admin+member of `fax`
  - Admin+member of `cdrom` only via `/etc/gshadow`

**Dependencies**
- Consumed indirectly by test harness setup (`save_config` / `change_config` / `restore_config`) from common scripts.
- Must align with `config/etc/{passwd,group,shadow,gshadow}` baseline files used in post-checks.

**Integration role**
- Defines expected pre-test identity database topology so the test can verify `useradd` failure does not mutate any account DB file.

**Risks**
- If fixture files drift from these notes, false failures/pass conditions may occur.
- Asymmetric `/etc/group` vs `/etc/gshadow` entries can mask unrelated parser/consistency issues if reused broadly.

**Study notes**
- This fixture is intentionally “messy”; useful for validating non-modification guarantees under error paths, not for validating group consistency behavior itself.

---

### `sources/base-system/shadow/tests/usertools/useradd/14_useradd_usage-e_invalid2/useradd.test`

**Purpose**
- Verifies `useradd` error handling for invalid expiration date input: `useradd -e '1900-09-11' nobody`.
- Confirms three outcomes: non-zero failure, exact exit code `3`, and unchanged account database files.

**Important symbols/configuration**
- `set -e`: aborts on unexpected command failures.
- Common harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status ... FAILURE; restore_config' 0` for cleanup-on-exit
- Core assertions:
  - Capture stderr to `tmp/usage.out`
  - Expect `status == 3`
  - `diff -au data/usage.out tmp/usage.out` for exact usage/error text
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` unchanged from fixture baselines

**Dependencies**
- Shell test harness utilities (`config.sh`, `log.sh`, `compare_file.pl`).
- Fixture and oracle files: `config/etc/*`, `data/usage.out`, writable `tmp/`.
- Requires test environment permissions to run `useradd` and read system account files (typically sandboxed test root/chroot).

**Integration role**
- Part of shadow `usertools/useradd` negative-path coverage; specifically validates invalid `-e` argument behavior and transactional safety (no partial writes).

**Risks**
- Exact `diff` against `data/usage.out` is brittle across localization, wording changes, or distro patches.
- Exit code contract (`3`) may vary if upstream semantics change; can cause noisy regressions.
- Test assumes deterministic stderr formatting and no extra diagnostics.

**Study notes**
- Good exemplar of failure-path testing: checks both user-facing error contract and state integrity.
- The `&& exit 1 || { status=$?; }` pattern is deliberate: it forces failure if `useradd` unexpectedly succeeds while still capturing expected non-zero status.

