# Research: sources/base-system/shadow/tests/usertools/01/23_usermod_add_groups/gshadow

Source group: `group-007302-86b70487c1d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/01/23_usermod_add_groups/group`
- **Purpose:** `/etc/group` fixture for a `usermod` test focused on supplementary group assignment (`add_groups` behavior).
- **Important symbols/configuration:** Standard `name:x:GID:members` records; `test1` appears as a member in `daemon`, `bin`, `src`, and `nogroup`; dedicated primary group `test1:x:1000:` exists with no explicit member list.
- **Dependencies:** Consumed with matching `passwd`, `shadow`, and `gshadow` fixtures; relies on shadow test harness parsing canonical group-file format.
- **Integration role:** Establishes group membership ground truth for verifying whether `usermod` preserves/adds supplementary groups correctly.
- **Risks:** Inconsistency risk if `group` and `gshadow` diverge; distro-flavored baseline groups may hide assumptions in portable testing; unusual membership (e.g., `nogroup`) can mask edge-case handling bugs.
- **Study notes:** Presence of `test1` both as primary group owner (GID 1000) and supplementary member elsewhere is key to testing `-G`/append semantics.

### `sources/base-system/shadow/tests/usertools/01/23_usermod_add_groups/gshadow`
- **Purpose:** `/etc/gshadow` companion fixture for secure group metadata aligned with the `group` file.
- **Important symbols/configuration:** Format `group:passwd:admins:members`; most entries use `*`; `test1` membership mirrors `group` (`daemon`, `bin`, `src`, `nogroup`); `test1:!::` indicates locked group password.
- **Dependencies:** Must stay synchronized with `group`; interpreted by shadow utilities when updating group membership.
- **Integration role:** Validates that `usermod` operations maintain coherent membership in both public and shadow group databases.
- **Risks:** Any membership mismatch vs `group` can cause false negatives/positives; mixed password markers (`*`, `x`, `!`) may exercise code paths unevenly across environments.
- **Study notes:** This file is often the stricter integrity check for membership updates because tooling may reject inconsistent group/gshadow states.

### `sources/base-system/shadow/tests/usertools/01/23_usermod_add_groups/passwd`
- **Purpose:** `/etc/passwd` fixture defining user identities, UIDs/GIDs, and shells for the test sandbox.
- **Important symbols/configuration:** `test1:x:1000:1000::/home/test1:/bin/sh`; system accounts and IDs are Debian-like; `Debian-exim` uses `/bin/false`; `nobody` present with 65534.
- **Dependencies:** Cross-referenced by `group` (primary GID ownership), `shadow` (password aging/lock), and test harness usermod invocation.
- **Integration role:** Supplies authoritative UID/GID mapping so group updates can be checked against primary vs supplementary membership behavior.
- **Risks:** Hard-coded IDs and distro-specific account set can reduce portability; if harness assumes exact account ordering, edits can break tests non-obviously.
- **Study notes:** `test1` primary GID 1000 aligns with `group` entry `test1:x:1000:`; supplementary groups should not be inferred from this file alone.

### `sources/base-system/shadow/tests/usertools/01/23_usermod_add_groups/shadow`
- **Purpose:** `/etc/shadow` fixture for password state and aging fields used alongside passwd/group fixtures.
- **Important symbols/configuration:** `test1:!:@TODAY@:0:99999:7:::` indicates locked password plus templated last-change date token `@TODAY@`; most system accounts have `*`; `Debian-exim:!`.
- **Dependencies:** Paired with `passwd` usernames; depends on test harness preprocessing to substitute `@TODAY@`.
- **Integration role:** Ensures account security metadata remains valid while group membership is manipulated by `usermod`.
- **Risks:** If `@TODAY@` substitution fails, tests become date-sensitive or invalid; legacy hash/aging values may behave differently under stricter PAM/shadow policy builds.
- **Study notes:** The date token shows this fixture is not purely static; reproducibility depends on deterministic template expansion before test execution.

