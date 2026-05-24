# Research: sources/base-system/shadow/tests/subids/10_useradd_no_more_subuids_end/config/etc/gshadow

Source group: `group-007015-cae320a39951`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database fixture for a `shadow` subid/useradd test environment.
- **Important symbols/configuration:** Standard system groups (`root` GID 0 through service groups), plus `users` (100), `nogroup` (65534), `crontab` (101), `Debian-exim` (102). Member lists are empty.
- **Dependencies & integration role:** Must stay consistent with [`passwd`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/10_useradd_no_more_subuids_end/config/etc/passwd) primary GIDs and [`gshadow`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/10_useradd_no_more_subuids_end/config/etc/gshadow) group names.
- **Risks:** Any name/GID mismatch vs `passwd`/`gshadow` can make `useradd` tests fail for reasons unrelated to subuid/subgid exhaustion.
- **Study notes:** Treat this file as structural scaffolding; subid behavior is not driven here directly.

### `config/etc/gshadow`
- **Purpose:** Shadowed group metadata companion to `group`.
- **Important symbols/configuration:** Most entries use `*` (locked/no usable group password); `crontab` and `Debian-exim` use `x`. No admins/members listed.
- **Dependencies & integration role:** Group names must mirror [`group`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/10_useradd_no_more_subuids_end/config/etc/group) 1:1 for parser/consistency checks in shadow tools.
- **Risks:** Divergence from `group` can trigger validation or lookup errors that mask the intended subid edge-case.
- **Study notes:** Password markers are mostly inert for this scenario; consistency is the key property.

### `config/etc/passwd`
- **Purpose:** Account database fixture with only system/service users.
- **Important symbols/configuration:** No normal human user present; includes `root`, classic daemon accounts, `nobody` (65534), and `Debian-exim` with `/bin/false`.
- **Dependencies & integration role:** Usernames must align with [`shadow`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/10_useradd_no_more_subuids_end/config/etc/shadow); primary GIDs must exist in [`group`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/10_useradd_no_more_subuids_end/config/etc/group). Serves as pre-state before `useradd` in the test.
- **Risks:** Missing/misaligned account records can cause `useradd` path failures unrelated to subid allocation.
- **Study notes:** Useful to confirm UID/GID namespace is intentionally minimal before the test-created user.

### `config/etc/shadow`
- **Purpose:** Password/aging metadata fixture for accounts in `passwd`.
- **Important symbols/configuration:** `root` has empty password field; most others are `*` (locked), `Debian-exim` is `!` (disabled). Aging fields are populated with legacy-style day counts.
- **Dependencies & integration role:** Username set must match [`passwd`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/10_useradd_no_more_subuids_end/config/etc/passwd). Needed so account-management tools operate on a complete auth dataset.
- **Risks:** Security posture is intentionally test-like (e.g., empty root hash); not production-safe. Inconsistencies with `passwd` would destabilize test setup.
- **Study notes:** For this work item, lock-state semantics are secondary; file completeness/consistency is primary.

### `config/etc/subgid`
- **Purpose:** Subordinate GID allocation state used by `useradd` subid logic.
- **Important symbols/configuration:** Single mapping: `root:100000:599990001`.
- **Dependencies & integration role:** Interpreted together with [`subuid`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/subids/10_useradd_no_more_subuids_end/config/etc/subuid) by shadow subid allocator. This is a key edge-condition input.
- **Risks:** Off-by-one or range-limit interpretation differences across versions can change expected failure/success at boundary.
- **Study notes:** Compare with test expectation for “no more subuids/subgids at end” to confirm whether exhaustion is intentional and symmetric.

### `config/etc/subuid`
- **Purpose:** Subordinate UID allocation state for the same boundary test.
- **Important symbols/configuration:** Single mapping: `root:100000:599990002` (one larger count than `subgid`).
- **Dependencies & integration role:** Core driver for the `useradd` failure-path/limit test; consumed by subid allocation code alongside `subgid`.
- **Risks:** Tiny count delta vs `subgid` may intentionally probe asymmetric handling; if parser or allocator behavior changes, test may become flaky.
- **Study notes:** This file is the most likely direct trigger for the “no more subuids end” scenario; review corresponding test assertions for exact boundary math.

