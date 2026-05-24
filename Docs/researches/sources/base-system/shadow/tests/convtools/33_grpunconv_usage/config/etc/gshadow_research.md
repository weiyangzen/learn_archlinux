# Research: sources/base-system/shadow/tests/convtools/33_grpunconv_usage/config/etc/gshadow

Source group: `group-005124-af25dd2f50fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/33_grpunconv_usage/config/etc/group`
- **Purpose:** Test fixture for Unix group database input in `grpunconv` usage tests.
- **Key structure/symbols:** Standard `group(5)` format `name:passwd:GID:members`; most entries use `x` (password stored in `gshadow`), fixed system GIDs, empty member lists.
- **Notable config details:** Includes common Debian-style system groups plus `crontab` (101) and `Debian-exim` (102); `nogroup` uses GID `65534`.
- **Dependencies:** Must align with `gshadow` for group names/password state and with `passwd` primary GIDs.
- **Integration role:** Baseline “public” group DB that conversion tools read/update when reconciling with `gshadow`.
- **Risks:** Any name/GID drift versus companion files can cause false test failures; empty member lists limit coverage for member-merge edge cases.
- **Study notes:** Verify test assertions around how `x` placeholders are transformed/retained after `grpunconv`.

### `sources/base-system/shadow/tests/convtools/33_grpunconv_usage/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture for `grpunconv` tests.
- **Key structure/symbols:** `gshadow(5)` format `name:passwd:admins:members`; mostly `*` (no valid group password), with `x` for `crontab` and `Debian-exim`.
- **Notable config details:** Group name set mirrors `group`; admin/member fields are empty everywhere.
- **Dependencies:** Strong one-to-one dependency with `/etc/group` entries and conversion tool semantics for password field migration.
- **Integration role:** Source of shadowed group password state that `grpunconv` consumes when unshadowing group passwords.
- **Risks:** Special meaning of `*`, `x`, and empty fields is easy to mishandle; fixture may not exercise admin/member propagation logic.
- **Study notes:** Check whether test expects `x`/`*` preservation, replacement, or removal in resulting `/etc/group`.

### `sources/base-system/shadow/tests/convtools/33_grpunconv_usage/config/etc/passwd`
- **Purpose:** User account fixture providing UID/GID context for the conversion test environment.
- **Key structure/symbols:** `passwd(5)` format `name:passwd:UID:GID:GECOS:home:shell`; password field is `x` for all listed users.
- **Notable config details:** System/service accounts only; `nobody` uses GID `65534` (maps to `nogroup`); `Debian-exim` has `/bin/false`.
- **Dependencies:** Primary GIDs should exist in `group`; shadowed passwords are defined in `/etc/shadow`.
- **Integration role:** Ensures account DB consistency while convtools operate on group/shadow files in the same fixture root.
- **Risks:** Missing human users and supplementary groups means limited behavioral coverage; mismatch of UID/GID mappings would invalidate fixture realism.
- **Study notes:** Confirm test harness does not require `nobody` group name presence (it relies on numeric GID mapping).

### `sources/base-system/shadow/tests/convtools/33_grpunconv_usage/config/etc/shadow`
- **Purpose:** Shadow password fixture for account DB completeness in the test config tree.
- **Key structure/symbols:** `shadow(5)` format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; most hashes are `*`, `Debian-exim` is `!` (locked), `root` has an MD5-crypt hash (`$1$...`).
- **Notable config details:** Static day counters (`12977`, `12991`) and standard aging policy (`0:99999:7`).
- **Dependencies:** Must align with usernames in `passwd`; mostly orthogonal to `grpunconv` logic but part of a coherent `/etc` fixture set.
- **Integration role:** Provides realistic shadowed-account context so tools/tests run in a full account database environment.
- **Risks:** Legacy MD5 hash marker could be misread as security issue outside test context; stale fixed dates can confuse age-related checks if reused elsewhere.
- **Study notes:** Treat as fixture-only data; validate that `grpunconv` tests do not inadvertently depend on user-password aging semantics.

