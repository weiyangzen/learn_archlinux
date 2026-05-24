# Research: sources/base-system/shadow/tests/su/08/env_special_root-options_.exp

Source group: `group-006960-8b5bf07d0340`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/su/08/config.txt`
- **Purpose**: Placeholder config file for this test case group; currently empty.
- **Important symbols/config**: None present.
- **Dependencies**: Likely consumed indirectly by shared test harness (`config.sh`), but no direct evidence in this file.
- **Integration role**: Acts as a per-test config slot in the directory layout.
- **Risks**: Empty file may be intentional, but can hide missing test-specific configuration.
- **Study notes**: Verify whether `change_config` in shared helpers expects keys here for other variants.

### `sources/base-system/shadow/tests/su/08/env_special-options_`
- **Purpose**: Shell driver that prepares environment/config and runs matching Expect test (`env_special-options_.exp`).
- **Important symbols/config**:
  - `set -e`: fail fast on command errors.
  - `testname=$(basename $0)`: maps script name to `.exp` filename.
  - `export HOME=/root`: forces root home to stabilize CI behavior.
  - `command="-c bash"` when filename ends in `_bash`.
  - `save_config`, `change_config`, `restore_config` from shared harness.
  - `trap ... restore_config`: ensures cleanup on failure.
- **Dependencies**:
  - `../../common/config.sh`
  - `../../common/log.sh`
  - sibling Expect script (`"./$testname.exp"`).
- **Integration role**: Harness wrapper around interactive `su` behavior checks, with optional “bash command mode”.
- **Risks**:
  - Logging string uses `$test` (undefined) in default branch; likely typo for `$testname`.
  - Filename-based `_bash` mode is fragile if naming conventions drift.
  - Hardcoded `HOME=/root` may mask environment issues.
- **Study notes**: Compare with neighboring test drivers to confirm `$test` typo pattern and `_bash` variant invocation method.

### `sources/base-system/shadow/tests/su/08/env_special-options_.exp`
- **Purpose**: Expect test validating `su myuser` environment handling, especially `PATH` reset and identity variables.
- **Important symbols/config**:
  - Optional arg `command` (`-c bash` passthrough from wrapper).
  - `set timeout 2`, `expect_after default ... FAIL`: strict timing/failure behavior.
  - Sequence:
    1. Start root shell (`spawn /bin/bash`), verify root identity.
    2. Pollute `PATH` with `bar:...`.
    3. Run `/bin/su myuser $command`.
    4. Assert UID/GID switch to `myuser`.
    5. Assert `PATH` reset to expected non-root default.
    6. Assert `HOME/USER/LOGNAME/SHELL` output equals expected user values.
- **Dependencies**:
  - `/usr/bin/expect`
  - `/bin/bash`, `/bin/su`
  - Existing account `myuser` with UID/GID `424242`.
- **Integration role**: Behavioral regression check for `su` env sanitization rules under “regular su (preserve environment)”.
- **Risks**:
  - Hardcoded prompt expectations (`# `, `$ `) and exact ids can fail across distro/config differences.
  - Very short timeout (2s) can be flaky under load.
  - Hardcoded shell `/bin/sh` for `myuser` may not match test fixture everywhere.
- **Study notes**: This test explicitly expects `PATH` reset despite “preserve environment”, capturing a nuanced policy boundary.

### `sources/base-system/shadow/tests/su/08/env_special_root-options_`
- **Purpose**: Shell driver for root-target variant (`su` to root), structurally same as non-root wrapper.
- **Important symbols/config**: Same control flow and knobs as `env_special-options_` (`HOME=/root`, optional `_bash` mode, config save/change/restore, failure trap).
- **Dependencies**: Same shared harness scripts and matching `.exp`.
- **Integration role**: Runs root-target environment propagation/reset checks with identical harness mechanics.
- **Risks**:
  - Same probable typo: `$test` instead of `$testname` in default log message.
  - Same naming-coupled `_bash` dispatch fragility.
- **Study notes**: Nearly duplicated with the other wrapper; candidate for refactor if duplication is widespread.

### `sources/base-system/shadow/tests/su/08/env_special_root-options_.exp`
- **Purpose**: Expect test validating `su` to root environment behavior and root-specific `PATH` defaults.
- **Important symbols/config**:
  - Same optional `command` arg handling.
  - Sets contaminated `PATH`, runs `/bin/su $command` (no target user -> root path).
  - Verifies:
    - identity remains root,
    - `PATH` reset to root-safe default (`/usr/local/sbin:...:/bin`),
    - `HOME/USER/LOGNAME/SHELL` resolve to root expectations (`/root`, `root`, `/bin/bash`).
- **Dependencies**:
  - `expect`, `/bin/bash`, `/bin/su`.
- **Integration role**: Complements non-root test by asserting root login environment policy.
- **Risks**:
  - Prompt and exact-string matching is brittle.
  - Timeout 2s may cause intermittent failures.
  - Assumes root shell is `/bin/bash`; systems using different root shell could fail.
- **Study notes**: Together with the non-root `.exp`, these tests encode two distinct sanitized `PATH` baselines (user vs root).

