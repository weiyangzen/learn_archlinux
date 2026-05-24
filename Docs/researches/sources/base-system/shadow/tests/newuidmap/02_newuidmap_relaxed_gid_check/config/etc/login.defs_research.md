# Research: sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/config/etc/login.defs

Source group: `group-006596-910e86e0cec4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/config/etc/group`
- **Purpose:** Test fixture group database for the `newuidmap` relaxed GID-check scenario.
- **Important symbols/configuration:** Defines `foo:x:1000:` as a normal user group and multiple supplementary memberships for `foo` (`adm`, `lp`, `fax`, `floppy`, `users`, `bar`), plus standard system groups.
- **Dependencies:** Must stay consistent with [`/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/config/etc/passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/config/etc/passwd) and `login.defs` behavior.
- **Integration role:** Provides the supplementary-group topology that the test likely uses when `newuidmap` decides whether subid-backed mappings are allowed via auxiliary groups.
- **Risks:** If `foo` memberships are changed, test intent can silently drift (false pass/fail on relaxed checks).
- **Study notes:** The presence of `bar:x:1001:foo` without a matching `bar` user strongly suggests group-only membership is intentional test coverage.

## FILE: `sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/config/etc/login.defs`
- **Purpose:** Shadow/login policy fixture controlling how subid/group logic is interpreted in this test environment.
- **Important symbols/configuration:** `GRANT_AUX_GROUP_SUBIDS yes` is the key toggle for this scenario; `UID_MIN/GID_MIN 1000`, `USERGROUPS_ENAB yes`, and other defaults mostly provide realistic baseline system behavior.
- **Dependencies:** Parsed by shadow utilities and subid-related tooling; interacts with [`subuid`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/config/etc/subuid), [`subgid`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/config/etc/subgid), and group membership data.
- **Integration role:** Enables the “auxiliary group can grant subids” path that this test directory name (`relaxed_gid_check`) indicates.
- **Risks:** This setting broadens who may be considered eligible for subordinate IDs; tests may pass under relaxed policy while failing in stricter deployments.
- **Study notes:** Most other keys are noise for this specific test; prioritize tracing where `GRANT_AUX_GROUP_SUBIDS` is consumed in `newuidmap`/libsubid code.

## FILE: `sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/config/etc/passwd`
- **Purpose:** Minimal user database fixture with a real non-root actor account (`foo`) for mapping checks.
- **Important symbols/configuration:** `foo:x:1000:1000::/home/foo:/bin/sh`; standard system/service accounts included for realism.
- **Dependencies:** Must align with [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/config/etc/group) entry `foo:x:1000:` and subordinate ID grants in `subuid/subgid`.
- **Integration role:** Supplies UID/GID identity for the principal user under test when invoking `newuidmap`.
- **Risks:** Altering `foo` UID/GID or removing account breaks assumptions used by subordinate ID lookup and group cross-references.
- **Study notes:** No `bar` user exists, reinforcing that some checks are about group membership records rather than full user accounts.

## FILE: `sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/config/etc/subgid`
- **Purpose:** Fixture subordinate GID allocation table.
- **Important symbols/configuration:** `foo:1000000:1000` grants `foo` 1000 subordinate GIDs starting at 1,000,000.
- **Dependencies:** Consumed with account/group resolution and policy from `login.defs`.
- **Integration role:** Defines the concrete range that `newuidmap`-adjacent validation can accept for GID mappings in user namespaces.
- **Risks:** Off-by-one/range edits can produce confusing mapping failures unrelated to relaxed-group policy.
- **Study notes:** Mirror shape with `subuid` suggests the test wants symmetric UID/GID subordinate space.

## FILE: `sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/config/etc/subuid`
- **Purpose:** Fixture subordinate UID allocation table.
- **Important symbols/configuration:** `foo:1000000:1000` grants `foo` 1000 subordinate UIDs starting at 1,000,000.
- **Dependencies:** Used with passwd identity (`foo`) and shadow/newuidmap subid validation logic.
- **Integration role:** Supplies valid UID mapping window paired with `subgid` for namespace map operations.
- **Risks:** If this diverges from expected test values, failures may look like GID-policy issues when root cause is UID authorization mismatch.
- **Study notes:** Keeping `subuid` and `subgid` parallel helps isolate the specific variable under test (`relaxed_gid_check`).

