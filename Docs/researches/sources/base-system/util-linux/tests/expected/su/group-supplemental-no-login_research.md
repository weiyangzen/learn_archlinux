# Research: sources/base-system/util-linux/tests/expected/su/group-supplemental-no-login

Source group: `group-009377-1c4974ec4613`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/expected/su/environ`

**Purpose**
- Golden output for `su` environment-handling tests.
- Encodes how variables (`foo`, `bar`, `zuu`) should appear under different `su` invocation modes (likely preserving, clearing, or partially overriding environment).

**Important symbols/configuration**
- Variable triplet: `foo`, `bar`, `zuu`.
- Four expected lines capture distinct environment states:
  - all set,
  - all cleared,
  - only `foo` retained,
  - `foo` + `bar` retained.

**Dependencies**
- Consumed by the util-linux test harness for `su`.
- Depends on deterministic env setup in the corresponding test script.

**Integration role**
- Regression oracle: verifies `su` does not unexpectedly leak/drop env vars across option combinations.

**Risks**
- Fragile if whitespace/formatting changes in test commands.
- Behavior differences across distros/PAM/environment policy can cause mismatches.

**Study notes**
- Map each line to its exact test case in the `su` test script to understand option-to-env behavior.
- Check whether login shell mode (`-l`) or preserve-env flags are the differentiators.

---

### FILE: `sources/base-system/util-linux/tests/expected/su/group-group-id`

**Purpose**
- Expected group name output for a `su` group-ID-related test.

**Important symbols/configuration**
- Expected token: `ts_grp`.

**Dependencies**
- Requires test fixture user/group setup where target group resolves to `ts_grp`.

**Integration role**
- Confirms `su` sets/evaluates effective group context as intended for this scenario.

**Risks**
- Fails if fixture group naming differs or NSS/group resolution is non-deterministic.

**Study notes**
- Compare with corresponding test command (`id -gn`, `groups`, etc.) to confirm whether this checks primary or effective group.

---

### FILE: `sources/base-system/util-linux/tests/expected/su/group-primary-login`

**Purpose**
- Golden output for primary-group behavior when using login-style `su`.

**Important symbols/configuration**
- Expected output: `ts_grp`.

**Dependencies**
- Fixture account/group definitions and login-mode `su` semantics.

**Integration role**
- Verifies login-mode transitions preserve/set primary group correctly.

**Risks**
- PAM/login policy differences may alter resulting group context.

**Study notes**
- Cross-check against non-login primary-group test to isolate login-mode effects.

---

### FILE: `sources/base-system/util-linux/tests/expected/su/group-primary-no-login`

**Purpose**
- Expected output for primary-group behavior without login mode.

**Important symbols/configuration**
- Expected output: `ts_grp`.

**Dependencies**
- Same fixture group mapping as related group tests.

**Integration role**
- Baseline check for non-login `su` group assignment.

**Risks**
- Subtle differences in local account policy or test runner privileges can change output.

**Study notes**
- Diff against `group-primary-login` behavior in test scripts; identical output implies no primary-group delta between modes in this fixture.

---

### FILE: `sources/base-system/util-linux/tests/expected/su/group-supplemental-login`

**Purpose**
- Golden output for supplemental-group behavior under login-mode `su`.

**Important symbols/configuration**
- Expected output: `ts_grp`.

**Dependencies**
- Supplemental group fixture and how test command prints group set.

**Integration role**
- Guards against regressions in supplemental group initialization for login sessions.

**Risks**
- If command output includes ordering or multiple groups on some systems, single-token expectation can be brittle.

**Study notes**
- Verify whether test narrows output (e.g., grep/filter) to just `ts_grp` to reduce platform variance.

---

### FILE: `sources/base-system/util-linux/tests/expected/su/group-supplemental-no-login`

**Purpose**
- Expected supplemental-group output for non-login `su`.

**Important symbols/configuration**
- Expected output: `ts_grp`.

**Dependencies**
- Same test fixture and group-resolution stack.

**Integration role**
- Complements login variant; validates supplemental group behavior in ordinary `su` mode.

**Risks**
- Same NSS/PAM and output-format fragility as other group tests.

**Study notes**
- Read paired test implementation to confirm whether this checks membership presence vs exact full group list.

---

### FILE: `sources/base-system/util-linux/tests/expected/su/shell-additional-args`

**Purpose**
- Expected shell path output when `su` is invoked with additional shell arguments.

**Important symbols/configuration**
- Expected shell: `/bin/bash`.

**Dependencies**
- Target user shell setup in fixture and how `su` interprets shell/argument options.

**Integration role**
- Ensures option parsing does not accidentally switch to a different shell.

**Risks**
- Environment differences where target shell is not `/bin/bash` will fail unless fixture enforces it.

**Study notes**
- Inspect corresponding test to see if this validates `$SHELL`, `ps` command name, or executed interpreter path.

---

### FILE: `sources/base-system/util-linux/tests/expected/su/shell-command-option`

**Purpose**
- Golden output for shell selection when using `su` command-option mode.

**Important symbols/configuration**
- Expected shell path: `/bin/bash`.

**Dependencies**
- `su` option semantics and fixture account shell definition.

**Integration role**
- Confirms command-option execution still uses the intended shell.

**Risks**
- Distros with different default shell path (`/usr/bin/bash`) may require normalization in tests.

**Study notes**
- Compare with `shell-additional-args`; identical expectation suggests both paths should converge to the same shell resolver behavior.

