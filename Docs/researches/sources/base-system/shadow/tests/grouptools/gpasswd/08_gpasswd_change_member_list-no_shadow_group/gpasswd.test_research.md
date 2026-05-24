# Research: sources/base-system/shadow/tests/grouptools/gpasswd/08_gpasswd_change_member_list-no_shadow_group/gpasswd.test

Source group: `group-005774-1a2e27ff3471`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/08_gpasswd_change_member_list-no_shadow_group/config.txt`

### Purpose
Defines baseline account/group assumptions for this test scenario where `gpasswd` membership updates are validated in a setup without a shadow-group entry.

### Important Symbols / Configuration
- Commented credentials indicate expected test fixture passwords:
  - `root` password: `rootF00barbaz`
  - `myuser` password: `myuserF00barbaz`
- Declares initial group state:
  - `foo` is in group `users`.
- “no testsuite password” comment suggests authentication handling is fixture-driven rather than testsuite-global.

### Dependencies
- Consumed indirectly by test harness setup (`change_config`/fixture application in shared scripts), not executed itself.

### Integration Role
- Serves as human-readable fixture metadata for the paired `gpasswd.test`.
- Anchors the precondition “members exist before clearing list” (the test title says “2 -> 0 groups,” while this file explicitly names at least `foo` in `users`).

### Risks
- Drift risk if declared fixture notes do not match actual applied `config/` and `data/` files.
- Ambiguity risk: comments are descriptive, not machine-validated.

### Study Notes
- Treat this file as scenario documentation; actual assertions are enforced by file comparisons in `gpasswd.test`.
- Useful for understanding intended initial membership before `gpasswd -M "" users`.

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/08_gpasswd_change_member_list-no_shadow_group/gpasswd.test`

### Purpose
Automated regression test verifying `gpasswd -M "" users` can clear a group’s member list in a “no shadow group” context, and only expected account DB files change.

### Important Symbols / Configuration
- `set -e`: fail fast on command errors.
- Shared harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `save_config`
  - `change_config`
  - `restore_config`
- Failure-safe trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core action under test:
  - `gpasswd -M "" users`
- Assertions via canonical file diff tool:
  - `compare_file.pl config/etc/passwd /etc/passwd`
  - `compare_file.pl data/group /etc/group`
  - `compare_file.pl config/etc/shadow /etc/shadow`
  - `compare_file.pl data/gshadow /etc/gshadow`
- Success finalization:
  - `log_status ... "SUCCESS"`
  - `restore_config`
  - `trap '' 0` (disables EXIT trap after clean completion)

### Dependencies
- System tool: `gpasswd`
- Harness scripts: `config.sh`, `log.sh`
- Comparator: `../../../common/compare_file.pl`
- Prepared fixture files under local `config/` and `data/`
- Writable/isolated test environment touching `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` (likely via harness indirection/chroot/container)

### Integration Role
- Part of Shadow’s `grouptools/gpasswd` test suite.
- Validates behavior and side effects at the file-database level, not just command exit code.
- Ensures consistency across passwd/group/shadow/gshadow after membership reset.

### Risks
- High environment sensitivity: direct checks against `/etc/*` require strict isolation; unsafe on host if harness is misconfigured.
- Test-name vs message mismatch (`2 -> 0 groups` vs “set the list of members”) may confuse intent.
- Depends on fixture exactness; small fixture drift can cause false failures.

### Study Notes
- Strong pattern for stateful account-tool tests: snapshot → mutate → compare all relevant DB files → restore.
- Notable that `passwd` and `shadow` are asserted unchanged here, while `group`/`gshadow` are expected to reflect cleared members.

