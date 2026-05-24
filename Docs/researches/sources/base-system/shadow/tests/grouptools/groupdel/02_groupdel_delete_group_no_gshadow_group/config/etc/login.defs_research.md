# Research: sources/base-system/shadow/tests/grouptools/groupdel/02_groupdel_delete_group_no_gshadow_group/config/etc/login.defs

Source group: `group-006122-ec008e803411`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Primary group database fixture for `groupdel` test case `02_groupdel_delete_group_no_gshadow_group`.
- **Important symbols/config**: Standard system groups plus `foo:x:1000:` at end; `foo` is the target condition trigger.
- **Dependencies**: Cross-checked by `groupdel` against `gshadow` and potentially `passwd` primary GIDs.
- **Integration role**: Establishes a group that exists in `/etc/group` but not in `/etc/gshadow`, testing deletion behavior under metadata inconsistency.
- **Risks**: If tooling assumes strict `group`/`gshadow` parity, behavior may differ by build options or distro patches.
- **Study notes**: Key anomaly is intentional: `foo` present only here.

### `config/etc/gshadow`
- **Purpose**: Shadow group database fixture paired with `group`.
- **Important symbols/config**: Contains many system groups; **does not contain `foo`**. `crontab`/`Debian-exim` use `x` instead of `*` as group password marker.
- **Dependencies**: Parsed by shadow-utils grouptools (`groupdel`, locking/update logic).
- **Integration role**: Simulates missing gshadow entry for an existing group, the core negative/edge condition for this test.
- **Risks**: Tools that auto-repair `gshadow` could mask intended failure/success path.
- **Study notes**: This file is the defining difference for the scenario name “no_gshadow_group”.

### `config/etc/login.defs`
- **Purpose**: Global shadow-utils/login policy config used as ambient environment in tests.
- **Important symbols/config**: `GID_MIN 100`, `GID_MAX 60000`, `USERGROUPS_ENAB yes`, plus common auth/login defaults.
- **Dependencies**: Read by multiple shadow tools; specific impact on `groupdel` here is mostly indirect.
- **Integration role**: Provides realistic baseline so test runs in near-system conditions rather than minimal synthetic config.
- **Risks**: Upstream default changes can subtly alter behavior of related tools and make tests brittle.
- **Study notes**: For this case, parity mismatch between `group` and `gshadow` matters more than `login.defs` knobs.

### `config/etc/passwd`
- **Purpose**: User account fixture for membership/primary-group safety checks during group deletion.
- **Important symbols/config**: Only system/service users; no account with primary GID `1000`.
- **Dependencies**: `groupdel` may refuse deletion if a group is primary for any user.
- **Integration role**: Removes the “group is someone’s primary GID” blocker so test isolates the missing-`gshadow` condition.
- **Risks**: If a user with GID `1000` were added, expected outcome could change.
- **Study notes**: Absence of `foo` user is intentional and important to isolate failure mode.

### `config/etc/shadow`
- **Purpose**: Password shadow fixture to keep account database coherent for test harness execution.
- **Important symbols/config**: Standard locked/system entries (`*`, `!`), one hashed root password.
- **Dependencies**: General shadow-utils/account parsing; not central to `groupdel` logic directly.
- **Integration role**: Completes realistic `/etc` set so utilities don’t fail early on missing core auth files.
- **Risks**: Low direct risk for this test; mostly fixture completeness/stability concern.
- **Study notes**: Included for environment fidelity, not as primary signal in this specific group deletion scenario.

