# Research: sources/base-system/shadow/tests/grouptools/gpasswd/03_gpasswd_change_member_list/gpasswd.test

Source group: `group-005754-a49de76673b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/03_gpasswd_change_member_list/config.txt`

**Purpose**
- Defines the baseline account/group state for this test scenario: changing a group member list from empty to one member (`foo`) for group `users`.

**Important Symbols / Configuration**
- Comments document expected test credentials:
  - root password: `rootF00barbaz`
  - myuser password: `myuserF00barbaz`
- Scenario note: `user foo, in group users` (target membership expectation context).

**Dependencies**
- Consumed indirectly by shared test harness scripts (`change_config`, `save_config`, etc.) sourced in `gpasswd.test`.
- Relies on surrounding fixture directories (`config/`, `data/`) used for file comparisons.

**Integration Role**
- Acts as human-readable scenario metadata and likely fixture guidance for environment setup before invoking `gpasswd -M`.

**Risks**
- Credential comments can become stale if fixture generation changes.
- Ambiguity: file is descriptive, not executable; mismatch with actual fixture files could mislead debugging.

**Study Notes**
- Validate consistency between this narrative config and expected outputs in `data/group` and `data/gshadow`.
- Useful as quick intent summary when triaging this test case.

---

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/03_gpasswd_change_member_list/gpasswd.test`

**Purpose**
- End-to-end functional test verifying `gpasswd -M foo users` correctly updates group membership files for the “0 -> 1 member” case.

**Important Symbols / Configuration**
- `set -e`: fail-fast on command error.
- `cd $(dirname $0)`: runs relative to test directory.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`, `change_config`, `restore_config`
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0` for cleanup on exit/failure.
- Core action:
  - `gpasswd -M foo users`
- Assertions via `compare_file.pl` against system files:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `data/group`
  - `/etc/shadow` vs `config/etc/shadow`
  - `/etc/gshadow` vs `data/gshadow`

**Dependencies**
- Runtime tools: `sh`, `gpasswd`, Perl compare script.
- Shared harness scripts and prepared fixture trees (`config`, `data`).
- Requires permissions/environment allowing writes to `/etc/group` and `/etc/gshadow` in test context.

**Integration Role**
- One test node in Shadow’s `grouptools/gpasswd` suite; validates member-list replacement behavior and protects regression around file mutations.

**Risks**
- Direct comparison with `/etc/*` is environment-sensitive; non-isolated hosts can cause false failures or dangerous side effects.
- Exit trap on signal `0` (EXIT) is robust for normal termination, but external interruption handling is not explicit.
- Assumes deterministic file formatting/order in expected fixtures.

**Study Notes**
- Key invariant: only group-related files should change meaningfully; passwd/shadow are checked for no unintended drift.
- Good reference test for understanding how the Shadow suite stages config, executes privileged command, and validates full-file state.

