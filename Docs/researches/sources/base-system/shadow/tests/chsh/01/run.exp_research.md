# Research: sources/base-system/shadow/tests/chsh/01/run.exp

Source group: `group-004782-b809615d5198`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chsh/01/run`

**Purpose**
- End-to-end shell-script test harness for `chsh` behavior in Shadow’s test suite, focused on permission rules, restricted shell handling, invalid shell entry validation, and interactive mode checks.

**Important symbols / configuration**
- `set -e`: aborts on first failing command.
- `save()` / `restore()`: snapshot and restore `/etc/{passwd,group,shadow,gshadow,shells}` (+ backup `-` variants) via local `tmp/`.
- `trap '... restore' 0`: always restores system files at script exit; prints `FAIL` on non-zero exit.
- Test fixture injection: copies `data/{passwd,group,shadow,gshadow,shells}` into `/etc`.
- Uses fixed expected passwd entries via `getent passwd <user>` string equality checks.
- Captures stderr in `tmp/out`, validates exact diagnostics using `diff` (`data/chsh1`, `data/chsh2`) or `grep -E`.
- Interactive paths delegated to `./run.exp`.

**Dependencies**
- External commands: `cp`, `rm`, `rmdir`, `chsh`, `su`, `getent`, `diff`, `grep`, `wc`, `cut`.
- Files/fixtures: `data/*`, `data/chsh1`, `data/chsh2`, and executable `run.exp`.
- Environment assumptions: writable `/etc`, presence of users `myuser`/`myuser2`, root privileges, known password/setup noted in comments.

**Integration role**
- Acts as a privileged integration/regression test touching real NSS account files, validating both non-interactive and expect-driven interactive `chsh` flows.
- Complements lower-level tests by asserting real command output and policy behavior under `su`/root contexts.

**Risks**
- High host coupling: directly modifies `/etc`; unsafe outside isolated test environments.
- Brittle expectations: exact `getent` line and stderr matching may break with localization/output wording changes.
- Comment/code mismatch: header says “Test chage options” though script tests `chsh`.
- Partial coverage: several scenarios are commented out (non-root restricted-shell transitions, non-executable shell case).

**Study notes**
- Review why colon-containing shell paths (`tmp/sh:ell`) are rejected despite being listed in `/etc/shells`.
- Compare enabled vs commented tests to identify historical behavior changes or missing expect coverage.
- Check whether `trap ... 0` semantics are relied on portably across `/bin/sh` variants in target CI images.

---

### FILE: `sources/base-system/shadow/tests/chsh/01/run.exp`

**Purpose**
- `expect` driver for interactive `chsh` prompts, used by `run` to validate prompt flow and error-free completion.

**Important symbols / configuration**
- `set timeout 5`: short interaction timeout.
- Argument handling:
  - `run.exp [shell] [user]`
  - `spawn /usr/bin/chsh [user]` when user is provided, else current user.
- Prompt assertions:
  - Expects fixed strings:
    - `"Changing the login shell for myuser"`
    - `"Enter the new value, or press ENTER for the default"`
    - regex for input prompt `Login Shell ... ]: `
- Sends desired shell via `send "$shell\r"`.
- On `eof`, treats any residual buffer output as failure and writes it to `tmp/out`; prints `PASS`/`FAIL`.

**Dependencies**
- `expect` interpreter and `/usr/bin/chsh`.
- Shared temp path contract with caller script: writes `tmp/out` on failure.

**Integration role**
- Encapsulates interactive TTY flow that shell script alone cannot handle cleanly.
- Enables `run` to reuse one automation path for multiple interactive shell values.

**Risks**
- Very strict prompt matching; can fail on minor wording/format/localization differences.
- Hardcoded `myuser` in expected banner reduces portability if fixture usernames change.
- Timeout (`5s`) may be flaky on slow CI or loaded systems.

**Study notes**
- If prompt text changes upstream, update this script and corresponding tests together.
- Consider parameterizing expected username text from argv/fixtures to reduce hardcoding drift.

