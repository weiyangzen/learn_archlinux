# Research: sources/base-system/shadow/tests/su/01/su_root.test

Source group: `group-006940-1b919b5898ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/su/01/config.txt`
- **Purpose**: Documents credential assumptions for this `su` test scenario.
- **Important symbols/config**:
  - No password for `testsuite` user (used as initial identity).
  - Fixed test passwords:
    - `root`: `rootF00barbaz`
    - `myuser`: `myuserF00barbaz`
- **Dependencies**: Relies on test environment provisioning those exact users/password states.
- **Integration role**: Serves as human-readable fixture metadata; scripts hardcode the same values rather than reading this file.
- **Risks**:
  - Drift risk if environment passwords change but comments/scripts are not updated together.
  - Plaintext password disclosure (acceptable for isolated test fixtures, risky outside test infra).
- **Study notes**: Treat as authoritative scenario description, not executable config input.

### `sources/base-system/shadow/tests/su/01/run_su.exp`
- **Purpose**: Expect-driven end-to-end interaction test for `/bin/su` from a passwordless `testsuite` account to a target user.
- **Important symbols/config**:
  - `set timeout 2` and `expect_after default ... FAIL (timeout)` enforce fast failure.
  - CLI args: `<user> <password> <prompt>`.
  - Hard assertion that `testsuite` has `uid=424243 gid=424243 groups=424243`.
  - Prompt expectations:
    - intermediate shell: `"$ "`
    - target shell prompt passed by caller (`'# '` for root, `'$ '` for regular user).
- **Dependencies**:
  - `expect` interpreter.
  - `/bin/su`, `id`, shell prompt behavior.
  - Existing `testsuite`, `root`, and `myuser` accounts with expected credentials.
- **Integration role**: Core reusable executor called by both shell test wrappers (`su_root.test`, `su_user.test`).
- **Risks**:
  - Brittle prompt matching (`"$ "` literal) can fail under differing shell configs/locales.
  - Hardcoded UID/GID makes test non-portable to environments with different account provisioning.
  - Timing sensitivity (`sleep 0.1`) may still race on slow/busy systems.
  - Minimal error branching; non-timeout auth failures can surface as generic timeout.
- **Study notes**: Key behavior under test is password prompt + successful identity change validated via `id` regex checks.

### `sources/base-system/shadow/tests/su/01/su_root.test`
- **Purpose**: Shell test wrapper validating `su` to `root`.
- **Important symbols/config**:
  - `set -e` for fail-fast shell behavior.
  - Sources shared helpers: `../../common/config.sh`, `../../common/log.sh`.
  - Lifecycle calls: `save_config`, `change_config`, `restore_config`.
  - Trap on exit logs failure and restores config unless cleared.
  - Invokes `./run_su.exp root rootF00barbaz '# '`.
- **Dependencies**:
  - Common helper scripts and their exported functions.
  - `run_su.exp` and expect runtime.
- **Integration role**: Scenario-specific entrypoint for the test harness/logging system.
- **Risks**:
  - Depends on side-effecting config mutation; restore correctness is critical.
  - Hardcoded password/prompt assumptions may break with policy or shell changes.
- **Study notes**: Mostly orchestration; substantive interaction logic lives in `run_su.exp`.

### `sources/base-system/shadow/tests/su/01/su_user.test`
- **Purpose**: Shell test wrapper validating `su` to a non-root account (`myuser`).
- **Important symbols/config**:
  - Same harness pattern as `su_root.test` (`set -e`, shared config/log helpers, trap/restore flow).
  - Invokes `./run_su.exp myuser myuserF00barbaz '$ '`.
- **Dependencies**:
  - Same common helpers and expect script.
  - `myuser` account and expected password.
- **Integration role**: Complements root-case coverage by checking standard user target behavior.
- **Risks**:
  - Same configuration and prompt brittleness as root wrapper.
  - Test validity tied to deterministic account provisioning.
- **Study notes**: Useful paired comparison with `su_root.test`; only target user/password/prompt differ, enabling focused scenario split.

