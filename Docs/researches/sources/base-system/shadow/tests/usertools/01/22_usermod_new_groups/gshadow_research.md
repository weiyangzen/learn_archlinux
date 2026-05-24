# Research: sources/base-system/shadow/tests/usertools/01/22_usermod_new_groups/gshadow

Source group: `group-007301-e5642a1eff11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/01/22_usermod_new_groups/group`
- **Purpose:** Baseline `/etc/group` fixture for a `usermod` test focused on assigning **new supplementary groups**.
- **Important symbols/config:**
  - `test1:x:1000:` defines the primary group for user `test1`.
  - `daemon`, `src`, and `nogroup` include `test1` as an existing supplementary member.
  - Standard system groups are present to mimic realistic state.
- **Dependencies:** Must stay aligned with `gshadow` group names/member lists and with `passwd` (`test1` uid/gid 1000).
- **Integration role:** Input state consumed by test harness before running `usermod`; expected outputs are compared against this baseline.
- **Risks:** Any mismatch with `gshadow` can cause false failures; distro-specific group set assumptions can make tests brittle.
- **Study notes:** Track whether `usermod` appends/replaces supplementary groups and whether pre-existing memberships (`daemon/src/nogroup`) are preserved or removed per flags.

### FILE: `sources/base-system/shadow/tests/usertools/01/22_usermod_new_groups/gshadow`
- **Purpose:** Secure-group companion fixture for `group`, used to validate synchronized updates.
- **Important symbols/config:**
  - Most entries use `*` (no usable group password).
  - `crontab` and `Debian-exim` use `x`.
  - `test1:!::` indicates group password locked for group `test1`.
  - Membership for `daemon/src/nogroup` includes `test1`, matching `group`.
- **Dependencies:** Must mirror `group` membership and group name set exactly.
- **Integration role:** Verifies `usermod`/shadow tools update both public and shadow group databases consistently.
- **Risks:** Divergence from `group` fixture creates inconsistent ground truth and confusing test outcomes.
- **Study notes:** After mutation, compare both files for identical member list semantics, not just one database.

### FILE: `sources/base-system/shadow/tests/usertools/01/22_usermod_new_groups/passwd`
- **Purpose:** Baseline `/etc/passwd` fixture defining accounts for the test scenario.
- **Important symbols/config:**
  - `test1:x:1000:1000::/home/test1:/bin/sh` is the target account.
  - System/service users are included to resemble a normal host account table.
- **Dependencies:** `test1` gid (`1000`) must match group `test1` in `group`; username must match `shadow`.
- **Integration role:** Supplies identity metadata while `usermod` changes group associations.
- **Risks:** If uid/gid/name drift from other fixtures, `usermod` behavior or parser checks may fail early.
- **Study notes:** For a groups-focused case, `passwd` is mostly control data; ensure only expected fields stay unchanged.

### FILE: `sources/base-system/shadow/tests/usertools/01/22_usermod_new_groups/shadow`
- **Purpose:** Baseline `/etc/shadow` fixture for account password-aging state during the `usermod` test.
- **Important symbols/config:**
  - `test1:!:@TODAY@:0:99999:7:::` has locked password (`!`) and a templated last-change day (`@TODAY@`).
  - `root` has a hash; many service accounts use `*` or `!`.
- **Dependencies:** Username set must match `passwd`; `@TODAY@` requires test-time substitution by harness.
- **Integration role:** Confirms non-group account security metadata remains coherent while group updates occur.
- **Risks:** If `@TODAY@` is not replaced deterministically, tests become time-dependent/flaky.
- **Study notes:** Validate that group-modification paths do not unintentionally alter shadow aging fields for `test1`.

