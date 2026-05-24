# Research: sources/base-system/shadow/tests/usertools/usermod/12_usermod_usage_bad-f/config/etc/gshadow

Source group: `group-008058-cb4cbe34e5a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/12_usermod_usage_bad-f/config/etc/group`
- **Purpose**: Fixture `group` database for a `shadow` `usermod` negative-usage test (`12_usermod_usage_bad-f`), likely used to provide a stable `/etc/group` baseline while argument parsing/validation is exercised.
- **Important symbols/config**: Standard 4-field group entries (`name:x:GID:members`), mostly Debian-like system groups, includes `nogroup` (GID `65534`), plus `crontab` (`101`) and `Debian-exim` (`102`).
- **Dependencies**: Must stay consistent with `gshadow` group names and with primary GIDs referenced by `passwd`.
- **Integration role**: Supplies group namespace and GID mapping to `usermod` during test execution in an isolated config root.
- **Risks**: Drift against `gshadow`/`passwd` can cause failures unrelated to `-f` usage validation; empty member lists limit coverage of supplementary-group mutation paths.
- **Study notes**: This file is mostly “known-good system baseline,” not a targeted edge-case artifact by itself.

### `sources/base-system/shadow/tests/usertools/usermod/12_usermod_usage_bad-f/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same test scenario.
- **Important symbols/config**: 4-field `gshadow` format (`name:passwd:admins:members`), mostly `*` (non-usable group password), with `crontab:x::` and `Debian-exim:x::`.
- **Dependencies**: Group-name parity with `group` is critical; parsers in shadow tools often expect synchronized entries.
- **Integration role**: Ensures `usermod` test runs with both public and shadow group DBs present, avoiding fallback behavior differences.
- **Risks**: Any missing/mismatched entry versus `group` can trigger integrity errors and mask the intended bad-`-f` usage path.
- **Study notes**: No admin/member population here, so it is focused on structural validity rather than authorization semantics.

### `sources/base-system/shadow/tests/usertools/usermod/12_usermod_usage_bad-f/config/etc/passwd`
- **Purpose**: Fixture `passwd` database defining user/account metadata for the test root.
- **Important symbols/config**: Classic 7-field entries; mostly system accounts (`root`, `daemon`, `www-data`, etc.), no regular interactive non-root user; `Debian-exim` uses `/bin/false`.
- **Dependencies**: Username parity with `shadow`; primary GIDs should exist in `group`.
- **Integration role**: Provides account records `usermod` would target/validate while the test checks invalid `-f` usage behavior.
- **Risks**: Limited user variety may not expose behavior differences between system and normal users; account set mismatch with `shadow` would cause unrelated failures.
- **Study notes**: Fixture looks intentionally minimal/system-oriented, suitable for deterministic parser and usage-error tests.

### `sources/base-system/shadow/tests/usertools/usermod/12_usermod_usage_bad-f/config/etc/shadow`
- **Purpose**: Secure password-aging fixture paired with `passwd`.
- **Important symbols/config**: 9-field shadow entries; `root` has an MD5-style hash (`$1$...`), most others are locked with `*`, `Debian-exim` uses `!`; aging values centered around `12977`/`12991`, max age `99999`, warn `7`.
- **Dependencies**: Username parity with `passwd`; lock/hash semantics may affect code paths if auth/account-state checks are reached.
- **Integration role**: Completes expected `/etc` identity dataset so `usermod` can run under realistic account DB conditions.
- **Risks**: Real hash material in test fixtures can raise policy concerns in stricter environments; legacy hash format may be flagged by security tooling though acceptable for test data.
- **Study notes**: For a usage-error (`bad-f`) test, these values are likely incidental and mainly ensure file-format correctness and loader success.

