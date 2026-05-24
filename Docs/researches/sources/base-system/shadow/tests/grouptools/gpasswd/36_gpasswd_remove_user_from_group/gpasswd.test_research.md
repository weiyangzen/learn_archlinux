# Research: sources/base-system/shadow/tests/grouptools/gpasswd/36_gpasswd_remove_user_from_group/gpasswd.test

Source group: `group-005878-e75833c529a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/gpasswd/36_gpasswd_remove_user_from_group/config.txt`

### Purpose
Defines the test fixture assumptions for the `gpasswd` remove-user scenario:
- No testsuite password.
- Known root/myuser passwords (for test environment setup).
- Initial membership state: user `foo` is in group `users`.

### Important symbols / configuration
- Commented credential hints:
  - `rootF00barbaz`
  - `myuserF00barbaz`
- Membership precondition (human-readable): `user foo, in group users`.

### Dependencies
- Consumed indirectly by test harness/setup scripts that prepare account/group state before `gpasswd.test` runs.
- Relies on surrounding test framework conventions for parsing fixture metadata.

### Integration role
Acts as baseline state documentation/config for this test case so expected post-action files (`data/group`, `data/gshadow`) can be validated deterministically.

### Risks
- If fixture application logic changes or ignores this file, test intent and actual runtime state can diverge silently.
- Password lines are comments; if maintainers assume they are actively enforced, debugging may be misleading.

### Study notes
- Treat this as declarative context, not executable logic.
- Verify where/if this file is parsed in the broader shadow test harness before relying on it for automation guarantees.

---

## `sources/base-system/shadow/tests/grouptools/gpasswd/36_gpasswd_remove_user_from_group/gpasswd.test`

### Purpose
Executes and validates that `gpasswd -d foo users` removes user `foo` from group `users` without unintended changes to unrelated account files.

### Important symbols / configuration
- `set -e`: abort on first failing command.
- Harness imports:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle helpers:
  - `save_config`, `change_config`, `restore_config`
  - `log_start`, `log_status`
- Safety trap:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Core action:
  - `gpasswd -d foo users`
- Validation commands:
  - `compare_file.pl config/etc/passwd /etc/passwd`
  - `compare_file.pl data/group /etc/group`
  - `compare_file.pl config/etc/shadow /etc/shadow`
  - `compare_file.pl data/gshadow /etc/gshadow`

### Dependencies
- Shell runtime (`/bin/sh`), `gpasswd`, perl comparator script.
- Test framework common scripts and fixture directories (`config/`, `data/`).
- Writable/isolated passwd/group databases managed by `change_config`.

### Integration role
This is a regression test in shadow’s grouptools suite, asserting:
- Functional behavior of `gpasswd -d`.
- No unintended mutation of `passwd`/`shadow`.
- Correct mutation of `group`/`gshadow`.

### Risks
- Log message says “Remove user foo to group bin” but command targets `users`; this mismatch can confuse triage.
- Test assumes fixture state is exact; any upstream fixture drift causes false failures.
- Runs privileged account DB manipulations; incorrect sandboxing could affect host state if harness isolation fails.
- `trap '' 0` at end disables exit trap only after explicit restore; premature exits rely entirely on trap correctness.

### Study notes
- The TODO (“maybe this is wrong”) likely refers to test description wording; inspect neighboring tests for expected phrasing/semantics.
- Compare expected `data/group` and `data/gshadow` to understand exact membership/admin-entry deltas being asserted.
- Good candidate to tighten output strings for maintainability without changing behavior.

