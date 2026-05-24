# Research: sources/base-system/shadow/tests/grouptools/gpasswd/41_gpasswd_remove_user_from_group-no_gshadow_file/gpasswd.test

Source group: `group-005898-e9ccaefbf116`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/41_gpasswd_remove_user_from_group-no_gshadow_file/config.txt`

### Purpose
Defines fixture assumptions for this test scenario: no testsuite password setup, known root/myuser passwords, and a user/group relationship (`foo` in `users`).

### Important symbols / configuration
- Commented credential hints:
  - `root` password: `rootF00barbaz`
  - `myuser` password: `myuserF00barbaz`
- Membership statement: `user foo, in group users`

### Dependencies
- Consumed implicitly by the test harness/environment setup (`change_config` flow in sibling test script).
- Relies on testsuite conventions for parsing plain-text fixture metadata.

### Integration role
Acts as human-readable scenario config paired with expected file snapshots and the executable test script for the same case directory.

### Risks
- Mostly comment-driven; if harness behavior changes, comments may drift from real fixture state.
- No machine-enforced schema visible here, so mismatches can go unnoticed until runtime checks fail.

### Study notes
- This file encodes scenario intent rather than executable logic.
- The critical invariant for this case is: `foo` initially belongs to `users`, enabling removal verification.

---

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/41_gpasswd_remove_user_from_group-no_gshadow_file/gpasswd.test`

### Purpose
Validates that `gpasswd -d` can remove a user from a group even when `/etc/gshadow` is absent, and that only intended account databases change.

### Important symbols / configuration
- `set -e`: fail fast on any command error.
- Test harness sourcing:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle controls:
  - `save_config`
  - `trap '... restore_config' 0` (restore-on-exit fallback)
  - `change_config`
  - explicit final `restore_config` and trap clear
- Core operation:
  - `rm -f /etc/gshadow`
  - `gpasswd -d foo users`
- Assertions via `compare_file.pl`:
  - `/etc/passwd` vs `config/etc/passwd`
  - `/etc/group` vs `data/group`
  - `/etc/shadow` vs `config/etc/shadow`
  - `test ! -f /etc/gshadow`

### Dependencies
- External commands: `gpasswd`, `rm`, `test`, shell.
- Common test utilities/scripts: `config.sh`, `log.sh`, `compare_file.pl`.
- Test fixture files under local `config/` and `data/`.
- Requires privileged/system-test environment that permits modifying `/etc/*`.

### Integration role
This is a negative-path/edge-condition regression test in shadow’s grouptools suite, ensuring group-member removal behavior remains correct without gshadow persistence.

### Risks
- Message inconsistency: echo says “group bin” but command targets `users`; can confuse debugging.
- Uses real `/etc/*` paths; failures in setup/restore could impact host state if isolation is weak.
- `trap ... 0` style is shell-dependent legacy behavior; portability assumptions matter.

### Study notes
- The test intentionally checks non-target files (`passwd`, `shadow`) remain unchanged.
- Success condition includes absence of `/etc/gshadow` after operation, confirming no implicit recreation in this path.
- Good candidate for harmonizing log text with actual command to reduce ambiguity.

