# Research: sources/base-system/util-linux/tests/ts/su/environ

Source group: `group-009498-08e8165d3c8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/su/environ`

**Purpose**
- Verifies `su` environment propagation behavior across normal vs login shell modes, and with `--whitelist-environment`.

**Important symbols / configuration**
- `TS_TOPDIR`, `TS_DESC="environ"`, `. "$TS_TOPDIR"/functions.sh`, `ts_init`.
- Guards: `ts_skip_nonroot`, `ts_check_test_command "$TS_CMD_SU"`.
- Test env vars: `ZUU=zuux`, `FOO=abc`, `BAR=baar`.
- Four `su` invocations:
  1. default `--command` (expects inherited env),
  2. `--login` (expects env cleared),
  3. `--login --whitelist-environment FOO`,
  4. `--login --whitelist-environment FOO,BAR`.
- Auth fallback: skip if `Authentication failure` appears in `TS_ERRLOG`.

**Dependencies**
- util-linux test harness (`functions.sh`, `ts_*` helpers).
- `su` binary provided via `TS_CMD_SU`.
- PAM/auth stack behavior affects execution success.

**Integration role**
- Focused regression/behavior test for `su(1)` environment handling flags, isolated from general auth correctness by skip-on-auth-failure logic.

**Risks / gaps**
- Assertions are implicit (output-based, likely compared externally by harness); this file itself does not directly validate expected strings.
- Authentication environment may cause frequent skips, reducing effective coverage.
- Does not test edge cases like whitespace/invalid whitelist entries.

**Study notes**
- Good reference for intended contract: default keeps env, `--login` resets, whitelist selectively restores.
- Check corresponding expected-output artifacts to see exact pass criteria.

---

## FILE: `sources/base-system/util-linux/tests/ts/su/group`

**Purpose**
- Tests `su` group-switching options: primary group (`--group`), supplemental group (`--supp-group`), and numeric group id input.

**Important symbols / configuration**
- Harness setup: `TS_DESC="group"`, `ts_init`, `ts_skip_nonroot`, `ts_check_test_command "$TS_CMD_SU"`.
- Required tools validated: `groupadd`, `groupdel`, `getent` (though `getent` is checked, not used later).
- Runtime values: `username="$(whoami)"`, `grp_name="ts_grp"`, `TS_CMD_ID="id"`.
- Temporary group creation: `groupadd --force "$grp_name"`; skip if creation fails.
- Subtests:
  1. `primary-no-login`
  2. `primary-login`
  3. `supplemental-no-login`
  4. `supplemental-login`
  5. `group-id` (uses gid extracted from `/etc/group`)
- Output pipeline pattern: run `id --groups --name`, `grep -o "$grp_name" | uniq >> "$TS_OUTPUT"`.
- Cleanup: `groupdel "$grp_name"`.

**Dependencies**
- System group management commands and writable group database.
- `su`, `id`, shell pipeline tools (`grep`, `uniq`, `cat`, `cut`).
- PAM/auth can cause skips in login-mode subtests.

**Integration role**
- Covers privilege/group semantics for `su` options in both login and non-login modes; validates both symbolic group name and numeric gid paths.

**Risks / gaps**
- Uses fixed group name `ts_grp`; possible collision with preexisting group or concurrent test runs.
- GID lookup uses `cat /etc/group | grep ...` instead of `getent`, despite checking `getent`; fragile parsing and unnecessary direct file dependence.
- No trap-based cleanup; interrupted runs may leave residual group.
- Auth-failure skip appears only after login subtests; earlier failures may still produce partial artifacts.

**Study notes**
- The comment about `-c` position captures an important CLI parsing rule for `su`.
- Useful script to trace expected behavior of `--group` vs `--supp-group` without deep harness knowledge.

---

## FILE: `sources/base-system/util-linux/tests/ts/su/shell`

**Purpose**
- Validates `su --shell` behavior for command execution using explicit shell selection.

**Important symbols / configuration**
- `TS_DESC="shell"`, harness init via `functions.sh`, `ts_skip_nonroot`.
- `username="$(whoami)"`.
- Two subtests:
  1. `command-option`: `--shell /bin/bash --command "echo $SHELL"`.
  2. `additional-args`: `--shell /bin/bash <user> -c "echo $SHELL"` (tests alternate argument form).
- Outputs to `TS_OUTPUT`, errors to `TS_ERRLOG`.

**Dependencies**
- `su` with `--shell` support.
- `/bin/bash` must exist.
- util-linux test harness subtest helpers.

**Integration role**
- Narrow compatibility check for shell override path and command-passing syntax variants.

**Risks / gaps**
- No explicit `ts_check_test_command "$TS_CMD_SU"` in this file (less defensive than sibling tests).
- No authentication-failure skip logic, unlike other `su` tests.
- Uses current user (`whoami`), so behavior may differ from switching to distinct target users.

**Study notes**
- Minimal smoke test; good for confirming CLI wiring, not full shell-policy/security semantics (e.g., restricted shells, `/etc/shells`, PAM shell restrictions).

