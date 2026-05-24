# Research: sources/base-system/shadow/tests/convtools/21_pwunconv_keep_passwd_password/config/etc/gshadow

Source group: `group-005088-ac08911fa971`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/21_pwunconv_keep_passwd_password/config/etc/group`
- **Purpose:** Baseline `/etc/group` input for a `convtools` test case named `21_pwunconv_keep_passwd_password`.
- **Important symbols/config:** Standard system groups plus:
  - `users:x:100:foo` links user `foo` to group `users`.
  - `foo:$1$foogroupPassword:1000:` uses a non-`x` group password directly in `/etc/group` (legacy style).
- **Dependencies:** Parsed by shadow-utils group conversion/checking tools (`grp*conv`, `grp*unconv`) and libc/NSS group parsers.
- **Integration role:** Provides group-side state while password-side conversion (`pwunconv`) is tested; especially relevant that `foo` exists here but not in `gshadow`.
- **Risks/edge cases:** Missing `foo` entry in `gshadow` can expose handling of asymmetric group/gshadow datasets.
- **Study notes:** Distinguish user password migration behavior (`passwd`/`shadow`) from group password behavior (`group`/`gshadow`); both are present in fixture.

### `sources/base-system/shadow/tests/convtools/21_pwunconv_keep_passwd_password/config/etc/gshadow`
- **Purpose:** Companion `/etc/gshadow` fixture for conversion tests.
- **Important symbols/config:** Most groups have locked passwords (`*`); `crontab` and `Debian-exim` use `x`; no `foo` entry exists.
- **Dependencies:** Used by shadow-utils group conversion logic and consistency checks against `/etc/group`.
- **Integration role:** Creates intentional mismatch with `/etc/group` (`foo` only in group), useful for testing robustness when files are not perfectly paired.
- **Risks/edge cases:** Tools may warn/fail/skip on missing gshadow entries depending on strictness settings.
- **Study notes:** `gshadow` format fields are `group:passwd:admins:members`; here admin/member lists are empty throughout.

### `sources/base-system/shadow/tests/convtools/21_pwunconv_keep_passwd_password/config/etc/passwd`
- **Purpose:** Primary fixture for `pwunconv` behavior.
- **Important symbols/config:** `foo:foopass:1000:1000:::/bin/false` has a real password token in `/etc/passwd` (not `x`), which is unusual in shadowed systems.
- **Dependencies:** Consumed by `pwunconv`/`pwconv` and passwd/shadow parsers.
- **Integration role:** Core signal for this test name: verifies behavior when passwd already contains a password field.
- **Risks/edge cases:** Plain/legacy password token in passwd can be overwritten incorrectly if tool always prefers `/etc/shadow`.
- **Study notes:** System accounts mostly use `x`, making `foo` the targeted differential case.

### `sources/base-system/shadow/tests/convtools/21_pwunconv_keep_passwd_password/config/etc/shadow`
- **Purpose:** Shadow-side fixture paired with passwd for `pwunconv` test.
- **Important symbols/config:** `foo:fooshadowpasswd:...` conflicts with passwd’s `foo:foopass`; most service accounts are locked (`*`), `Debian-exim` uses `!`.
- **Dependencies:** Parsed by shadow-utils password conversion logic and account policy checks.
- **Integration role:** Creates explicit conflict so test can assert expected precedence for `foo` during unshadowing.
- **Risks/edge cases:** If precedence is wrong, `foopass` may be replaced by `fooshadowpasswd`, violating “keep passwd password” intent.
- **Study notes:** Password-marker semantics matter: `*`/`!` indicate locked/non-login states, while non-marker strings are treated as actual password hashes/tokens by tooling.

