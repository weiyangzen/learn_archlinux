# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/config/etc/gshadow

Source group: `group-007559-77a1f8a80dd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for the `chpasswd` PAM test case (`invalid_user`), providing deterministic GID/group-name resolution.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, `sudo`, `nogroup`, etc.), mostly empty member lists, and fixed numeric GIDs (notably `nogroup:65534`, `users:100`, `Debian-exim:102`).
- **Dependencies:** Must stay consistent with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/config/etc/passwd) primary GIDs and with [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/config/etc/gshadow) group-name set.
- **Integration role:** Supplies group database state consumed by NSS/files during test execution; avoids host-machine group leakage.
- **Risks:** Name/GID drift versus `passwd` can produce misleading failures unrelated to `chpasswd` invalid-user handling.
- **Study notes:** Verify one-to-one group presence with `gshadow`; confirm all `passwd` GIDs exist here.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/config/etc/gshadow`
- **Purpose:** Shadowed group credential fixture paired with `/etc/group` for PAM/account lookup realism.
- **Important symbols/config:** Format `group:passwd:admins:members`; most entries use `*` (non-usable group password), with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Must mirror group names in [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/config/etc/group); interpreted by shadow/group tools in the test environment.
- **Integration role:** Ensures test runs with complete shadow-group metadata so failures are about target behavior, not missing files.
- **Risks:** Any mismatch with `group` can trigger parser/lookup errors that mask the intended invalid-user scenario.
- **Study notes:** The `x` values are unusual relative to the dominant `*`; treat as fixture-specific data to preserve unless test intent says otherwise.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/config/etc/passwd`
- **Purpose:** Minimal but realistic `/etc/passwd` fixture for account existence checks during `chpasswd` runs.
- **Important symbols/config:** System accounts only plus `root`; fixed UID/GID mappings; shells mostly `/bin/sh`; service account `Debian-exim` uses `/bin/false`; no obvious normal interactive user besides `root`.
- **Dependencies:** Primary GIDs must exist in [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/config/etc/group); usernames must align with [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/config/etc/shadow).
- **Integration role:** Core identity source for determining whether a username is valid; central to this `invalid_user` test.
- **Risks:** Adding/removing users changes whether test input is truly invalid, potentially flipping expected outcomes.
- **Study notes:** For this case, confirm the test’s target username is absent here.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/config/etc/shadow`
- **Purpose:** Password-aging and lock-state fixture paired with `/etc/passwd`.
- **Important symbols/config:** `root` has a real hash (`$1$...`, MD5 format); most accounts are locked with `*`; `Debian-exim` locked with `!`; aging fields are fixed (`min=0`, `max=99999`, `warn=7`, date values like `12977/12991`).
- **Dependencies:** Usernames must match [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/config/etc/passwd); consumed by shadow-utils/PAM paths touched by `chpasswd`.
- **Integration role:** Provides deterministic authentication metadata so the test can isolate invalid-user behavior rather than password-policy variance.
- **Risks:** Username mismatch or malformed aging fields can cause premature failures unrelated to invalid-user logic.
- **Study notes:** Keep lock markers and date fields stable for reproducibility; root hash algorithm is legacy but acceptable in a fixture context.

