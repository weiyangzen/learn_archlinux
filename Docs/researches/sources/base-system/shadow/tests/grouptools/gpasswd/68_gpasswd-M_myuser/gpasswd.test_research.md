# Research: sources/base-system/shadow/tests/grouptools/gpasswd/68_gpasswd-M_myuser/gpasswd.test

Source group: `group-005998-d2920154ee6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/68_gpasswd-M_myuser/config.txt`

- **Purpose**: Documents the test precondition: `myuser` exists and is an admin of group `users`.
- **Important symbols/config**: Human-readable fixture note only; no parsed keys.
- **Dependencies**: Relies on external fixture setup in test harness (user/group provisioning) to make this statement true before execution.
- **Integration role**: Serves as scenario metadata for this test case directory (`68_gpasswd-M_myuser`), helping explain why `gpasswd -M` is invoked as `myuser`.
- **Risks**: Statement appears inconsistent with expected outcome in `gpasswd.exp` (“Permission denied.” / “Not an admin”). Either the note is wrong, or the scripted expectation is wrong.
- **Study notes**: Verify whether this case is intended to test “non-admin denied” or “admin allowed” behavior; naming and comments suggest mismatch.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/68_gpasswd-M_myuser/gpasswd.exp`

- **Purpose**: Expect script that switches to `run_user`, runs `gpasswd -M root <group>`, and asserts denial (`gpasswd: Permission denied.`), then exits with `PASS`.
- **Important symbols/config**:
  - `set timeout 2`: very short global timeout.
  - `expect_after default { ... FAIL ... }`: default fail-fast handler.
  - Args: `run_user`, `group`, `g_password`, `user_prompt` (but see risk below).
  - Key expectations: prompt match, `whoami` output match, denial message match.
- **Dependencies**:
  - `/usr/bin/expect`, `/bin/su`, `gpasswd`, shell prompt behavior.
  - Deterministic prompt string provided by caller.
  - Account state and permissions from test fixture.
- **Integration role**: Core interactive executor for the test; `gpasswd.test` uses it to validate behavior under a non-root user session.
- **Risks**:
  - **Argument bug**: checks `if {$argc != 3}` but reads `lindex $argv 3`; with 3 args, `user_prompt` becomes empty string.
  - `g_password` is assigned but unused.
  - Prompt matching with hardcoded literal is fragile across shell/custom prompt variations.
  - `timeout 2` can cause flaky failures under load/slow CI.
  - Comment says “Change the password” for `-M` member list operation (misleading).
- **Study notes**: This script likely inherited an older interface; confirm intended argv contract (3 vs 4 args) and whether password entry logic was removed incompletely.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/68_gpasswd-M_myuser/gpasswd.test`

- **Purpose**: Shell test harness that snapshots config files, applies test config, runs `gpasswd.exp`, then verifies `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` are unchanged.
- **Important symbols/config**:
  - `. ../../../common/config.sh` and `. ../../../common/log.sh`: shared test framework.
  - `save_config` / `change_config` / `restore_config`: fixture lifecycle.
  - `trap '... restore_config' 0`: cleanup and failure logging on exit.
  - Invocation: `./gpasswd.exp myuser users '$ '`.
- **Dependencies**:
  - Shared helpers and `compare_file.pl`.
  - Privileged ability to alter/restore system account files in test environment.
  - Expect script correctness and stable prompt.
- **Integration role**: End-to-end regression test ensuring unauthorized `gpasswd -M` attempt does not mutate account databases.
- **Risks**:
  - Test description says “used by root” but actually runs as `myuser`; metadata/comment drift.
  - Passes only 3 args to `gpasswd.exp`, interacting with that script’s argv inconsistency.
  - Assumes prompt literal `'$ '`; environment-dependent.
- **Study notes**: Strong invariant check (all account files unchanged) is good; main reliability issues are interface drift and prompt/timeout fragility in the Expect layer.

