# Research: sources/base-system/util-linux/tests/ts/chfn/gecos

Source group: `group-009403-1ba7ede53ebe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/ts/chfn/gecos`

**Purpose**
- End-to-end shell test for `chfn` GECOS updates against a real local account.
- Verifies that sequential `chfn` invocations change `/etc/passwd` GECOS fields as expected.

**Important symbols / configuration**
- `TS_TOPDIR`, `TS_DESC="gecos"`: test metadata and harness root.
- `. "$TS_TOPDIR"/functions.sh`, `ts_init`, `ts_finalize`: util-linux test harness lifecycle.
- `export LIBUSER_CONF=/dev/null`: neutralizes libuser config influence for deterministic behavior.
- `ts_skip_nonroot`: enforces root-only execution.
- `TS_CMD_CHFN`: harness-provided `chfn` command path.
- Hardcoded test user: `testuser_chfn_test` with UID `9899`.
- Captures pre/post passwd state via `grep testuser /etc/passwd >> "$TS_OUTPUT"`.

**Dependencies**
- External tools: `useradd`, `userdel`, `grep`, shell.
- System files/state: writable `/etc/passwd`; account-management stack must be functional.
- Test harness helpers from `functions.sh`.

**Integration role**
- Sits in `tests/ts/chfn` as a system-level behavioral test complementing input-validation tests.
- Exercises multiple GECOS options (`--full-name`, `--office`, `--office-phone`, `--home-phone`) in one flow.

**Risks / caveats**
- Uses real system account mutation; failures in cleanup could leave residue.
- `grep testuser` is broad and could match unintended accounts with similar names.
- Fixed UID `9899` may collide on some environments.
- Root requirement limits portability in constrained CI environments.

**Study notes**
- Good reference for harness conventions (`ts_check_*`, skip semantics, output capture).
- Demonstrates why environment sanitization (`LIBUSER_CONF`) matters in passwd/libuser-related tests.

---

### `sources/base-system/util-linux/tests/ts/chfn/input`

**Purpose**
- Negative-input validation test for `chfn` argument parsing, focused on rejecting invalid full-name values.

**Important symbols / configuration**
- `TS_DESC="input"`, standard harness setup (`functions.sh`, `ts_init`, `ts_finalize`).
- Subtests:
  - `illegal-passwd-chars`: expects rejection of `foo=bar:,` (comment documents invalid chars `[,:="\n]`).
  - `too-long`: expects rejection when full name length is 257 chars (limit implied as 256).
- Uses `ts_init_subtest` / `ts_finalize_subtest` and writes `"ok"` to `$TS_OUTPUT` only on expected failure paths.

**Dependencies**
- `TS_CMD_CHFN` only (no user creation required).
- Utilities for payload generation: `head`, `tr`, `/dev/zero`.
- Harness subtest support in `functions.sh`.

**Integration role**
- Fast CLI-level guard test for input constraints, likely runnable without privileged account manipulation.
- Complements account-modification tests by isolating validation behavior.

**Risks / caveats**
- Does not assert specific error messages or exit codes beyond “command failed”.
- Length-bound behavior is hardcoded in test expectation; if policy changes, test will fail by design.
- No explicit locale/encoding coverage; assumes byte-count behavior via `head -c`.

**Study notes**
- Useful template for concise negative tests using subtests and success-on-failure logic.
- Highlights documented policy coupling between `chfn` validation rules and test assertions.

