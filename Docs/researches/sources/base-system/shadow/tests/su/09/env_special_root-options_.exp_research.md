# Research: sources/base-system/shadow/tests/su/09/env_special_root-options_.exp

Source group: `group-006962-3fcbea0cc783`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/su/09/config.txt`

**Purpose**
- Documents credential assumptions for this `su` test case set (suite without testsuite password, explicit root/myuser passwords).

**Important symbols/configuration**
- Commented values:
  - `root password: rootF00barbaz`
  - `myuser password: myuserF00barbaz`
- Not machine-parsed in this file itself; serves as operator/context metadata.

**Dependencies**
- Implicit dependency on test environment provisioning that creates users/passwords matching these notes.

**Integration role**
- Human-readable fixture contract for the `tests/su/09` scenario family.

**Risks**
- Drift risk: comments can become stale vs actual test VM/container credentials.
- Security hygiene risk if real credentials are reused outside isolated test environments.

**Study notes**
- Verify where these values are actually enforced (likely shared setup scripts or CI image prep), since this file alone does not apply them.

---

### FILE: `sources/base-system/shadow/tests/su/09/env_special-options_`

**Purpose**
- Shell harness that prepares config state and launches the corresponding Expect test for non-root `su myuser` environment behavior.

**Important symbols/configuration**
- `set -e`: fail fast on command errors.
- `testname=$(basename $0)`: derives target `.exp` script from wrapper filename.
- Sources shared helpers:
  - `../../common/config.sh`
  - `../../common/log.sh`
- `export HOME=/root`: hard override to stabilize test behavior in CI (comment mentions `/home/travis` interference).
- Optional mode:
  - If script name ends `_bash`, strips suffix and sets `command="-c bash"` to pass into Expect scenario.
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` then cleared on success.

**Dependencies**
- POSIX shell + core utils (`dirname`, `basename`, `sed`).
- Shared test framework functions from `common/*.sh`.
- Matching Expect file `./$testname.exp`.

**Integration role**
- Adapter between suite-level config mutation/logging framework and interactive `su` assertions in Expect.

**Risks**
- Logging typo/bug: default branch uses `$test` (undefined) instead of `$testname`.
- Filename-coupling fragility: behavior depends on script basename conventions.
- HOME hardcoding may mask real-world environment propagation differences.

**Study notes**
- Compare with sibling wrappers to confirm duplicated pattern and whether `$test` typo is systemic.
- Validate what `change_config` mutates for this case (likely `/etc/login.defs`/PAM-related knobs).

---

### FILE: `sources/base-system/shadow/tests/su/09/env_special-options_.exp`

**Purpose**
- Expect-driven interactive test asserting environment handling when root runs `su myuser` (non-login style), especially PATH reset and identity variables.

**Important symbols/configuration**
- Argument parsing: optional one-arg `command` (e.g., `-c bash`).
- `set timeout 2`: aggressive timeout for each expect step.
- `expect_after default { ... FAIL ... }`: global failure handler.
- Sequence:
  1. Spawn root shell (`/bin/bash`) and verify `id`.
  2. Poison `PATH` with `bar:` prefix.
  3. Run `/bin/su myuser $command`.
  4. Assert switched UID/GID (`424242` fixture-specific).
  5. Assert sanitized `PATH="/bin:/usr/bin"`.
  6. Assert env tuple: `HOME=/home/`, `USER=myuser`, `LOGNAME=myuser`, `SHELL=/bin/sh`.
  7. Exit and print `PASS`.

**Dependencies**
- `expect` runtime and `/bin/bash`.
- Test user `myuser` with UID/GID `424242`.
- `su` binary behavior configured by surrounding harness (`change_config`).

**Integration role**
- Core behavioral oracle for “special options” environment propagation under `su` to non-root user.

**Risks**
- High brittleness:
  - Exact prompt matching (`# ` / `$ `).
  - Exact UID/GID and shell/home assumptions.
  - PATH canonical order expected literally.
- `timeout 2` may flake on slower CI.
- Depends on locale/output stability of `id`.

**Study notes**
- Expected `HOME='/home/'` is unusual (missing username); likely intentional fixture quirk worth tracing in account entry setup.
- The optional `-c bash` path likely changes shell context; check companion `_bash` invocation coverage.

---

### FILE: `sources/base-system/shadow/tests/su/09/env_special_root-options_`

**Purpose**
- Shell harness parallel to `env_special-options_`, but targeting root-`su` environment assertions (`su` to root).

**Important symbols/configuration**
- Same structure and controls as non-root wrapper:
  - `set -e`, derive `testname`, source `config.sh`/`log.sh`.
  - `HOME=/root` stabilization.
  - Optional `_bash` suffix mode sets `command="-c bash"`.
  - Config save/change/restore with failure trap.

**Dependencies**
- Same as sibling wrapper, with target `./$testname.exp` resolving to root-focused Expect script.

**Integration role**
- Executes root-targeted environment scenario inside common test framework.

**Risks**
- Same likely typo: `$test` in log message default branch.
- Same basename convention coupling and environment hardcoding caveats.

**Study notes**
- Nearly duplicate with prior wrapper; candidate for parametrized/shared harness to reduce maintenance drift.

---

### FILE: `sources/base-system/shadow/tests/su/09/env_special_root-options_.exp`

**Purpose**
- Expect scenario verifying environment normalization when invoking `/bin/su` to root from root, including root PATH policy and root identity variables.

**Important symbols/configuration**
- Optional `command` arg support (`-c bash`).
- `timeout 2` + global default failure handler.
- Steps:
  1. Start as root shell, verify `id`.
  2. Modify `PATH` with `bar:`.
  3. Run `/bin/su $command`.
  4. Re-verify root identity.
  5. Assert root PATH reset to `"/sbin:/bin:/usr/sbin:/usr/bin"`.
  6. Assert env tuple `HOME=/root`, `USER=root`, `LOGNAME=root`, `SHELL=/bin/bash`.
  7. Exit with `PASS`.

**Dependencies**
- `expect`, `/bin/bash`, `su` behavior under active config.

**Integration role**
- Complements non-root test by validating root-specific env policy in same `su/09` suite.

**Risks**
- Strict string expectations create distro/config sensitivity (PATH ordering, root shell default).
- Timeout and prompt assumptions can cause nondeterministic CI failures.
- Test effectively assumes no PAM/customization altering root env defaults.

**Study notes**
- This file and non-root counterpart define explicit policy expectations for PATH reset by target account class; useful anchor when auditing `su` env-handling regressions.

