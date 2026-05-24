# Research: sources/base-system/shadow/tests/grouptools/groupmod/02_groupmod_change_gid_change_primary_group/config/etc/login.defs

Source group: `group-006166-7eaaf8b28cbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `groupmod` test case named `change_gid_change_primary_group`.
- **Important symbols/configuration:** Standard system groups plus `foo:x:1000:`. Field format is `name:passwd:gid:members`.
- **Dependencies:** Numeric GIDs here must align with primary GIDs in `passwd`; group names should align with `gshadow`.
- **Integration role:** This is the authoritative group/GID mapping the test mutates (likely changing `foo`’s GID).
- **Risks:** If `groupmod` updates only this file and not related identity files, identity consistency breaks.
- **Study notes:** `foo` currently has GID `1000`, which is also used as user `foo`’s primary GID in `passwd`; this is the key precondition for the scenario.

### FILE: `config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for `/etc/group`.
- **Important symbols/configuration:** Entries mirror group names; mostly `*` (no usable group password), with `crontab:x::` and `Debian-exim:x::`.
- **Dependencies:** Must stay name-synchronized with `/etc/group`; tools may rewrite both files together.
- **Integration role:** Validates that `groupmod` operations preserve group shadow structure while changing group metadata.
- **Risks:** Name drift between `group` and `gshadow` can break group administration behavior.
- **Study notes:** `foo:*::` exists, so `foo` group is represented in both files before mutation.

### FILE: `config/etc/login.defs`
- **Purpose:** Global shadow/login defaults fixture used by account/group tools in test environment.
- **Important symbols/configuration:** `GID_MIN 100`, `GID_MAX 60000`, `UID_MIN 1000`, `UID_MAX 60000`, `USERGROUPS_ENAB yes`; many PAM-obsoleted options retained as comments.
- **Dependencies:** Parsed by shadow utilities; values constrain automatic ID allocation and some default behaviors.
- **Integration role:** Provides stable policy context so test behavior is deterministic and not host-dependent.
- **Risks:** If test expects explicit GID changes, allocator bounds are mostly irrelevant; but mis-set limits can affect tests that auto-pick IDs.
- **Study notes:** This file is mostly environmental scaffolding; the critical case logic likely lives in direct file updates to `group`/`passwd`.

### FILE: `config/etc/passwd`
- **Purpose:** User database fixture showing primary-group relationships.
- **Important symbols/configuration:** `foo:x:1000:1000:::/bin/false` (UID 1000, primary GID 1000). Field format `name:passwd:uid:gid:gecos:home:shell`.
- **Dependencies:** Usernames must align with `shadow`; primary GID values must map to a valid group in `group`.
- **Integration role:** Verifies whether changing a group GID propagates to users whose primary GID references it.
- **Risks:** If primary GID references are not updated after group GID change, users can end up mapped to wrong/nonexistent group IDs.
- **Study notes:** Directory name indicates this file is a key assertion target after `groupmod`.

### FILE: `config/etc/shadow`
- **Purpose:** Password-aging/authentication shadow fixture for users in `passwd`.
- **Important symbols/configuration:** Root has a hash; service users mostly `*`; `Debian-exim` and `foo` are `!` (locked). Standard aging fields are populated.
- **Dependencies:** Username set must match `passwd` exactly.
- **Integration role:** Completes realistic `/etc` account state for tool execution, even though group-GID logic is not centered here.
- **Risks:** Username mismatch with `passwd` would invalidate account-tool operations in tests.
- **Study notes:** `foo` exists and is locked, indicating this scenario focuses on identity metadata consistency, not login capability.

