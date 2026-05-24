# Research: sources/base-system/shadow/tests/failures/grpunconv/03_grpunconv_open_gshadow_failure/config/etc/login.defs

Source group: `group-005366-d947c5081cd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/failures/grpunconv/03_grpunconv_open_gshadow_failure/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/grpunconv/03_grpunconv_open_gshadow_failure/config/etc/group)
- Purpose: baseline `/etc/group` fixture for a `grpunconv` failure test case (`open_gshadow_failure`), using realistic Debian-style system groups plus test group `foo`.
- Important symbols/configuration: standard `name:passwd:GID:members` format; almost all password fields are `x` (shadowed group password marker); `foo:x:1000:` aligns with user/group ID floor from `login.defs`.
- Dependencies: must stay name-aligned with `/etc/gshadow`; GIDs should remain coherent with primary GIDs referenced by `/etc/passwd`.
- Integration role: direct input to `grpunconv`; expected to be rewritten only if conversion succeeds.
- Risks: if group ordering or entries drift from `gshadow`, behavior can fail for reasons unrelated to the intended “cannot open gshadow” path.
- Study notes: key invariant is 1:1 group-name mapping to `gshadow`, not membership complexity (all memberships empty here).

### [sources/base-system/shadow/tests/failures/grpunconv/03_grpunconv_open_gshadow_failure/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/grpunconv/03_grpunconv_open_gshadow_failure/config/etc/gshadow)
- Purpose: shadow-group companion fixture that `grpunconv` must read; this test scenario is specifically about failing to open/read this file.
- Important symbols/configuration: `name:passwd:admins:members`; most passwords are `*` (no valid group password), with `crontab` and `Debian-exim` using `x`; no admins/members populated.
- Dependencies: names should mirror `/etc/group` exactly for deterministic merge behavior.
- Integration role: primary failure trigger surface in this case; test harness likely manipulates access/permissions externally while keeping valid content.
- Risks: semantic differences of `*` vs `x` handling can vary across implementations/versions, creating portability noise if assertions are too strict.
- Study notes: for this failure test, file content validity is less important than openability; still useful as realistic input for parser-path coverage.

### [sources/base-system/shadow/tests/failures/grpunconv/03_grpunconv_open_gshadow_failure/config/etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/grpunconv/03_grpunconv_open_gshadow_failure/config/etc/login.defs)
- Purpose: full shadow-suite runtime config fixture included in test environment scaffolding.
- Important symbols/configuration: `UID_MIN 1000`, `GID_MIN 100`, `USERGROUPS_ENAB yes`, `ENV_PATH`/`ENV_SUPATH`, password aging defaults, logging toggles.
- Dependencies: read by multiple shadow tools; not obviously the direct fault trigger for this specific `grpunconv` open-failure scenario.
- Integration role: stabilizes tool behavior to known defaults during test execution.
- Risks: large config surface can introduce incidental behavior changes if parser defaults evolve; commented “obsolete by PAM” keys document legacy context that may confuse scope.
- Study notes: for `grpunconv`-focused debugging, prioritize file-access and group/gshadow consistency first; treat this file as environmental background unless test asserts on config-dependent behavior.

### [sources/base-system/shadow/tests/failures/grpunconv/03_grpunconv_open_gshadow_failure/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/grpunconv/03_grpunconv_open_gshadow_failure/config/etc/passwd)
- Purpose: account database fixture to make the environment look like a real system while running shadow utilities.
- Important symbols/configuration: includes standard service users plus `foo:x:1000:1000`; shells mostly `/bin/sh`, some non-login accounts (`/bin/false`).
- Dependencies: usernames must map to `/etc/shadow`; primary GIDs should exist in `/etc/group`.
- Integration role: indirect support for whole-suite consistency; likely not directly consumed by the failing `grpunconv` path.
- Risks: mismatched uid/gid/user presence can cause unrelated failures in shared setup scripts.
- Study notes: verify `foo` coherence across passwd/group/shadow when isolating fixture integrity.

### [sources/base-system/shadow/tests/failures/grpunconv/03_grpunconv_open_gshadow_failure/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/failures/grpunconv/03_grpunconv_open_gshadow_failure/config/etc/shadow)
- Purpose: shadow password fixture paired with `/etc/passwd` for realistic authentication/account metadata.
- Important symbols/configuration: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; system accounts mostly `*` (locked), `Debian-exim`/`foo` use `!`, `root` has an MD5-style `$1$...` hash.
- Dependencies: strict username parity with `/etc/passwd`.
- Integration role: environmental completeness for shadow test harness; not the primary artifact for `grpunconv` group-conversion failure.
- Risks: legacy hash format and lock markers may behave differently under strict policy checks in newer environments.
- Study notes: keep this file stable unless test intent explicitly targets passwd/shadow conversion paths (`pwconv/pwunconv`), which this case does not.

