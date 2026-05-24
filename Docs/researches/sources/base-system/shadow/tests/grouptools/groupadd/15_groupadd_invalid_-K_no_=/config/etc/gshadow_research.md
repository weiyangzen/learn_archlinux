# Research: sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/config/etc/gshadow

Source group: `group-006067-7aa14d9fa84a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/config/etc/group)
- **Purpose:** Baseline `/etc/group` fixture for a `groupadd` negative test case (`invalid -K` syntax implied by directory name).
- **Important symbols/config:** Classic Debian-like system groups with fixed GIDs (`root:0`, service groups, `users:100`, `crontab:101`, `Debian-exim:102`, `nogroup:65534`), all with empty member lists.
- **Dependencies:** Must stay aligned with matching principals in `gshadow` and with primary GIDs referenced in `passwd`.
- **Integration role:** Defines pre-test group namespace and allocation landscape so `groupadd` behavior can be validated deterministically.
- **Risks:** Any drift vs `gshadow`/`passwd` can cause failures unrelated to `-K` parsing; hardcoded distro-specific IDs reduce portability.
- **Study notes:** `nogroup` at `65534` and sparse low-ID system groups are key fixtures for boundary/legacy behavior.

### [sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/config/etc/gshadow)
- **Purpose:** Shadow-group companion fixture to `/etc/group` for the same test setup.
- **Important symbols/config:** One-to-one group name coverage; most entries use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x`; admin/member fields empty.
- **Dependencies:** Must remain name-synchronized with `/etc/group` for shadow tools consistency checks.
- **Integration role:** Lets `groupadd` test run in an environment where both public and shadow group databases exist.
- **Risks:** Inconsistent password marker conventions (`*` vs `x`) may be intentional but can obscure failure causes if parser/validator expectations change.
- **Study notes:** Empty admin/member columns indicate no delegated group admins or pre-seeded memberships in this fixture.

### [sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/config/etc/passwd)
- **Purpose:** Minimal user database fixture supporting group-related test execution.
- **Important symbols/config:** System/service users with expected UID:GID pairs; includes `nobody:65534:65534`; shells mostly `/bin/sh`, with non-login `/bin/false` for `Debian-exim`.
- **Dependencies:** Primary GIDs must exist in `/etc/group`; corresponding accounts should exist in `/etc/shadow`.
- **Integration role:** Provides a coherent NSS account context so `groupadd` tests run without account-resolution side effects.
- **Risks:** If GID mappings diverge from `/etc/group`, tests may fail for account consistency instead of target `groupadd` option handling.
- **Study notes:** Fixture intentionally omits many modern accounts, keeping focus on deterministic legacy/system identities.

### [sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/15_groupadd_invalid_-K_no_=/config/etc/shadow)
- **Purpose:** Password-shadow fixture paired with `/etc/passwd` for full account database realism.
- **Important symbols/config:** `root` has a legacy hash; most service accounts are locked with `*`; `Debian-exim` uses `!`; standard aging fields populated (`min 0`, `max 99999`, `warn 7`).
- **Dependencies:** Entry names must match `/etc/passwd` exactly for shadow lookups.
- **Integration role:** Ensures user-management tooling invoked during tests sees valid shadow metadata, preventing missing-file/pathological behavior.
- **Risks:** Presence of an actual root hash (even fixture-grade) can be sensitive if reused outside isolated tests; mixed lock markers (`*`/`!`) can affect edge-case auth semantics.
- **Study notes:** Uniform aging defaults suggest this file is a stable baseline fixture, not intended to test password policy variation.

