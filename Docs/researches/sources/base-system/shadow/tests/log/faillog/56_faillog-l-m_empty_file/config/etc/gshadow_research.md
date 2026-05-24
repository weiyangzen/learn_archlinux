# Research: sources/base-system/shadow/tests/log/faillog/56_faillog-l-m_empty_file/config/etc/gshadow

Source group: `group-006509-29279ce2dbe6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Fixture group database for a Shadow test case (`faillog/56_faillog-l-m_empty_file`), defining canonical system groups plus test principals.
- **Important symbols/config:** Standard `/etc/group` format `name:x:GID:members`; includes system groups (`root`, `adm`, `sudo`, etc.), `users` group with member `foo`, and explicit `foo:x:1000:` group.
- **Dependencies:** Must map to `passwd` primary GIDs and be cross-checked against `gshadow` membership/admin fields.
- **Integration role:** Input to group resolution during `faillog` test execution; affects name/GID lookups and member expansion.
- **Risks / quirks:** Contains intentional-looking inconsistencies vs `gshadow` (for example `tty`, `fax`, `cdrom`, `users` membership differs), which can expose parser/sync assumptions.
- **Study notes:** Presence of `foo` across multiple groups suggests it is the main non-root subject account for auth/failure-log behavior checks.

### `config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture, modeling secure group metadata and admin/member lists.
- **Important symbols/config:** `/etc/gshadow` format `group:passwd:admins:members`; mostly `*` locked group passwords, with `crontab`/`Debian-exim` set to `x`.
- **Dependencies:** Should logically mirror `group` entries by name and membership semantics; tools may validate one-to-one record existence.
- **Integration role:** Exercises how test utilities handle group shadow data alongside plain group data.
- **Risks / quirks:** Membership/admin divergence from `group` is notable (`tty`, `fax`, `cdrom`, `users`). If test assumes strict sync, this is a failure trigger; if not, it validates tolerance.
- **Study notes:** Mixed password markers (`*`, `x`) likely deliberate to cover multiple parser branches.

### `config/etc/passwd`
- **Purpose:** User account fixture with system users plus test users (`foo`, `bar`, `baz`).
- **Important symbols/config:** `/etc/passwd` fields `name:x:UID:GID:gecos:home:shell`; includes normal shells for `foo/bar/baz`, disabled service shell for `Debian-exim` (`/bin/false`), and conventional `nobody`.
- **Dependencies:** UID/GID linkage to `group`; password placeholder `x` requires `shadow` for credential state.
- **Integration role:** Primary account universe for faillog operations and user iteration.
- **Risks / quirks:** `bar` and `baz` exist in `passwd`/`shadow` but no explicit same-name groups in `group`; valid on some systems but can expose assumptions in account/group coupling logic.
- **Study notes:** Test includes multiple non-system users, likely to verify selection/filter behavior rather than single-user edge cases only.

### `config/etc/shadow`
- **Purpose:** Credential/aging fixture for passwd users, enabling auth-state edge coverage.
- **Important symbols/config:** `/etc/shadow` fields `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`; examples include:
  - `root` with hashed password (`$1$...`, MD5-style).
  - `bar`/`Debian-exim` with `!` (locked).
  - Most service users with `*` (non-login).
  - `foo` and `baz` with trivial password markers (`a`, `b`) for controlled testability.
- **Dependencies:** Must contain entries matching `passwd` usernames; interpreted by shadow/libc auth tooling.
- **Integration role:** Drives account eligibility/status when `faillog` inspects or lists login-failure metadata.
- **Risks / quirks:** Weak/plain-looking password fields (`a`, `b`) are unsafe in production but appropriate in isolated fixtures; mixed lock markers test parser correctness.
- **Study notes:** Uniform aging values (`12977`, `0`, `99999`, `7`) reduce noise so test focuses on faillog behavior, not password-expiry logic.

