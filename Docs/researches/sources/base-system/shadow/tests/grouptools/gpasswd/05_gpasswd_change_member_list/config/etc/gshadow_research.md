# Research: sources/base-system/shadow/tests/grouptools/gpasswd/05_gpasswd_change_member_list/config/etc/gshadow

Source group: `group-005763-8db42e4f5a51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/05_gpasswd_change_member_list/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the `gpasswd` member-list change test case.
- **Important configuration:** Standard system groups plus `users:x:100:foo,bin` (primary target for membership mutation) and `foo:x:1000:` (group matching user `foo`).
- **Dependencies:** Usernames in member lists (`foo`, `bin`) must exist in `passwd`; group names/GIDs should align with `gshadow`.
- **Integration role:** `gpasswd` is expected to rewrite this file when adding/removing members; test assertions likely compare pre/post member fields.
- **Risks:** Any mismatch with `gshadow` after update indicates partial write logic; broad system-like entries increase realism but can hide minimal failure signals.
- **Study notes:** `users` group is the key test vector; `bin` is both a user and a group name, useful for ambiguity handling checks.

### `sources/base-system/shadow/tests/grouptools/gpasswd/05_gpasswd_change_member_list/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture to validate secure group metadata updates alongside `/etc/group`.
- **Important configuration:** Most entries are `*`-locked; `users:*::foo,bin` mirrors the member list in `group`; `crontab:x::` and `Debian-exim:x::` introduce non-`*` password marker variation.
- **Dependencies:** Must stay synchronized with `/etc/group` for member lists and group presence.
- **Integration role:** `gpasswd` should update member/admin fields here in lockstep with `/etc/group`.
- **Risks:** Divergence from `/etc/group` can create inconsistent authorization behavior; differing password markers may expose branch-specific parser behavior.
- **Study notes:** For this test, member-list parity between `group` and `gshadow` is the most critical invariant.

### `sources/base-system/shadow/tests/grouptools/gpasswd/05_gpasswd_change_member_list/config/etc/passwd`
- **Purpose:** User account fixture providing identity records referenced by group membership operations.
- **Important configuration:** Includes `bin` user (`uid/gid 2`) and `foo` user (`uid/gid 1000`, shell `/bin/false`), both referenced by group fixtures; many standard system users present.
- **Dependencies:** Names referenced in `group`/`gshadow` member lists should exist here to keep membership operations valid.
- **Integration role:** Supplies canonical user namespace for `gpasswd` resolution/validation during member changes.
- **Risks:** If a listed member is absent here, behavior may differ by tool/path (reject vs tolerate stale member name); disabled shells are irrelevant to membership but can affect broader test reuse.
- **Study notes:** `foo` has matching private group (`foo:1000`) and is additionally in `users`, useful for testing supplementary-group edits.

### `sources/base-system/shadow/tests/grouptools/gpasswd/05_gpasswd_change_member_list/config/etc/shadow`
- **Purpose:** Password-aging/authentication fixture paired with `passwd`, mainly to satisfy full account database presence in the test environment.
- **Important configuration:** `root` has a fixed hash; most system accounts are `*`-locked; `Debian-exim` and `foo` are `!`-locked.
- **Dependencies:** Username set must match `passwd` entries.
- **Integration role:** Not the primary target of `gpasswd` member-list changes, but required for coherent NSS/account state in integration-style tests.
- **Risks:** Static root hash is sensitive fixture data and should remain test-only; lock-marker differences (`*` vs `!`) may affect unrelated auth-path tests if reused.
- **Study notes:** This file is mostly contextual scaffolding for this case; expected `gpasswd` effects are on `group`/`gshadow`, not `shadow`.

