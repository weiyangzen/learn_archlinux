# Research: sources/base-system/shadow/tests/failures/chsh/01_chsh_open_passwd_failure/config/etc/login.defs

Source group: `group-005218-eaf50f0a2792`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/chsh/01_chsh_open_passwd_failure/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for the `chsh` failure test environment.
- **Important symbols/config**: Standard system groups plus `foo:x:1000:`; group IDs align with Debian-like defaults (`root=0`, `users=100`, `nogroup=65534`).
- **Dependencies**: Must stay consistent with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role**: Provides group database context when test harness runs `chsh` in a controlled root/config tree.
- **Risks**: Any name/GID mismatch versus `/etc/passwd` or `/etc/gshadow` can cause unrelated failures that mask the intended “open passwd failure” path.
- **Study notes**: `foo` group exists and matches test user `foo` (GID 1000), indicating a deliberately coherent baseline.

## FILE: `sources/base-system/shadow/tests/failures/chsh/01_chsh_open_passwd_failure/config/etc/gshadow`
- **Purpose**: Companion secure group database for the same fixture.
- **Important symbols/config**: Mostly `*` (locked/no group password); `crontab` and `Debian-exim` use `x`; `foo:*::`.
- **Dependencies**: Must mirror group names in `/etc/group`; parsed by shadow utilities when group auth/admin metadata is needed.
- **Integration role**: Completes expected `/etc` set so shadow tools run in realistic conditions, even if this test targets passwd-open failure.
- **Risks**: Divergence from `/etc/group` entries can trigger parser/consistency errors before the targeted failure condition.
- **Study notes**: No explicit group admins/members are set (empty last two fields), keeping fixture minimal.

## FILE: `sources/base-system/shadow/tests/failures/chsh/01_chsh_open_passwd_failure/config/etc/login.defs`
- **Purpose**: Global shadow/login defaults included in fixture to emulate normal system policy.
- **Important symbols/config**:  
  - `ENV_SUPATH`, `ENV_PATH` (required runtime PATH defaults)  
  - `UID_MIN/GID_MIN` ranges, password aging (`PASS_MAX_DAYS`, etc.)  
  - logging flags (`FAILLOG_ENAB`, `SYSLOG_SU_ENAB`)  
  - many PAM-obsoleted options are commented.
- **Dependencies**: Read by shadow suite tools (`chsh`, `chfn`, `useradd`, etc.) via libshadow config handling.
- **Integration role**: Supplies baseline policy so test behavior is not affected by missing config keys.
- **Risks**: Large file includes many non-`chsh` settings; accidental edits could change unrelated behavior and make failure attribution harder.
- **Study notes**: `CHSH_AUTH` is only listed in obsoleted/commented section, suggesting auth behavior is expected to come from PAM, not this file.

## FILE: `sources/base-system/shadow/tests/failures/chsh/01_chsh_open_passwd_failure/config/etc/passwd`
- **Purpose**: Core account database fixture; likely the file `chsh` attempts to open/update in this failure scenario.
- **Important symbols/config**:  
  - Test principal: `foo:x:1000:1000::/nonexistent:/bin/sh`  
  - Standard service/system accounts and shells (`/bin/sh`, `/bin/false`, `/bin/bash`).
- **Dependencies**: Must align with `/etc/shadow` usernames and `/etc/group` GIDs.
- **Integration role**: Primary target for `chsh` shell-change logic; failure case likely forces open/write error on this file.
- **Risks**: If `foo` entry is malformed or missing, test may fail for user-resolution reasons instead of passwd-open failure.
- **Study notes**: `foo` has `/nonexistent` home and `/bin/sh` shell, a common minimal test-user setup.

## FILE: `sources/base-system/shadow/tests/failures/chsh/01_chsh_open_passwd_failure/config/etc/shadow`
- **Purpose**: Secure password-aging fixture paired with `/etc/passwd`.
- **Important symbols/config**:  
  - `root` has a real hash (`$1$...`, MD5 format).  
  - Most system users are `*` (no login).  
  - `Debian-exim` and `foo` are `!` (locked).
- **Dependencies**: Username alignment with `/etc/passwd`; shadow tools may consult this for auth/account state.
- **Integration role**: Ensures account metadata is present so `chsh` runs in realistic NSS/shadow conditions.
- **Risks**: Lock state (`foo:!`) may affect auth path in some invocation modes; test harness must ensure intended execution path still reaches passwd-open operation.
- **Study notes**: Aging fields are uniform (`0:99999:7`) across entries, indicating fixture prioritizes structural validity over policy variation.

