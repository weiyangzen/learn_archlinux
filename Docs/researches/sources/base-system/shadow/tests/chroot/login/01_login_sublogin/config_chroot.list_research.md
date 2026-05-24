# Research: sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config_chroot.list

Source group: `group-004724-46e11ba966d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config.txt`
- **Purpose**: Documents credential assumptions for this test scenario.
- **Important symbols/configuration**:
  - Indicates **no testsuite password**.
  - Declares expected test credentials:
    - `root` / `rootF00barbaz`
    - `myuser` / `myuserF00barbaz`
- **Dependencies**: Indirectly depends on the test harness creating users/passwords matching these comments.
- **Integration role**: Human-readable config reference used alongside scripted test flow; likely consumed by shared setup logic (`save_config/change_config`) rather than parsed here directly.
- **Risks**:
  - Drift between comments and actual provisioned credentials can cause misleading failures.
  - Plaintext test passwords are acceptable for fixture scope, but easy to misuse if copied outside isolated tests.
- **Study notes**: Treat this as test-fixture metadata, not authoritative runtime state unless verified in shared config scripts.

### `sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config_chroot.list`
- **Purpose**: Minimal binary allowlist for chroot environment used by this login test.
- **Important symbols/configuration**:
  - `/bin/dash`
  - `/bin/sh`
  - `/usr/bin/id`
- **Dependencies**:
  - `prepare_chroot`/related harness logic must read this list and stage binaries (plus required shared libs).
  - `login.exp` calls `id`, so `/usr/bin/id` is required for assertion.
- **Integration role**: Defines runtime surface inside chroot to keep test deterministic and minimal.
- **Risks**:
  - Missing transitive runtime deps (shared libraries, NSS files, PAM bits) may fail login despite listed binaries.
  - `/bin/sh` target differences (symlink to dash/bash) can alter behavior across systems.
- **Study notes**: If failures occur before `id` check, inspect chroot population and dynamic linker/library copying first.

### `sources/base-system/shadow/tests/chroot/login/01_login_sublogin/login.exp`
- **Purpose**: Expect script that performs interactive `login` and validates resulting identity.
- **Important symbols/configuration**:
  - `set timeout 10`: short interaction timeout.
  - `expect_after default { ... FAIL ... }`: global failure handler.
  - `spawn /bin/bash`: launches shell for interaction.
  - Runs `strace -s 1000 -o /tmp/login.strace login` for syscall tracing during login.
  - Auth flow:
    - username: `myuser`
    - password entered twice (`Password:` prompt appears twice).
  - Post-login assertion:
    - executes `id`
    - expects exact output: `uid=424242(myuser) gid=424242(myuser) groups=424242(myuser)`
- **Dependencies**:
  - `expect` runtime.
  - `bash`, `strace`, `login`, and working PAM/auth stack in test environment.
  - Pre-created `myuser` with UID/GID `424242` and known password.
- **Integration role**: Core behavioral validator for the test case; confirms successful prompt-driven login and identity mapping.
- **Risks**:
  - Highly brittle string matching (`expect` exact prompt/text, fixed UID/GID).
  - Locale/prompt variation (`login:`, `Password:`) can break test.
  - Timeout 10s may be flaky under load/slow CI.
- **Study notes**: `/tmp/login.strace` is key artifact for diagnosing auth/chroot failures; second password prompt suggests sublogin/re-auth behavior under test.

### `sources/base-system/shadow/tests/chroot/login/01_login_sublogin/login.test`
- **Purpose**: Shell harness orchestrating setup, chroot prep, expect execution, and cleanup.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - Sources shared helpers:
    - `../../../common/config.sh`
    - `../../../common/log.sh`
  - Lifecycle:
    1. `log_start`
    2. `save_config`
    3. trap on exit to log failure + `restore_config`
    4. `change_config`
    5. `usermod -d $PWD/tmp/root myuser`
    6. `prepare_chroot`
    7. run `./login.exp`
    8. `clean_chroot`
    9. log success, restore config, clear trap
- **Dependencies**:
  - Shared test framework functions from `common/*.sh`.
  - `usermod` availability and privileges.
  - Existence of user `myuser`.
- **Integration role**: Entry-point executable for this specific test case within the broader shadow chroot login test suite.
- **Risks**:
  - Global user modification (`usermod`) can leak if cleanup/restore fails.
  - Relies on trap correctness; abrupt termination outside shell trap handling may leave altered config/state.
  - Assumes current working directory semantics (`cd $(dirname $0)` and `$PWD/tmp/root`).
- **Study notes**: The explicit home change to chroot path is central; this test is validating login behavior when user home is inside prepared chroot.

