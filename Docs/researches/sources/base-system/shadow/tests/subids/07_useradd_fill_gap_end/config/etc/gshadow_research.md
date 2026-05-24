# Research: sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/config/etc/gshadow

Source group: `group-007003-ce6a92906ca5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/config/etc/group`
- **Purpose:** Static group database fixture for the `shadow` subids test case `07_useradd_fill_gap_end`.
- **Important symbols/config:** Standard `/etc/group` format `name:x:GID:members`; includes many low system GIDs plus `users:100`, `crontab:101`, `Debian-exim:102`, and `nogroup:65534`.
- **Dependencies:** Must stay consistent with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role:** Provides baseline group namespace before `useradd` runs in the test harness.
- **Risks:** Any GID/name mismatch with `passwd`/`gshadow` can cause test failures unrelated to subid allocation logic.
- **Study notes:** Group list has intentional gaps in numeric IDs; useful when validating that test behavior is about subids, not group-ID allocation.

## `sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/config/etc/gshadow`
- **Purpose:** Secure group metadata fixture paired with `group`.
- **Important symbols/config:** `/etc/gshadow` entries are `group:passwd:admins:members`; most are locked (`*`), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Name-level 1:1 alignment with `/etc/group` is required for normal shadow-utils behavior.
- **Integration role:** Ensures group-shadow consistency so `useradd` test focuses on subuid/subgid logic.
- **Risks:** Divergence from `group` (missing/extra names) can trigger parser or update-path errors.
- **Study notes:** No explicit group admins/members are pre-seeded; fixture is minimal and service-account-oriented.

## `sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/config/etc/passwd`
- **Purpose:** Baseline user account database fixture.
- **Important symbols/config:** `/etc/passwd` fields `user:x:UID:GID:gecos:home:shell`; includes root and typical Debian-style system/service accounts, plus `nobody` and `Debian-exim`.
- **Dependencies:** References GIDs defined in `group`; usernames must align with `/etc/shadow`.
- **Integration role:** Establishes existing account namespace before creating a new user in the test.
- **Risks:** UID/GID inconsistencies or missing shadow counterpart entries would confound subid-focused assertions.
- **Study notes:** No regular human users are present; this isolates test effects from preexisting non-system accounts.

## `sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/config/etc/shadow`
- **Purpose:** Password-aging/security fixture corresponding to `passwd`.
- **Important symbols/config:** Mostly locked passwords (`*`), `Debian-exim` disabled (`!`), and standard aging fields (`lastchg:min:max:warn` pattern).
- **Dependencies:** Must remain username-synchronized with `/etc/passwd`.
- **Integration role:** Lets `useradd` manipulate account state in a realistic shadow-enabled environment.
- **Risks:** Missing/misaligned shadow entries can cause account creation/update failures that mask subid behavior.
- **Study notes:** Root has empty hash in this fixture; acceptable for isolated test env but security-nonrepresentative.

## `sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/config/etc/subgid`
- **Purpose:** Core sub-group-ID allocation fixture for the test.
- **Important symbols/config:** Single entry `root:100000:599990001` (start + count range assignment).
- **Dependencies:** Consumed by shadow subid allocation code (`useradd` path); behavior also depends on allocator policy/defaults.
- **Integration role:** Seeds an existing large allocation so test can verify how the next allocation is chosen in a “fill gap/end” scenario.
- **Risks:** Off-by-one interpretation of `count` or range-end calculations is a common failure mode.
- **Study notes:** This file is the primary signal for expected `subgid` placement after new user creation.

## `sources/base-system/shadow/tests/subids/07_useradd_fill_gap_end/config/etc/subuid`
- **Purpose:** Core sub-user-ID allocation fixture, parallel to `subgid`.
- **Important symbols/config:** Single entry `root:100000:599990001`.
- **Dependencies:** Parsed by same subid allocator family used by `useradd`; expected behavior should mirror `subgid`.
- **Integration role:** Provides deterministic pre-state for verifying new `subuid` assignment position.
- **Risks:** If test expectations assume identical uid/gid subrange policies, any policy divergence would break assertions.
- **Study notes:** Compare post-test `subuid` and `subgid` outputs together to catch asymmetric allocator behavior.

