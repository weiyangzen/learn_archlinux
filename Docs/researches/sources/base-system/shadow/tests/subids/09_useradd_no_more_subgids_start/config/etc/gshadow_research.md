# Research: sources/base-system/shadow/tests/subids/09_useradd_no_more_subgids_start/config/etc/gshadow

Source group: `group-007011-54c89e3f5293`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database fixture for this `shadow` subids test case.
- **Important symbols/config:** Standard system groups with fixed GIDs (`root:0`, `users:100`, `nogroup:65534`, `crontab:101`, `Debian-exim:102`); all member lists are empty.
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Provides deterministic `/etc/group` state before `useradd` runs in `09_useradd_no_more_subgids_start`.
- **Risks:** Any UID/GID mismatch with `passwd`/`gshadow` can invalidate test behavior; distro-specific entries may reduce portability.
- **Study notes:** This file itself does not define subid behavior, but it stabilizes identity/group context around the subid allocation test.

### `config/etc/gshadow`
- **Purpose:** Shadowed group credential/admin fixture corresponding to `group`.
- **Important symbols/config:** Most entries use `*` (locked/disabled group password field); `crontab` and `Debian-exim` use `x`; no administrators or members listed.
- **Dependencies:** Name-for-name alignment with `/etc/group` is required.
- **Integration role:** Ensures group-shadow tooling sees a coherent group state while exercising `useradd` subgid allocation failure path.
- **Risks:** Divergence from `/etc/group` can trigger unrelated validation errors and mask subid-specific test intent.
- **Study notes:** Sparse admin/member fields suggest this test isolates account/subid logic rather than group membership mechanics.

### `config/etc/passwd`
- **Purpose:** Baseline account database fixture.
- **Important symbols/config:** System/service users only plus `root`; fixed UID/GID mappings; mostly non-login shells (`/bin/sh`, `Debian-exim` uses `/bin/false`), `root` uses `/bin/bash`.
- **Dependencies:** Primary GIDs must exist in `group`; password state lives in `shadow`.
- **Integration role:** Defines existing user namespace before `useradd` allocates IDs/subids.
- **Risks:** UID/GID collisions or shell/home anomalies could affect side effects of account creation tests.
- **Study notes:** No preexisting normal user account is present, helping isolate behavior of creating a new user under constrained subgid conditions.

### `config/etc/shadow`
- **Purpose:** Password/aging fixture corresponding to `passwd`.
- **Important symbols/config:** `root` has empty password field; most others `*`; `Debian-exim` is `!`; shared aging parameters (`0:99999:7`) with fixed last-change values (`12977`, `12991`).
- **Dependencies:** Must match usernames in `passwd`.
- **Integration role:** Keeps authentication metadata coherent so failures/successes are attributable to subid allocation, not password DB issues.
- **Risks:** Empty root password would be high-risk outside tests; malformed aging fields can cause parser/auth tool failures.
- **Study notes:** Uniform aging values indicate this is synthetic fixture data focused on structural validity, not auth policy testing.

### `config/etc/subgid`
- **Purpose:** Subordinate GID allocation state fixture.
- **Important symbols/config:** Single entry `root:109999:600100000` reserves a very large contiguous subgid range for `root`.
- **Dependencies:** Consumed by `useradd`/subid allocation logic (and likely `login.defs` defaults elsewhere in test inputs).
- **Integration role:** Core to this test’s “no more subgids start” scenario by preoccupying allocation space from a low start point.
- **Risks:** Very large counts may expose integer/boundary assumptions; behavior depends on allocator policy not shown in this snippet.
- **Study notes:** The test name strongly suggests this entry is intentionally crafted to force subgid start/allocation failure for new users.

### `config/etc/subuid`
- **Purpose:** Subordinate UID allocation state fixture.
- **Important symbols/config:** Single entry `root:110000:600100000` mirrors the subgid pressure pattern for UIDs.
- **Dependencies:** Read by subid-aware account tools during user creation.
- **Integration role:** Complements `subgid` so UID/GID subordinate space conditions are both controlled during the test run.
- **Risks:** Huge range may trigger boundary/overflow edge cases depending on platform integer widths.
- **Study notes:** Combined with `subgid`, this likely enforces an exhausted-or-blocked initial allocation window, isolating allocator edge behavior.

