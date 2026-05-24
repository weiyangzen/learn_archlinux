# Research: sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config_chroot/etc/login.defs

Source group: `group-004757-f91c230f2904`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config_chroot/etc/group`
- **Purpose:** Baseline group database for a chrooted `useradd --root` test fixture.
- **Important symbols/configuration:** Standard low-GID system groups (`root`..`staff`), regular user floor marker (`users:x:100:`), `nogroup:x:65534:`, plus fixture-specific principals `crontab:101`, `Debian-exim:102`, and `myuser:424242`.
- **Dependencies:** Must stay consistent with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role:** Provides the target namespace where `useradd` resolves/allocates primary and supplementary groups under `--root`.
- **Risks:** High fixed IDs (`424242`) can mask allocator bugs if tests assume auto-assignment paths; any mismatch with passwd/gshadow causes ambiguous failures.
- **Study notes:** Presence of precreated `myuser` group indicates this fixture likely validates behavior when user/group names or IDs already exist.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config_chroot/etc/gshadow`
- **Purpose:** Shadow group metadata companion for `/etc/group` inside the same chroot fixture.
- **Important symbols/configuration:** Most entries use `*` (locked/no group password); `crontab`, `Debian-exim`, `myuser` use `x`; empty admin/member lists throughout (`::`).
- **Dependencies:** Name alignment with `/etc/group` is required; tools like `gpasswd`/`groupmod` and shadow library parsers depend on this format.
- **Integration role:** Ensures group security state is present so `useradd` and related utilities run in a realistic shadow-enabled environment.
- **Risks:** If entries diverge from `/etc/group`, some tools may reject updates or behave inconsistently.
- **Study notes:** No explicit group administrators/members are preseeded, keeping fixture deterministic for membership mutation tests.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config_chroot/etc/login.defs`
- **Purpose:** Default policy/config input consumed by shadow utilities in the chroot (especially `useradd` behavior).
- **Important symbols/configuration:** `UID_MIN/GID_MIN=1000`, `UID_MAX/GID_MAX=60000`; `UMASK 022`; `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`; `USERGROUPS_ENAB yes`; `MAIL_DIR /var/mail`; `ENV_PATH` and `ENV_SUPATH` set.
- **Dependencies:** Parsed by shadow tools (`useradd`, `groupadd`, `newusers`, etc.); interacts with PAM-era behavior (many options marked obsolete by PAM).
- **Integration role:** Defines allocator and account-default policy during `useradd --root` test execution, influencing expected outputs.
- **Risks:** Several comments explicitly note PAM overrides; tests that assert these values must account for utility-level vs PAM-level responsibility. High explicit IDs in fixture can bypass `UID_MIN` path.
- **Study notes:** This looks Debian-flavored; useful for validating that `--root` reads config from target root, not host defaults.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config_chroot/etc/passwd`
- **Purpose:** Baseline account database in the test chroot.
- **Important symbols/configuration:** Core system accounts, `nobody`, service user `Debian-exim` (`/bin/false`), fixture user `myuser` (`UID/GID 424242`, home `/home/`, shell `/bin/sh`), and `testsuite` (`UID/GID 424243`, empty password field, `/bin/bash`).
- **Dependencies:** Must align with `/etc/group` for GIDs and with `/etc/shadow` for password-aging/auth fields.
- **Integration role:** Primary identity source for `useradd` conflict detection (name/UID collisions) and default field derivation.
- **Risks:** `testsuite` exists in passwd but not in provided shadow file, which can trigger edge behavior depending on strictness of account checks; trailing-slash home for `myuser` may be intentionally normalization-sensitive.
- **Study notes:** Coexistence of preexisting normal-looking users suggests this fixture targets non-empty database mutation paths.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/config_chroot/etc/shadow`
- **Purpose:** Password hash and aging metadata for passwd principals in the fixture.
- **Important symbols/configuration:** `root` and `myuser` have MD5-crypt hashes (`$1$...`), most system users are locked with `*`, `Debian-exim` locked with `!`; aging fields broadly `:12977/12991:0:99999:7:::`.
- **Dependencies:** Must match `/etc/passwd` usernames; parsed by shadow authentication/account-management routines.
- **Integration role:** Enables realistic account state when `useradd` updates passwd/shadow pairs inside chroot.
- **Risks:** Missing `testsuite` shadow entry (present in passwd) is a deliberate inconsistency or fixture hazard; code paths that enforce passwd-shadow parity may fail differently than expected.
- **Study notes:** Mixed lock markers (`*` vs `!`) are useful for testing semantics around disabled-password states.

