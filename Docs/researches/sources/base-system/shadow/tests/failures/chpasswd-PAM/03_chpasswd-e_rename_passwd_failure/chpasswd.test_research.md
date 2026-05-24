# Research: sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/chpasswd.test

Source group: `group-005208-fc4d2dc2611b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/chpasswd.test`

**Purpose**
- Negative test for `chpasswd -e` under PAM path: verifies behavior when writing `/etc/passwd` fails during rename.
- Confirms command exit status, emitted error text, and resulting account database consistency.

**Important symbols / configuration**
- `set -e`: aborts on unexpected command failures.
- Shared test harness imports: `../../../common/config.sh`, `../../../common/log.sh`.
- `LD_PRELOAD=../../../common/rename_failure.so` with `FAILURE_PATH=/etc/passwd`: injects deterministic rename failure for `/etc/passwd`.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup on early exit.
- Golden files:
  - Expected stderr: `data/chpasswd.err`
  - Expected final `/etc/shadow`: `data/shadow`
  - Baseline `/etc/{passwd,group,gshadow}` from `config/etc/*`

**Dependencies**
- Runtime tools: `chpasswd`, `diff`, shell utilities.
- Project helpers: `save_config`, `change_config`, `restore_config`, `compare_file.pl`, logging helpers.
- Test fixture dirs: `config/`, `data/`, `tmp/`.

**Integration role**
- Part of `shadow` failure-path coverage for `chpasswd` + PAM.
- Specifically validates transactional/rollback expectations when passwd file update fails, preventing silent partial corruption.

**Risks / fragile points**
- Hard-coded target `/etc/passwd`: environment-sensitive and requires test sandboxing/root-like privileges.
- Expected stderr diff can be brittle across localization or upstream wording changes.
- Relies on preload-based fault injection; loader/security settings may block `LD_PRELOAD` in some environments.

**Study notes**
- Exit-code check is explicit: expected status `1`.
- Test asserts no unintended changes to `/etc/passwd`, `/etc/group`, `/etc/gshadow`, while `/etc/shadow` is compared against a fixture (`data/shadow`) to confirm precise final state.
- Cleanup discipline is strong: restore on failure and success, then disable trap.

---

### `sources/base-system/shadow/tests/failures/chpasswd-PAM/03_chpasswd-e_rename_passwd_failure/config.txt`

**Purpose**
- Minimal fixture metadata defining a group entry needed by this scenario.

**Important symbols / configuration**
- `group foo, GID 1000`: declares group `foo` with fixed GID for environment setup.

**Dependencies**
- Consumed by surrounding test configuration tooling (from shared harness), not directly executed.

**Integration role**
- Supports deterministic account/group database state before `chpasswd.test` runs.

**Risks / fragile points**
- Sparse content implies hidden coupling to common defaults in shared config scripts; changes there may affect test meaning.

**Study notes**
- Keep in sync with any fixture expectations in `config/etc/group` and related generated state to avoid mismatched assumptions.

