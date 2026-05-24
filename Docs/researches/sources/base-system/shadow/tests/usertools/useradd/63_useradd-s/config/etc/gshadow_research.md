# Research: sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/config/etc/gshadow

Source group: `group-007946-6b168005a988`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/config/etc/group)
- **Purpose:** Baseline `/etc/group` fixture for test case `63_useradd-s`; defines pre-existing group namespace before running `useradd`.
- **Important symbols/config:** Standard `name:x:GID:members` records; broad Debian-like system group set; key IDs include `users:100`, `nogroup:65534`, plus service groups like `crontab:101`, `Debian-exim:102`.
- **Dependencies:** Must stay consistent with `passwd` GIDs and `gshadow` group names; consumed by shadow-utils parsers during test setup.
- **Integration role:** Provides collision/availability context for group assignment when `useradd` creates or links a user/group.
- **Risks:** Any GID/name mismatch versus paired fixtures can cause false test failures; adding/removing groups changes allocation behavior and expected outputs.
- **Study notes:** Check how test `63_useradd-s` asserts group selection side effects; confirm whether deterministic GID allocation is assumed.

### [sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/config/etc/gshadow)
- **Purpose:** Secure-group companion fixture to `group`, giving shadow group metadata for the same names.
- **Important symbols/config:** Format `group:passwd:admins:members`; mostly `*` (no group password), with `x` for `crontab` and `Debian-exim`.
- **Dependencies:** Name-level one-to-one alignment with `/etc/group`; used by group/shadow consistency checks in tooling.
- **Integration role:** Ensures test environment mimics systems where both group databases exist and must remain synchronized.
- **Risks:** Divergence from `/etc/group` entries can trigger parse or validation errors unrelated to `useradd -s`; unusual password markers may affect edge-case behavior.
- **Study notes:** Verify whether this test touches group password semantics at all, or just requires structural validity.

### [sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/config/etc/passwd)
- **Purpose:** Baseline account database fixture before invoking `useradd`.
- **Important symbols/config:** `name:x:UID:GID:GECOS:home:shell`; contains only system/service users plus `nobody`; shells vary (`/bin/sh`, `/bin/false`, `/bin/sync`), relevant to a `useradd -s` scenario.
- **Dependencies:** UID/GID references must match `group`; usernames must match `shadow`.
- **Integration role:** Establishes existing UID space and default shell patterns so test can verify new-user shell assignment behavior.
- **Risks:** If UID/GID ranges or preexisting names change, user creation path and expected numeric assignments may shift.
- **Study notes:** Compare expected post-test passwd entry against this baseline to isolate what `-s` should override versus defaults.

### [sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/63_useradd-s/config/etc/shadow)
- **Purpose:** Password-aging/security fixture paired with `passwd` accounts.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; system users mostly `*` (locked/no login), `Debian-exim:!`, root has a legacy `$1$` hash and standard aging fields (`0:99999:7`).
- **Dependencies:** Username set must match `passwd`; parser behavior depends on valid field count/order.
- **Integration role:** Lets `useradd` test run in a realistic shadow-enabled environment and validate account creation without breaking shadow consistency.
- **Risks:** Fixture contains real-looking hash material and legacy hash scheme; if reused outside tests, security posture would be weak.
- **Study notes:** For `useradd -s`, key verification is usually new shadow row creation and lock/aging defaults, not existing hashes.

