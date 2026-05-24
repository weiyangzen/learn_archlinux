# Research: sources/base-system/shadow/tests/grouptools/gpasswd/40_gpasswd_remove_user_from_group-no_gshadow_file/config/etc/gshadow

Source group: `group-005895-739630e49056`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/40_gpasswd_remove_user_from_group-no_gshadow_file/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `gpasswd` test case focused on removing a user from a group.
- **Important symbols/config**:
  - `users:x:100:foo` is the key target state: user `foo` is a supplementary member of `users`.
  - `foo:x:1000:` defines `foo`’s primary group (GID 1000), separate from `users`.
  - Standard system groups are present to look like a realistic host file.
- **Dependencies**:
  - Coupled with `/etc/passwd` for user existence (`foo`).
  - Potentially coupled with `/etc/gshadow` if `gpasswd` sync behavior is enabled.
- **Integration role**: Primary assertion surface for this test; successful removal should update `users` membership here.
- **Risks**:
  - Group/gshadow divergence can create ambiguous expected behavior.
  - Realistic but large fixture can hide the one line that matters (`users`).
- **Study notes**:
  - Track only delta on `users` line before/after operation.
  - Confirm whether test expects preserving all unrelated groups byte-for-byte.

### `sources/base-system/shadow/tests/grouptools/gpasswd/40_gpasswd_remove_user_from_group-no_gshadow_file/config/etc/gshadow`

- **Purpose**: Shadow-group fixture for the same scenario.
- **Important symbols/config**:
  - Contains many groups, but **no `users` entry**.
  - `foo:*::` exists as a group entry.
  - Mixed password markers (`*`, `x`) across entries.
- **Dependencies**:
  - Mirrors `/etc/group` namespace partially; consistency with group file matters for `gpasswd`.
- **Integration role**:
  - Provides the “gshadow-side” state used by test harness.
  - Filename says `no_gshadow_file`; this fixture may be removed/ignored by harness at runtime, or only used for setup variants.
- **Risks**:
  - Missing `users` in gshadow is a key edge case and may trigger fallback logic.
  - If harness truly removes gshadow file, this content may be intentionally non-authoritative.
- **Study notes**:
  - Verify test driver behavior: absent file vs present-but-missing-entry are different paths.
  - Watch for whether `gpasswd` regenerates or ignores gshadow content.

### `sources/base-system/shadow/tests/grouptools/gpasswd/40_gpasswd_remove_user_from_group-no_gshadow_file/config/etc/passwd`

- **Purpose**: User database fixture ensuring account lookup context for `gpasswd`.
- **Important symbols/config**:
  - `foo:x:1000:1000:::/bin/false` defines target user.
  - System/service accounts align with many system groups.
- **Dependencies**:
  - Cross-references `/etc/group` (`foo` is supplementary in `users`).
  - Password status lives in `/etc/shadow`.
- **Integration role**: Enables validation that `foo` is a valid user during membership removal.
- **Risks**:
  - Minimal gecos/home for `foo` is fine for tests but nonstandard.
  - If NSS behavior differs from file-only assumptions, lookup edge cases can appear.
- **Study notes**:
  - Primary check is user existence, not login capability (`/bin/false` is intentional and irrelevant to group edit).

### `sources/base-system/shadow/tests/grouptools/gpasswd/40_gpasswd_remove_user_from_group-no_gshadow_file/config/etc/shadow`

- **Purpose**: Password-shadow fixture complementing `/etc/passwd`.
- **Important symbols/config**:
  - `foo:!:` and `Debian-exim:!:` indicate locked passwords.
  - Most system accounts have `*` (non-login/service-style).
- **Dependencies**:
  - Must remain synchronized with `/etc/passwd` usernames.
- **Integration role**: Mostly environmental completeness; not the direct mutation target for this gpasswd test.
- **Risks**:
  - Legacy hash/aging values can be parser-sensitive across implementations.
  - Unrelated shadow drift can fail setup even though group logic is correct.
- **Study notes**:
  - Treat as support fixture; failures here likely indicate setup/parser issues, not membership-removal logic.

