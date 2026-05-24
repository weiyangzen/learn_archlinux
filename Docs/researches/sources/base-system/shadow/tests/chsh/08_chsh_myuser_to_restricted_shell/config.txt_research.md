# Research: sources/base-system/shadow/tests/chsh/08_chsh_myuser_to_restricted_shell/config.txt

Source group: `group-004801-292282ecc4df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chsh/08_chsh_myuser_to_restricted_shell/chsh.test`

**Purpose**
Validates that a non-root user (`myuser`) cannot change their shell to a restricted/non-listed shell (`/bin/bash` in this fixture context) via `chsh`, and that account databases remain unchanged.

**Important symbols / configuration**
- `set -e`: aborts on first failing command.
- Sources shared harness:
  - `../../common/config.sh` (environment/setup helpers like `save_config`, `change_config`, `restore_config`)
  - `../../common/log.sh` (`log_start`, `log_status`)
- Safety/cleanup:
  - `trap '... restore_config' 0` ensures restoration on exit/failure.
- Test action:
  - `su myuser -c "./run.exp /bin/bash"` runs interactive `chsh` flow as `myuser`.
- Verification:
  - `compare_file.pl` checks `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against expected fixtures.

**Dependencies**
- Shell test harness and helper scripts in `tests/common`.
- `su`, `chmod`, Perl (`compare_file.pl`), Expect script `run.exp`.
- Writable `tmp` directory for captured failure output.

**Integration role**
One scenario in the `chsh` test matrix (`08_*`) focused on rejecting restricted shell changes while preserving system account files.

**Risks**
- Message text in `log_start` (“displays its usage message”) appears inconsistent with actual behavior under test.
- Depends on exact system file states and fixture alignment; fragile if harness config changes.
- Relies on `su` and PAM/auth behavior in test environment.

**Study notes**
- This is effectively a regression guard for “invalid shell rejected + no side effects”.
- Compare-file checks make this a strong state-integrity test, not just CLI-output matching.

---

### FILE: `sources/base-system/shadow/tests/chsh/08_chsh_myuser_to_restricted_shell/config.txt`

**Purpose**
No scenario-local config overrides are defined in this file.

**Important symbols / configuration**
- Empty file (blank).

**Dependencies**
- None directly; interpreted by harness only if non-empty.

**Integration role**
Placeholder for per-test config customization; currently unused for this case.

**Risks**
- If future maintainers expect scenario-specific config here, emptiness may hide assumptions in shared defaults.

**Study notes**
- Test behavior is driven by shared `change_config` logic and static fixture files, not by `config.txt`.

---

### FILE: `sources/base-system/shadow/tests/chsh/08_chsh_myuser_to_restricted_shell/run.exp`

**Purpose**
Automates interactive `chsh` session and asserts rejection of the requested shell with a specific error path.

**Important symbols / configuration**
- `set timeout 5`: short interaction timeout.
- Args:
  - Required: `shell` target.
  - Optional: username argument passed to `chsh`.
- Interaction sequence:
  - Expects prompts: password, “Changing the login shell…”, shell-entry prompt.
  - Sends hardcoded password: `myuserF00barbaz`.
  - Sends requested shell.
  - Expects echoed shell then exact error: `chsh: $shell is an invalid shell`.
- Exit logic:
  - On unexpected trailing buffer at EOF, writes `tmp/out` and fails.
  - Prints `PASS` and exits `0` on success path.

**Dependencies**
- `/usr/bin/expect`, `/usr/bin/chsh`.
- Prompt strings from current `chsh` implementation/localization.
- Writable `tmp/out` path for debug output.

**Integration role**
Core behavioral oracle for the scenario; `chsh.test` wraps it with environment setup and full account-file integrity checks.

**Risks**
- Highly brittle to prompt wording/format changes or localization differences.
- Hardcoded credential couples test to fixture user/password setup.
- Short timeout may cause flakes on slow CI environments.

**Study notes**
- Good example of strict interactive protocol testing.
- Complements filesystem-level verification in `chsh.test` to ensure both UX and side-effect correctness.

