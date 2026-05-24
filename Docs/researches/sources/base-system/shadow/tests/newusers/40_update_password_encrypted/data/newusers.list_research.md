# Research: sources/base-system/shadow/tests/newusers/40_update_password_encrypted/data/newusers.list

Source group: `group-006747-dcba4023df83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/newusers/40_update_password_encrypted/data/newusers.list](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/40_update_password_encrypted/data/newusers.list)
- **Purpose:** Test fixture input line for `newusers`, defining one account (`foo`) to be created/updated.
- **Important symbols/config:** Colon-separated `newusers` record: `login:password:uid:gid:gecos:home:shell`. Here `uid`, `gid`, and `home` are empty; `gecos` is `User Foo - Gecos Field`; shell is `/bin/sh`; password token is `fooPass2`.
- **Dependencies:** Relies on `newusers` parser and system account database semantics (`/etc/passwd` + `/etc/shadow` handling).
- **Integration role:** Provides the user-spec payload for scenario `40_update_password_encrypted`; this line is the driver input the test applies.
- **Risks:** Password-like value is non-hash-looking text; if test assumptions around encryption flags differ, interpretation can change (literal copy vs hashing path).
- **Study notes:** Empty middle fields are intentional and useful for verifying defaults/unchanged values while focusing on password/gecos/shell behavior.

### [sources/base-system/shadow/tests/newusers/40_update_password_encrypted/data/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/40_update_password_encrypted/data/shadow)
- **Purpose:** Shadow-format fixture containing baseline system accounts plus `foo`; used as reference state in the encrypted-password update test flow.
- **Important symbols/config:** Standard shadow columns: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`. Most system users have `*` or `!` locked passwords; `foo` entry is `foo:fooPass2:13906:0:99999:7:::`. `root` has empty password field in this fixture.
- **Dependencies:** Depends on shadow file format expectations and whichever test harness compares/generated this file.
- **Integration role:** Anchors expected or intermediate `/etc/shadow` content for `newusers` test case `40_update_password_encrypted`, specifically asserting `foo` password-field handling.
- **Risks:** Fixture contains password-field literals that are not production-safe representations; date values (`12977`, `13906`) are static and can be opaque without test docs.
- **Study notes:** The key verification point is that `foo`’s shadow password token matches the input token, indicating this case is about update semantics rather than realistic hash strength.

