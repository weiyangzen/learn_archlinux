# Research: sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config/etc/gshadow

Source group: `group-006777-ccc3dee1bb15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config/etc/group)
- **Purpose:** Baseline group database fixture for this `newusers` test scenario.
- **Important symbols/configuration:** Standard `/etc/group` format `name:passwd:GID:members`; mostly `x` in passwd field; mostly empty member lists; Debian-like system groups and fixed GIDs (for example `root:0`, `users:100`, `nogroup:65534`).
- **Dependencies:** Must stay consistent with [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config/etc/gshadow) for group names and with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config/etc/passwd) for primary GID references.
- **Integration role:** Provides initial group state that `newusers` and related shadow tools read/modify during test execution.
- **Risks:** Any missing/renumbered GID can change test behavior; mismatch with `gshadow` entries can trigger parser or update failures.
- **Study notes:** Track which groups are expected to be touched by the specific test action vs. untouched baseline data.

### [sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config/etc/gshadow)
- **Purpose:** Shadow-group companion fixture for group security metadata.
- **Important symbols/configuration:** `/etc/gshadow` format `group:passwd:admins:members`; mostly `*` password markers; empty admin/member fields; includes entries corresponding to groups in `group`.
- **Dependencies:** One-to-one name alignment with [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config/etc/group).
- **Integration role:** Ensures tools using shadowed group data can validate and persist group changes in the test environment.
- **Risks:** Divergence from `group` (missing or extra names) is a common failure mode in account-management tests.
- **Study notes:** The presence of mixed password markers (for example `*` vs `x` on some lines) is likely deliberate fixture coverage and should be preserved unless the test explicitly updates it.

### [sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config/etc/passwd)
- **Purpose:** Baseline user account database fixture before `newusers` runs.
- **Important symbols/configuration:** `/etc/passwd` format `name:passwd:UID:GID:gecos:home:shell`; includes system/service accounts and `nobody`; password field mostly `x`; shells include `/bin/sh`, `/bin/false`, `/bin/sync`.
- **Dependencies:** UID/GID references depend on [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config/etc/group); account names must align with [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config/etc/shadow).
- **Integration role:** Starting identity state for creating/updating users in this encrypt-rounds test case.
- **Risks:** UID/GID collisions or name mismatch with `shadow` can invalidate expected outcomes; shell/home defaults may affect tool validation logic.
- **Study notes:** No regular human user is present initially, which makes it easier to isolate effects of newly created test users.

### [sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config/etc/shadow)
- **Purpose:** Secure password-aging fixture paired with `passwd`.
- **Important symbols/configuration:** `/etc/shadow` format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; most system accounts are locked with `*`; `Debian-exim` uses `!`; aging values are uniform (`0:99999:7` pattern).
- **Dependencies:** Must mirror usernames in [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/45_create_user_encrypt_rounds_3000/config/etc/passwd).
- **Integration role:** Critical for this scenario because `45_create_user_encrypt_rounds_3000` likely validates password-hash creation policy and resulting shadow entry behavior.
- **Risks:** If expected hash format or aging fields change unintentionally, assertions around `newusers` output can fail even when account creation succeeds.
- **Study notes:** To study this case fully, compare post-run shadow entries for newly created users against the test’s expected encryption rounds (`3000`) and hash prefix/parameters.

