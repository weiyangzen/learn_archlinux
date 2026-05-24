# Research: sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/data/userdel.err

Source group: `group-007349-f22505753603`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/data/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/data/group)
- Purpose: fixture for `/etc/group` in a `userdel` test sandbox.
- Important symbols/configuration: standard system groups with fixed GIDs; mostly empty member lists; includes `crontab` and `Debian-exim`.
- Dependencies: must stay structurally consistent with `gshadow`; GID mappings should align with primary GIDs referenced in `passwd`.
- Integration role: provides deterministic group database context while the test exercises home-directory deletion behavior.
- Risks: no explicit `foo` group/user here, so the scenario likely depends on setup done elsewhere in the test harness.
- Study notes: this file is mostly baseline noise; key value is stable numeric IDs and parse-valid format.

### [sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/data/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/data/gshadow)
- Purpose: companion fixture for `/etc/gshadow`.
- Important symbols/configuration: `*`/`x` group password markers; empty admin/member fields (`::`) throughout.
- Dependencies: line-level user/group name consistency with `group` is required for clean shadow-utils behavior.
- Integration role: ensures group-shadow lookup paths are satisfied during `userdel` execution.
- Risks: any drift from `group` can cause parse or semantic inconsistencies and mask the real test target.
- Study notes: security semantics are intentionally inert here; file mainly satisfies tool expectations.

### [sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/data/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/data/passwd)
- Purpose: fixture for `/etc/passwd` with typical Debian-like system accounts.
- Important symbols/configuration: username/UID/GID/home/shell tuples; includes `nobody` and `Debian-exim`; no `foo` entry in this static snapshot.
- Dependencies: usernames must match `shadow`; GIDs should resolve via `group`.
- Integration role: base account namespace used by the `userdel` test environment.
- Risks: absence of `foo` implies dynamic account creation in setup; if setup fails, expected `userdel.err` output may never occur.
- Study notes: good indicator that this dataset is a pre-state, not the full runtime state for the test case.

### [sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/data/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/data/shadow)
- Purpose: fixture for `/etc/shadow`.
- Important symbols/configuration: valid root hash entry; most system accounts locked with `*`; `Debian-exim` locked with `!`; standard aging fields present.
- Dependencies: username parity with `passwd` is mandatory.
- Integration role: allows shadow-aware account operations to run in a realistic passwd/shadow pair.
- Risks: stale/inconsistent username list vs `passwd` would break test preconditions.
- Study notes: password contents are incidental for this case; existence and formatting matter more than auth behavior.

### [sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/data/userdel.err](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/10_userdel_del_homedir_wrong_owner/data/userdel.err)
- Purpose: golden stderr expectation for the negative branch under test.
- Important symbols/configuration: exact message text: `userdel: /home/foo not owned by foo, not removing`.
- Dependencies: compared by test harness against actual `userdel` stderr output.
- Integration role: verifies safety behavior that `userdel` refuses to remove a home directory not owned by target user.
- Risks: brittle to wording/punctuation/localization changes in upstream `userdel` output.
- Study notes: this is the key assertion artifact; all account/group fixtures exist mainly to make this branch reachable.

