# Research: sources/base-system/shadow/tests/cktools/pwck/12_pwck_unknown_user_group_ID/config.txt

Source group: `group-004970-66bac0dc04f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config.txt` — test fixture descriptor
- **Purpose:** Declares the synthetic account/group setup for this test case: a user `foo` exists, and the corresponding group entry is intentionally invalid/missing (`group foo with typo in group`) to trigger `pwck` diagnostics for unknown primary GID.
- **Important symbols/configuration:**
  - `user foo`: requests creation of test user fixture.
  - `group foo with typo in group`: signals malformed/incorrect group fixture so user’s GID resolves to no valid group (expected downstream as GID `1001`).
- **Dependencies:** Consumed by the shared test harness (`common/config.sh` + `change_config`) that materializes `config/etc/*` and replaces system account files during test execution.
- **Integration role:** Input fixture driving the negative-path behavior checked by `pwck.exp` and validated by `pwck.test`.
- **Risks:** Wording like “with typo in group” relies on parser conventions in harness scripts; if fixture grammar changes, test intent could silently break.
- **Study notes:** Trace how `config.txt` is parsed in common scripts to confirm exactly how GID `1001` is assigned and why group lookup fails.

---

### `pwck.exp` — interactive assertion of `pwck` behavior
- **Purpose:** Runs `pwck` in an interactive shell and asserts exact output/exit status for unknown user group ID.
- **Important symbols/configuration:**
  - `set timeout 2`: short timeout; keeps failures fast.
  - `expect_after default { ... FAIL ... }`: global fail-fast handler.
  - Prompt setup via `id -u` and `PS1='# '` to stabilize matching as root.
  - Expected diagnostics:
    - `user 'foo': no group 1001`
    - `pwck: no changes`
  - Exit code check: expects `2` from `pwck`.
- **Dependencies:** `/usr/bin/expect`, `/bin/sh`, `pwck` binary in PATH, root execution context (script expects `# ` prompt).
- **Integration role:** Core behavioral oracle for this test case; validates message text and return code, not file mutation.
- **Risks:** Brittle against localization or message-text changes in `pwck`; prompt expectation hardcodes root prompt and may fail in unusual shells/environments.
- **Study notes:** Exit code `2` is semantically important (issues found, no modification). Compare with other `pwck` tests to map full exit-code contract.

---

### `pwck.test` — harness wrapper and post-condition checks
- **Purpose:** End-to-end test driver that sets up temporary passwd/group/shadow state, runs `pwck.exp`, and verifies no file changes occurred.
- **Important symbols/configuration:**
  - `set -e`: abort on command failure.
  - Sources shared libs:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle:
    - `save_config`
    - `trap ... restore_config`
    - `change_config`
    - run `./pwck.exp`
  - Post-checks with `compare_file.pl` for:
    - `/etc/passwd`
    - `/etc/group`
    - `/etc/shadow`
    - `/etc/gshadow`
- **Dependencies:** Shared common scripts/perl comparator, writable test environment capable of swapping system account files, expect script in same directory.
- **Integration role:** Connects fixture (`config.txt`) and behavioral assertions (`pwck.exp`) into the repository’s cktools regression framework with logging and cleanup guarantees.
- **Risks:** High sensitivity to cleanup correctness; interruption before restore could leave host files altered (mitigated by trap). Requires privileged context and controlled environment.
- **Study notes:** Log string says `grpck` while test runs `pwck` (likely copy-paste artifact); harmless for function but can confuse triage/search.

