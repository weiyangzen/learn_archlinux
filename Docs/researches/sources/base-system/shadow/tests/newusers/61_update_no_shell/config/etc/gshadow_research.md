# Research: sources/base-system/shadow/tests/newusers/61_update_no_shell/config/etc/gshadow

Source group: `group-006828-1786dddab099`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/61_update_no_shell/config/etc/group`
- **Purpose**: Test fixture for Unix group database (`/etc/group`) used by `shadow` `newusers` test `61_update_no_shell`.
- **Important symbols/config**: Standard system groups plus `foo:x:65535:foo`; `nogroup` at `65534`; service groups like `crontab` (`101`) and `Debian-exim` (`102`).
- **Dependencies**: Must stay consistent with `passwd` GIDs and (normally) `gshadow` group names.
- **Integration role**: Supplies group resolution for account updates; `foo` group links to `foo` user primary/secondary semantics.
- **Risks**: `65535` is an edge GID; parsers with narrow integer assumptions can fail. `foo` exists here but not in `gshadow`, which may be intentional but is a consistency edge case.
- **Study notes**: Track whether test expects tolerant handling of group/gshadow mismatch and preservation of group membership fields.

### `sources/base-system/shadow/tests/newusers/61_update_no_shell/config/etc/gshadow`
- **Purpose**: Secure group shadow fixture (`/etc/gshadow`) for same test scenario.
- **Important symbols/config**: Most entries are `*` (no usable group password); `crontab` and `Debian-exim` use `x`; admin/member lists empty.
- **Dependencies**: Should map to group names in `/etc/group`; here it omits `foo` even though `foo` exists in `group`.
- **Integration role**: Exercises how `newusers`/related tools behave when shadow-group metadata is partial.
- **Risks**: Missing `foo` record may trigger warnings or conditional creation logic depending on tool behavior.
- **Study notes**: Compare expected output for whether missing gshadow entries are preserved, regenerated, or ignored.

### `sources/base-system/shadow/tests/newusers/61_update_no_shell/config/etc/passwd`
- **Purpose**: Account identity fixture (`/etc/passwd`) for update behavior testing.
- **Important symbols/config**: `foo:x:65535:65535:User Foo - Gecos Field::/bin/sh` (high UID/GID, empty home); `Debian-exim` has `/bin/false`; many system users use `/bin/sh`.
- **Dependencies**: Usernames must align with `shadow`; GIDs must resolve in `group`.
- **Integration role**: Core input for user-update path; test name suggests shell handling is under scrutiny (likely preserving shell when update data omits shell).
- **Risks**: Empty home field and UID/GID `65535` are parser/validation edge cases.
- **Study notes**: Verify field-count/colon parsing and whether shell values remain unchanged across update operations.

### `sources/base-system/shadow/tests/newusers/61_update_no_shell/config/etc/shadow`
- **Purpose**: Password/aging fixture (`/etc/shadow`) paired with passwd entries.
- **Important symbols/config**: `root` has empty password field; most system users `*`; `Debian-exim` is `!` (locked); `foo` has hash `eKzSSVkXDoVUM` and aging fields.
- **Dependencies**: Username parity with `/etc/passwd` is required.
- **Integration role**: Ensures account updates in this test do not unintentionally alter password lock/hash/aging data while processing user changes.
- **Risks**: Empty root password field is insecure in real systems (acceptable in fixture context); mixed lock markers (`*` vs `!`) can expose behavior differences in tooling.
- **Study notes**: Check whether expected results preserve lock/hash markers exactly and avoid touching aging fields during no-shell updates.

