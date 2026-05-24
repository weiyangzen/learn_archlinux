# Research: sources/base-system/shadow/tests/passwd/15_passwd_--expire_root/config/etc/gshadow

Source group: `group-006878-5c7ee801d218`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/passwd/15_passwd_--expire_root/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for the `passwd --expire_root` test case; provides deterministic GID/name mappings during test execution.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, etc.), service groups (`www-data`, `Debian-exim`), and test user group `foo:x:1000:`. `root` is GID `0`; `nogroup` is `65534`.
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Supplies group database content consumed by shadow/passwd tooling in the test sandbox/chroot.
- **Risks:** Name/GID mismatch with `passwd` or missing group entries can cause lookup failures and make test outcomes ambiguous.
- **Study notes:** `foo` group existence matches `foo` user (UID/GID 1000), indicating this fixture includes at least one non-system account path.

## `sources/base-system/shadow/tests/passwd/15_passwd_--expire_root/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture for the same test environment.
- **Important symbols/config:** Mostly locked group passwords (`*`), with explicit entries for all groups in `/etc/group`; `crontab` and `Debian-exim` use `x` in password field.
- **Dependencies:** One-to-one group name coverage with `/etc/group`; parser behavior depends on valid 4-field `gshadow` format.
- **Integration role:** Ensures group-shadow resolution behaves predictably when passwd/shadow utilities reference group security metadata.
- **Risks:** Drift from `/etc/group` (missing/extra names) can break group management code paths or invalidate test assumptions.
- **Study notes:** No admins/members listed (`::`), keeping fixture minimal and focused on account expiration behavior rather than group membership logic.

## `sources/base-system/shadow/tests/passwd/15_passwd_--expire_root/config/etc/passwd`
- **Purpose:** User account fixture defining login identities and UID/GID mappings for the test case.
- **Important symbols/config:** `root:x:0:0:...:/bin/bash`; service/system users; `foo:x:1000:1000:::/bin/false` as non-login test user; `Debian-exim` also non-login.
- **Dependencies:** Must align with `/etc/group` for primary GIDs and `/etc/shadow` for password/aging data.
- **Integration role:** Provides account records used by `passwd` command logic when targeting root expiration behavior.
- **Risks:** Missing root/user rows or UID/GID inconsistencies would change command behavior and undermine fixture validity.
- **Study notes:** Presence of both interactive root shell and non-login regular user allows distinguishing root-specific option handling from generic account handling.

## `sources/base-system/shadow/tests/passwd/15_passwd_--expire_root/config/etc/shadow`
- **Purpose:** Password hash and aging-policy fixture backing `/etc/passwd` accounts for this test.
- **Important symbols/config:** Root has real hash and aging tuple `12991:0:99999:7:::`; many system users are locked (`*`); `Debian-exim` uses `!`; `foo` has a hash.
- **Dependencies:** Username set must match `/etc/passwd`; aging fields are consumed by `passwd`/`chage`-style logic.
- **Integration role:** Core data source for validating effect of `--expire_root` (root aging/expiration mutation should be observable here).
- **Risks:** If root shadow entry format changes unexpectedly, test may pass/fail for parsing reasons rather than expiration semantics.
- **Study notes:** Root having an actual hash (not locked) is important: it enables meaningful expiry-state transitions instead of trivial locked-account behavior.

