# Research: sources/base-system/shadow/tests/grouptools/gpasswd/64_gpasswd_usage-a-d/config/etc/gshadow

Source group: `group-005988-4f47b596cedd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/64_gpasswd_usage-a-d/config/etc/group`
- **Purpose**: Test fixture for `/etc/group` used by `gpasswd` usage test (`-a` add member, `-d` delete member).
- **Important symbols/config**:
  - Standard group format: `name:x:GID:members`.
  - Mostly empty member lists, so `gpasswd -a/-d` effects are easy to assert.
  - Includes key groups like `root`, `users`, `nogroup`, plus `crontab` and `Debian-exim`.
- **Dependencies**:
  - Must align with same group names in `gshadow`.
  - Usernames later added/removed should exist in `passwd` for realistic behavior.
- **Integration role**: Primary public group database that `gpasswd` edits; test likely checks text changes here and in `gshadow`.
- **Risks**:
  - If `group` and `gshadow` drift, behavior may differ from expected tool semantics.
  - Hardcoded legacy Debian-style IDs can make assumptions distro-specific.
- **Study notes**:
  - Good baseline for deterministic diffs because all member fields start empty.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/64_gpasswd_usage-a-d/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for `gpasswd` test.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - Most entries use `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`.
  - Admin/member fields are empty (`::`) across entries.
- **Dependencies**:
  - Name parity with `/etc/group` is required.
  - `gpasswd` updates here alongside `/etc/group`.
- **Integration role**: Verifies `gpasswd` dual-file update logic, not just public group file edits.
- **Risks**:
  - Mixed `*` vs `x` may be intentional edge coverage, but can confuse expectations if assertions assume uniform lock markers.
- **Study notes**:
  - Check whether the test explicitly validates `gshadow` member/admin fields after `-a/-d`.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/64_gpasswd_usage-a-d/config/etc/passwd`
- **Purpose**: User account fixture backing group membership operations.
- **Important symbols/config**:
  - Standard format: `user:x:UID:GID:gecos:home:shell`.
  - Contains only system/service users (`root`, `daemon`, `www-data`, `Debian-exim`, etc.) and `nobody`.
  - No regular interactive non-root user entries.
- **Dependencies**:
  - Username validity for `gpasswd -a/-d` should resolve against this file.
  - Must be consistent with `shadow` user list.
- **Integration role**: Source of account existence checks when assigning/removing group members.
- **Risks**:
  - Limited user variety may miss edge cases (duplicate names, disabled shells beyond current examples, normal users).
- **Study notes**:
  - Useful to identify which account names are legal test inputs for membership changes.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/64_gpasswd_usage-a-d/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture paired with `passwd` in isolated test environment.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-style hash (`$1$...`); most system users are locked with `*`; `Debian-exim` uses `!`.
  - Aging fields are mostly uniform (`0:99999:7` policy style).
- **Dependencies**:
  - Username parity with `/etc/passwd`.
  - Not directly edited by `gpasswd`, but needed for complete NSS-style account dataset in test harness.
- **Integration role**: Provides coherent account backend so grouptool tests run in a realistic chroot-style config tree.
- **Risks**:
  - Legacy hash format and very old day counts can be misleading if reused outside tests.
- **Study notes**:
  - For `gpasswd -a/-d` specifically, this file is mostly environmental scaffolding rather than the assertion target.

