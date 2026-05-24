# Research: sources/base-system/shadow/tests/failures/groupadd/01_groupadd_gshadow_rename_failure/config/etc/login.defs

Source group: `group-005257-fd5a86e565a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the `groupadd` failure scenario; provides existing group namespace and GID occupancy.
- **Important symbols/config:** Classic `name:x:GID:members` format; system groups mostly `0–102`, `users` at `100`, `nogroup` at `65534`.
- **Dependencies:** Must stay aligned with [`config/etc/gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/groupadd/01_groupadd_gshadow_rename_failure/config/etc/gshadow ) and with primary GIDs referenced in [`config/etc/passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/groupadd/01_groupadd_gshadow_rename_failure/config/etc/passwd ).
- **Integration role:** `groupadd` reads this file, picks a free GID (guided by `login.defs`), and writes updates atomically in tandem with `gshadow`.
- **Risks:** Any mismatch with `gshadow` or duplicate GIDs can shift test behavior away from the intended rename-failure path.
- **Study notes:** No supplemental members are set; this keeps parsing/simple diff behavior deterministic for failure assertions.

### `config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `/etc/group` for testing `groupadd` dual-file update behavior.
- **Important symbols/config:** `name:passwd:admins:members`; mostly `*` (locked/no group password), with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** One-to-one name alignment with [`config/etc/group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/groupadd/01_groupadd_gshadow_rename_failure/config/etc/group ) is critical.
- **Integration role:** In this test family, failure around `gshadow` rename should exercise rollback/error handling when `group` and `gshadow` cannot be updated consistently.
- **Risks:** If file ordering/content diverges from `group`, results may reflect consistency-check failures rather than rename-failure handling.
- **Study notes:** Admin/member fields are empty across entries, minimizing unrelated semantics.

### `config/etc/login.defs`
- **Purpose:** Global policy fixture consumed by shadow tools; provides allocation/logging defaults used by `groupadd` and related utilities.
- **Important symbols/config:** `GID_MIN 100`, `GID_MAX 60000` are the key knobs for `groupadd`; also includes standard Debian-style defaults (`UID_MIN 1000`, `USERGROUPS_ENAB yes`, `PASS_*`, `ENV_*`).
- **Dependencies:** Parsed by shadow utilities at runtime; interacts with current GID occupancy in [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/groupadd/01_groupadd_gshadow_rename_failure/config/etc/group ).
- **Integration role:** Constrains candidate GID selection so test outcomes are reproducible.
- **Risks:** Changing `GID_MIN/MAX` or introducing malformed directives can alter code paths and hide/expose different failures.
- **Study notes:** Most content is generic baseline commentary; for this case, focus analysis on group/GID-related directives.

### `config/etc/passwd`
- **Purpose:** Account database fixture providing a coherent user set for the test environment.
- **Important symbols/config:** `name:x:UID:GID:gecos:home:shell`; includes system users and service accounts (`www-data`, `Debian-exim`, `nobody`).
- **Dependencies:** Primary GIDs should map to entries in [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/groupadd/01_groupadd_gshadow_rename_failure/config/etc/group ); password state delegated to [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/groupadd/01_groupadd_gshadow_rename_failure/config/etc/shadow ).
- **Integration role:** Not the direct target of `groupadd`, but needed for realistic NSS-style fixture completeness and cross-file consistency.
- **Risks:** GID mismatches or malformed passwd rows can create unrelated failures in account/group validation paths.
- **Study notes:** Minimal set appears intentionally legacy/system-oriented to reduce noise during group-focused failure testing.

### `config/etc/shadow`
- **Purpose:** Secure password-aging fixture paired with `/etc/passwd`.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; mostly `*`/`!` locked entries, root has an old-style hashed password string.
- **Dependencies:** Username parity with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/groupadd/01_groupadd_gshadow_rename_failure/config/etc/passwd ) must hold.
- **Integration role:** Indirect for `groupadd`; included to keep the test rootfs-like config set internally consistent.
- **Risks:** Username drift vs `passwd` can trigger account database errors unrelated to the intended `gshadow` rename failure.
- **Study notes:** Security strength of hashes is irrelevant here; this is a functional fixture, not a hardening baseline.



