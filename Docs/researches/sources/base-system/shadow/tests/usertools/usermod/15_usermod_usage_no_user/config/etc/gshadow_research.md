# Research: sources/base-system/shadow/tests/usertools/usermod/15_usermod_usage_no_user/config/etc/gshadow

Source group: `group-008071-b3a80597d26e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- Purpose: Baseline `/etc/group` fixture for a `usermod` test case (`15_usermod_usage_no_user`), providing a realistic Debian-like group database.
- Important symbols/config: Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) plus service groups (`www-data`, `Debian-exim`); numeric GIDs are explicit and mostly low/system-range.
- Dependencies: Should pair with `gshadow` by group name and with `passwd` by primary GID references.
- Integration role: Lets the test environment parse/validate group data even when `usermod` is invoked incorrectly (likely missing required username argument).
- Risks: `passwd` contains user `foo` with GID `1000`, but this file has no GID `1000` entry; this intentional inconsistency can affect tests if they unexpectedly validate full account integrity.
- Study notes: Useful for checking how tooling behaves with complete system groups but partial/non-synchronized user fixtures.

### `config/etc/gshadow`
- Purpose: Companion secure group database fixture for the same test setup.
- Important symbols/config: Format `group:passwd:admins:members`; most entries are `*` (non-usable group password), while `crontab` and `Debian-exim` use `x`; admin/member fields are empty.
- Dependencies: Name alignment expected with `/etc/group` entries; content here should not be interpreted alone.
- Integration role: Ensures NSS/shadow-aware code paths can read `gshadow` without missing-file errors during `usermod` usage validation.
- Risks: Mixed `*` vs `x` conventions may expose parser assumptions; empty admin/member fields are valid but can surface brittle parsing in tests.
- Study notes: Primarily structural coverage; no supplementary group memberships are defined.

### `config/etc/passwd`
- Purpose: User account fixture providing system users plus one regular-like account (`foo`) for command behavior testing.
- Important symbols/config: Canonical passwd fields present; `foo:x:1000:1000::/nonexistent:/bin/sh`; service accounts map to expected homes/shells; `Debian-exim` uses `/bin/false`.
- Dependencies: Usernames should map to `/etc/shadow`; primary GIDs should map to `/etc/group`.
- Integration role: Supplies account namespace for `usermod` invocation/error-path tests in this case.
- Risks: `foo` has no corresponding shadow entry; GID `1000` absent from `group`. This makes the fixture intentionally non-normal and may influence tests that go beyond argument parsing.
- Study notes: Presence of `foo` suggests nearby tests may target user-specific operations, even if this specific case focuses on missing username in CLI usage.

### `config/etc/shadow`
- Purpose: Secure password-aging fixture backing the passwd dataset for authentication/account metadata parsing.
- Important symbols/config: `root` has a hashed password (`$1$...`, MD5-crypt style), many system users use `*` (disabled login), `Debian-exim` uses `!` (locked); aging fields (`lastchg:min:max:warn`) are populated.
- Dependencies: Expected 1:1 username linkage with `/etc/passwd` for managed accounts.
- Integration role: Provides realistic shadow semantics so `usermod` and related utilities can initialize and validate shadow-aware code paths.
- Risks: Missing `foo` shadow line is a key inconsistency; tools that enforce strict passwd/shadow parity may fail differently than usage-only checks.
- Study notes: Good fixture for distinguishing “account exists in passwd” from “account fully provisioned in shadow,” which can affect error precedence in CLI tests.

