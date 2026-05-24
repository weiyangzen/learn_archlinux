# Research: sources/base-system/shadow/tests/chsh/10_chsh_myuser_to_non_executable_shell/config.txt

Source group: `group-004807-cf2f1f3fa57f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chsh/10_chsh_myuser_to_non_executable_shell/chsh.test`

**Purpose**
- End-to-end regression test for `chsh`: verifies a regular user (`myuser`) cannot change to a shell path that exists in `/etc/shells` but is **not executable**.

**Important symbols / configuration**
- `set -e`: aborts on first failing command.
- Shared harness imports:
  - `../../common/config.sh` for `save_config`, `change_config`, `restore_config`
  - `../../common/log.sh` for `log_start`, `log_status`
- `trap ... 0`: on script exit, logs failure, restores config, removes `/tmp/bash`.
- Test setup:
  - `echo /tmp/bash >> /etc/shells`
  - `cp /bin/bash /tmp/bash`
  - `chmod a-x /tmp/bash` (core condition under test)
- Executes interaction via `su myuser -c "./run.exp /tmp/bash"`.

**Dependencies**
- System tools: `su`, `chmod`, `cp`, shell utilities.
- Test harness Perl comparator: `../../common/compare_file.pl`.
- Expect script `run.exp`.
- Writable test environment touching `/etc/shells`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.

**Integration role**
- Fits into shadow’s `chsh` test suite as a negative validation path.
- After command execution, asserts no unintended state changes by comparing passwd/group/shadow/gshadow against fixture files.

**Risks**
- Hardcoded temp path `/tmp/bash` can collide with parallel runs.
- Modifying `/etc/shells` requires privileged/isolation-safe test environment.
- `chmod a+w tmp` assumes local `tmp` dir semantics from harness; fragile if layout changes.
- If `su`/PAM prompts differ, downstream expect interaction can fail.

**Study notes**
- Key behavior under test is stricter than membership in `/etc/shells`: shell must also satisfy executability checks.
- State verification indicates expected result is rejection without account database mutation.

---

## `sources/base-system/shadow/tests/chsh/10_chsh_myuser_to_non_executable_shell/config.txt`

**Purpose**
- Placeholder config file for this case; currently empty.

**Important symbols / configuration**
- No entries; all effective setup comes from `chsh.test` and common harness functions.

**Dependencies**
- None directly.

**Integration role**
- Maintains consistent directory/test-case structure used across suite variants.

**Risks**
- Empty file may imply hidden reliance on defaults from shared harness; behavior can drift if global defaults change.

**Study notes**
- Useful to compare against sibling test directories where `config.txt` is populated to understand optional per-case overrides.

---

## `sources/base-system/shadow/tests/chsh/10_chsh_myuser_to_non_executable_shell/run.exp`

**Purpose**
- Automates interactive `chsh` session and verifies rejection message for non-executable shell.

**Important symbols / configuration**
- `set timeout 5`: short interaction timeout.
- CLI contract:
  - `run.exp [shell] [user]`
  - With user arg: `spawn /usr/bin/chsh <user>`; otherwise current user.
- Prompt/flow expectations:
  - `"Password: "`
  - `"Changing the login shell for myuser"`
  - `"Enter the new value, or press ENTER for the default"`
  - regex prompt `Login Shell ... ]:`
- Sends hardcoded password: `myuserF00barbaz`.
- Asserts exact error: `chsh: $shell is an invalid shell\r\n`.
- EOF block treats unexpected trailing buffer as failure, writing diagnostics to `tmp/out`.

**Dependencies**
- `/usr/bin/expect`, `/usr/bin/chsh`.
- Stable English prompt strings and line endings.
- `tmp/` directory for failure artifact.

**Integration role**
- Encapsulates terminal dialogue so shell test script can remain declarative and focus on filesystem-state assertions.

**Risks**
- Locale/prompt text dependency is brittle (non-English systems likely fail).
- Hardcoded password couples to fixture account provisioning.
- Timeout of 5 seconds may be tight on slow CI.
- Exact-string matching for error output can break on minor message wording changes.

**Study notes**
- This script validates both UX path and semantic rejection; the surrounding `chsh.test` then validates no persistence-side effects.

