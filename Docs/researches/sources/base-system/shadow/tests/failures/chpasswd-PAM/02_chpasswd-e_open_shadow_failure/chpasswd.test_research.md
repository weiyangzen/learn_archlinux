# Research: sources/base-system/shadow/tests/failures/chpasswd-PAM/02_chpasswd-e_open_shadow_failure/chpasswd.test

Source group: `group-005205-edaf6ba07889`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/02_chpasswd-e_open_shadow_failure/chpasswd.test`

**Purpose**
- Negative test for `chpasswd -e` under PAM path: verifies behavior when `/etc/shadow` cannot be opened for read/write.
- Confirms both failure signaling (exit code + stderr) and no unintended account DB mutations.

**Important symbols / configuration**
- `set -e`: fail-fast shell behavior (with explicit `&& ... || { status=$?; }` handling around `chpasswd` call).
- Shared test harness includes:
  - `../../../common/config.sh` (`save_config`, `change_config`, `restore_config`)
  - `../../../common/log.sh` (`log_start`, `log_status`)
- Fault injection:
  - `LD_PRELOAD=../../../common/open_RDWR_failure.so`
  - `FAILURE_PATH=/etc/shadow`
- Expected exit status: `1`.
- Expected stderr fixture: `data/chpasswd.err` compared to `tmp/chpasswd.err` via `diff -au`.

**Dependencies**
- Runtime tools: `chpasswd`, `diff`, `cat`, shell.
- Project helpers: `open_RDWR_failure.so`, `compare_file.pl`, config/log scripts.
- Test data layout: `config/etc/{passwd,group,shadow,gshadow}` and `data/chpasswd.err`.

**Integration role**
- Part of failure-regression suite for shadow utilities (`chpasswd` with PAM).
- Protects error-path contract: user-facing diagnostic must match fixture and core auth files must remain unchanged.

**Risks / fragility**
- Stderr comparison is exact-text sensitive; small upstream message changes can fail test.
- Relies on preload-based syscall fault simulation; environment/runtime loader differences may affect reliability.
- Assumes exit code `1` specifically (tight coupling to current implementation).

**Study notes**
- The `trap` defaults to logging `FAILURE` + restore; success path explicitly logs `SUCCESS`, restores, and clears trap.
- The `&& exit 1 || { status=$?; }` construct enforces that a successful `chpasswd` run is treated as test failure.
- Post-checks validate **all** four account files, not just `/etc/shadow`, guarding against partial side effects.

---

### FILE: `sources/base-system/shadow/tests/failures/chpasswd-PAM/02_chpasswd-e_open_shadow_failure/config.txt`

**Purpose**
- Declares minimal fixture input for this test scenario.

**Important symbols / configuration**
- `group foo, GID 1000`: defines a group entry expected by the test environment setup.

**Dependencies**
- Consumed by shared config/setup logic from `config.sh`/test harness (indirect in this snippet).

**Integration role**
- Seeds deterministic account/group state before executing failure-path validation in `chpasswd.test`.

**Risks / fragility**
- Minimal fixture: if harness expectations expand (extra users/groups), this file may become insufficient.

**Study notes**
- Only a group declaration is present, suggesting the test’s primary focus is shadow-file access failure rather than rich identity topology.

