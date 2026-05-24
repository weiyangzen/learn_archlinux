# Research: sources/base-system/shadow/tests/grouptools/gpasswd/16_gpasswd_change_member_list-no_gshadow_file/gpasswd.test

Source group: `group-005806-792448d375f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` (`.../16_gpasswd_change_member_list-no_gshadow_file/config.txt`)

**Purpose**
- Defines initial test scenario metadata and account/group assumptions for the test case where `gpasswd` updates group members while `/etc/gshadow` is absent.

**Important Symbols / Configuration**
- Comments document credentials used by the wider testsuite context (`root`, `myuser`).
- Declares user/group relationship: `user foo, in group users`.

**Dependencies**
- Consumed implicitly by surrounding shadow testsuite tooling (not directly executed).
- Relies on pre-provisioned accounts/groups matching this description.

**Integration Role**
- Acts as fixture documentation/config input for the matching `gpasswd.test`.
- Aligns expected pre-state with post-checks in test data (`data/group`, etc.).

**Risks**
- If actual fixture state diverges (user/group missing or different membership), test conclusions may be misleading.
- Plaintext password comments are test-only but still sensitive pattern-wise if copied outside test environments.

**Study Notes**
- This file is mostly declarative context; behavioral verification is implemented in the shell test script.

---

## `gpasswd.test` (`.../16_gpasswd_change_member_list-no_gshadow_file/gpasswd.test`)

**Purpose**
- Verifies `gpasswd -M foo users` works when `/etc/gshadow` does not exist, and only intended files are modified.

**Important Symbols / Configuration**
- `set -e`: fail-fast on command errors.
- `save_config` / `restore_config` / `change_config`: test harness lifecycle hooks from common scripts.
- `trap 'log_status ... "FAILURE"; restore_config' 0`: ensures cleanup + failure logging on abnormal exit.
- Core action:
  - `rm -f /etc/gshadow`
  - `gpasswd -M foo users`
- Validation via `compare_file.pl`:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `data/group`
  - `/etc/shadow` vs `config/etc/shadow`
  - asserts `/etc/gshadow` is still absent.

**Dependencies**
- Shared test utilities:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
  - `../../../common/compare_file.pl`
- System tools/files:
  - `gpasswd`, `rm`, `test`
  - direct writes/reads under `/etc/*` (privileged test environment).

**Integration Role**
- Part of shadow’s `grouptools/gpasswd` regression suite, targeting behavior without `gshadow`.
- Confirms compatibility/fallback semantics and absence of unintended side effects on passwd/shadow.

**Risks**
- High system coupling: manipulates real `/etc` paths; unsafe outside isolated test environments.
- Strong fixture dependence: expected files in `config/` and `data/` must exactly match harness-prepared state.
- `trap ... 0` pattern means trap fires on all exits unless cleared; script correctly clears it at success, but future edits could break cleanup semantics.

**Study Notes**
- Test intent is narrow and clear: group membership update should be reflected in `/etc/group` even when `/etc/gshadow` is missing, with no recreation of `gshadow` and no changes to passwd/shadow.

