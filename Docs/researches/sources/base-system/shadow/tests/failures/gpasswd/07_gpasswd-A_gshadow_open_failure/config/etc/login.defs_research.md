# Research: sources/base-system/shadow/tests/failures/gpasswd/07_gpasswd-A_gshadow_open_failure/config/etc/login.defs

Source group: `group-005242-dcd58402ab32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/gpasswd/07_gpasswd-A_gshadow_open_failure/config/etc/group`
- **Purpose:** Fixture `/etc/group` for a `gpasswd -A` failure scenario; defines baseline group database the test runs against.
- **Important symbols/config:** Standard system groups plus `foo:x:1000:` as the likely non-system target group; `x` in field 2 signals shadowed group passwords (paired with `/etc/gshadow`).
- **Dependencies:** Must stay consistent with `/etc/gshadow` group names and with `/etc/passwd` for any referenced member/admin usernames.
- **Integration role:** `gpasswd` reads this file while resolving target group metadata before/alongside writing admin changes.
- **Risks:** Drift between group names across fixtures can cause wrong failure mode (semantic mismatch instead of intended open failure).
- **Study notes:** `foo` exists as a group but not as a user in `passwd`, useful for isolating group-file behavior from user-account behavior.

### `sources/base-system/shadow/tests/failures/gpasswd/07_gpasswd-A_gshadow_open_failure/config/etc/gshadow`
- **Purpose:** Shadow group fixture; central file for `gpasswd -A` admin-list updates, so it is the critical file for this failure case.
- **Important symbols/config:** Format `group:passwd:admins:members`; most entries are `*`-locked, some use `x`; `foo:*::` has empty admins/members and is likely mutation target.
- **Dependencies:** Must align 1:1 with `/etc/group` group names; parsed by shadow-utils `gpasswd`.
- **Integration role:** The test name indicates forced `gshadow` open failure; this file is likely made unreadable/unwritable by harness setup outside this snippet.
- **Risks:** If fixture accidentally allows open/write, test may stop exercising failure path; if malformed, parser errors can mask intended open-failure branch.
- **Study notes:** For `-A`, only the 3rd field (admins) should change in success paths; this case should verify behavior when that write path cannot start.

### `sources/base-system/shadow/tests/failures/gpasswd/07_gpasswd-A_gshadow_open_failure/config/etc/login.defs`
- **Purpose:** Baseline shadow-utils runtime config included to mimic realistic system defaults during tests.
- **Important symbols/config:** Debian-like defaults (`MAIL_DIR`, `UID/GID_MIN/MAX`, `PASS_*`, `USERGROUPS_ENAB`, logging toggles). Nothing here directly defines group admin lists.
- **Dependencies:** Consumed by shadow tools globally; interacts with PAM/system policy expectations.
- **Integration role:** Stabilizes tool startup/config parsing so the test focuses on `gshadow` open behavior rather than missing-config side effects.
- **Risks:** Large legacy config can introduce unrelated warnings/behavior changes across shadow-utils versions.
- **Study notes:** Mostly environmental for this specific test; key value is reproducibility of command behavior under expected defaults.

### `sources/base-system/shadow/tests/failures/gpasswd/07_gpasswd-A_gshadow_open_failure/config/etc/passwd`
- **Purpose:** User account fixture for name/UID resolution during `gpasswd` execution.
- **Important symbols/config:** Contains standard system users and `Debian-exim`; notably no `foo` user entry.
- **Dependencies:** Paired with `/etc/shadow`; usernames may be referenced when validating `-A` admin arguments.
- **Integration role:** Provides account namespace so failures can be attributed to `gshadow` access, not missing core passwd DB.
- **Risks:** If test expects a specific admin username and it is absent here, failure reason may shift from I/O failure to validation failure.
- **Study notes:** Absence of non-system users keeps fixture minimal and reduces ambiguity about admin-target validity.

### `sources/base-system/shadow/tests/failures/gpasswd/07_gpasswd-A_gshadow_open_failure/config/etc/shadow`
- **Purpose:** Password shadow fixture complementing `/etc/passwd`; supports full account DB presence in the test root.
- **Important symbols/config:** Root has a hash; most service accounts are locked (`*` or `!`), with standard aging fields.
- **Dependencies:** Must stay synchronized with `/etc/passwd` usernames.
- **Integration role:** Indirect for `gpasswd -A`; primarily prevents unrelated account-database errors in tool initialization.
- **Risks:** Historical hash formats and aging values are test-only artifacts; parser compatibility changes could affect setup behavior.
- **Study notes:** This file is likely not the direct failure trigger, but part of making the test environment look like a coherent `/etc` tree.

