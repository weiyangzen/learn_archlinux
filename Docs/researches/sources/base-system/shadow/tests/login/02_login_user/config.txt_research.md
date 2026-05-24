# Research: sources/base-system/shadow/tests/login/02_login_user/config.txt

Source group: `group-006582-16fbf75f4d45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/login/02_login_user/config.txt`

- **Purpose**: Documents credential assumptions for this test case (`02_login_user`) rather than executable config.
- **Important symbols/configuration**:  
  - `root` password: `rootF00barbaz`  
  - `myuser` password: `myuserF00barbaz`  
  - Comment indicates no testsuite-global password is used here.
- **Dependencies**: Indirect dependency on test environment provisioning that must create `myuser` and set matching passwords.
- **Integration role**: Human-readable fixture metadata used by maintainers/operators to align environment with `login.exp`.
- **Risks**: Drift between documented passwords and actual setup will cause false test failures; plaintext test credentials may be copied into real environments if not isolated.
- **Study notes**: Treat as fixture contract documentation; verify where `change_config`/shared setup actually sets these credentials.

## FILE: `sources/base-system/shadow/tests/login/02_login_user/login.exp`

- **Purpose**: Expect script that validates interactive `login myuser` succeeds and lands in correct account context.
- **Important symbols/configuration**:  
  - `set timeout 2`: aggressive timing; brittle on slow CI/VMs.  
  - `expect_after default { ... FAIL ... exit 1 }`: global failure handler.  
  - Spawns `/bin/bash`, runs `login myuser`, sends password `myuserF00barbaz`.  
  - Validates `id` output equals exact string: `uid=424242(myuser) gid=424242(myuser) groups=424242(myuser)`.
- **Dependencies**: `/usr/bin/expect`, `/bin/bash`, `login` binary behavior, PAM/auth stack, pre-created UID/GID 424242 user.
- **Integration role**: Core behavioral assertion layer for this test scenario; invoked by `login.test`.
- **Risks**:  
  - Exact prompt matching (`"# "`, `"$ "`) is shell/environment-dependent.  
  - Exact `id` line and UID/GID hardcoding can fail across distro configs.  
  - Short timeout increases flakiness under load.
- **Study notes**: Good candidate for normalization (regex/flexible matching) if portability is required; currently optimized for tightly controlled harness.

## FILE: `sources/base-system/shadow/tests/login/02_login_user/login.test`

- **Purpose**: Shell harness wrapper for running the expect scenario with setup/teardown and logging.
- **Important symbols/configuration**:  
  - `set -e`: fail fast on command errors.  
  - Sources shared helpers: `../../common/config.sh`, `../../common/log.sh`.  
  - Calls `save_config`, `change_config`, `restore_config`.  
  - Trap: on exit, logs failure and restores config unless cleared on success.
- **Dependencies**: POSIX shell, shared common scripts, executable `login.exp`.
- **Integration role**: Entry point likely discovered by broader shadow test runner; enforces config lifecycle and standardized status logging.
- **Risks**:  
  - Behavior is opaque without `common/*.sh` (side effects of config mutation unknown).  
  - If `change_config` partially applies and fails, recovery depends entirely on `restore_config` robustness.
- **Study notes**: This file is orchestration-only; substantive auth/login assertions live in `login.exp`. For deeper analysis, inspect shared `common/config.sh` and account fixture creation path.

