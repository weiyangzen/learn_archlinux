# Research: sources/base-system/shadow/tests/failures/usermod/11_usermod-f_no_shadow_entry_time_0/config/etc/gshadow

Source group: `group-005625-a6173cb60920`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/usermod/11_usermod-f_no_shadow_entry_time_0/config/etc/group`
- **Purpose**: Group database fixture for a negative `usermod` test case (`-f` with a missing shadow user entry).
- **Important symbols/config**: Standard system groups plus `foo:x:1000:`; `users:x:100:foo`; multiple supplemental memberships for `foo` (`adm`, `lp`, `fax`, `floppy`).
- **Dependencies**: Must align with `gshadow` by group name/GID/member lists; consumed with `passwd` primary GIDs.
- **Integration role**: Provides baseline `/etc/group` state for test harness before invoking `usermod`.
- **Risks/oddities**: Membership inconsistencies vs `gshadow` (for example `tty` has no `foo` here, but `gshadow` does; `users` has `foo` here, but `gshadow` does not), which can affect expected failure mode if tools reconcile both files.
- **Study notes**: Confirm whether the test expects strict group/gshadow consistency or only focuses on shadow-user absence handling.

### `sources/base-system/shadow/tests/failures/usermod/11_usermod-f_no_shadow_entry_time_0/config/etc/gshadow`
- **Purpose**: Secure group-shadow fixture paired with `/etc/group`.
- **Important symbols/config**: Group password/admin/member fields mostly `*::`; includes explicit member entries (for example `tty:*::foo`, `fax:*:foo:foo`, `cdrom:*:foo:foo`); has `foo:*::`.
- **Dependencies**: Must correspond to `/etc/group` group set; parsed by shadow tools when modifying account/group metadata.
- **Integration role**: Ensures test exercises behavior with realistic `gshadow` present while user shadow entry is missing.
- **Risks/oddities**: Divergent memberships from `/etc/group` may introduce secondary validation or merge behavior unrelated to `usermod -f` target path.
- **Study notes**: Track whether failure output mentions `gshadow` synchronization or only `/etc/shadow` user lookup failure.

### `sources/base-system/shadow/tests/failures/usermod/11_usermod-f_no_shadow_entry_time_0/config/etc/passwd`
- **Purpose**: Account database fixture containing target user `foo`.
- **Important symbols/config**: `foo:blahblahblah:1000:1000::/home/foo:/bin/false`; primary GID `1000` matches `group` entry `foo:x:1000:`.
- **Dependencies**: Should normally pair with `/etc/shadow` when password field is `x`; here it is non-`x` and user `foo` is absent from shadow.
- **Integration role**: Makes `foo` resolvable in passwd while creating mismatch for shadow-dependent operations like `usermod -f`.
- **Risks/oddities**: `foo` password field is literal (`blahblahblah`) instead of `x`; could alter code paths between shadow and non-shadow auth handling.
- **Study notes**: Verify whether the testcase is specifically about “no shadow entry” only, or combined with legacy/non-shadow passwd field handling.

### `sources/base-system/shadow/tests/failures/usermod/11_usermod-f_no_shadow_entry_time_0/config/etc/shadow`
- **Purpose**: Shadow password-aging fixture intentionally missing `foo`.
- **Important symbols/config**: Standard entries for system users; `Debian-exim:!` locked; date/aging fields present (`lastchg`, `min`, `max`, `warn`).
- **Dependencies**: Expected to mirror `/etc/passwd` user list in shadow-enabled setups; consumed directly by `usermod -f` for inactive-password aging updates.
- **Integration role**: Core failure trigger: target user exists in `passwd` but has no shadow record, so updating inactivity (`-f`) should fail or follow defined fallback behavior.
- **Risks/oddities**: Missing shadow entry can produce hard failure, undefined fallback, or auto-create behavior depending on build/config; test stability depends on exact expected semantics.
- **Study notes**: Key assertion target is likely error handling when shadow lookup fails during inactivity-field update (the “time_0” suffix suggests expectation around zero/inactive value handling).

