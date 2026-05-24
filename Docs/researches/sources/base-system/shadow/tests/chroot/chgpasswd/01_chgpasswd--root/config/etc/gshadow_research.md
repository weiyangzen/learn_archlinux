# Research: sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/config/etc/gshadow

Source group: `group-004663-891bbb0ee783`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/config/etc/group`
- Purpose: Baseline group database for a chrooted `chgpasswd --root` test fixture.
- Important symbols/configuration: Standard `/etc/group` format `name:passwd:GID:members`; mostly system groups with fixed low GIDs; includes `root` (GID 0), `users` (100), `nogroup` (65534), and service groups like `crontab`/`Debian-exim`.
- Dependencies: Must stay consistent with `/etc/gshadow` group names and GIDs referenced by `/etc/passwd` primary group IDs.
- Integration role: Provides group-resolution context when `chgpasswd` updates credentials inside the test root, ensuring NSS-like local file lookups behave predictably.
- Risks: Name/GID mismatch with `gshadow` or `passwd` can cause test failures unrelated to password logic; adding/removing groups may change expected deterministic behavior.
- Study notes: Most group password fields are `x` (shadowed), so effective group password/administration data should be read from `gshadow`.

## `sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/config/etc/gshadow`
- Purpose: Shadowed group-security metadata paired with `group` for the same test root.
- Important symbols/configuration: `/etc/gshadow` format `name:passwd:admins:members`; most entries use `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`, indicating delegation/placeholder semantics.
- Dependencies: Requires exact group-name alignment with `/etc/group`; interpreted by shadow utilities when managing group passwords/admins.
- Integration role: Completes group auth state for the chroot fixture so tools touching account/group security files see a coherent dataset.
- Risks: Divergence from `/etc/group` can trigger validation errors; unusual `x` vs `*` choices may affect edge-case behavior in tests if assertions assume one lock style.
- Study notes: Empty admin/member lists across all groups indicate this fixture targets credential file mechanics, not group membership complexity.

## `sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/config/etc/passwd`
- Purpose: User account index for the chroot test environment.
- Important symbols/configuration: `/etc/passwd` format `user:passwd:UID:GID:GECOS:home:shell`; `root` is interactive (`/bin/bash`), many system accounts use `/bin/sh`, `nobody` is UID/GID 65534, `Debian-exim` is non-login (`/bin/false`).
- Dependencies: UID/GID links must match `/etc/group`; password placeholder `x` means hashes live in `/etc/shadow`.
- Integration role: Supplies identity and account metadata used when `chgpasswd` locates target users in `--root` mode.
- Risks: Missing user/group cross-references or shell/home anomalies can create side effects in test harness scripts that assume Debian-like defaults.
- Study notes: Dataset is intentionally minimal/system-oriented; no regular human user accounts besides `root`.

## `sources/base-system/shadow/tests/chroot/chgpasswd/01_chgpasswd--root/config/etc/shadow`
- Purpose: Password-aging and hash store for accounts in the chroot fixture.
- Important symbols/configuration: `/etc/shadow` format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root` has an MD5-crypt hash (`$1$...`), most system users are locked with `*`, `Debian-exim` uses `!`; aging defaults are broadly `min=0 max=99999 warn=7`.
- Dependencies: Must align one-to-one by username with `/etc/passwd`; consumed directly by `chgpasswd` for hash updates.
- Integration role: Core artifact likely mutated by this test case, validating that `chgpasswd --root` writes hashes/aging data in the target root, not host `/etc`.
- Risks: Weak/legacy hash format (`$1$`) is acceptable for fixture realism but not production; inconsistent lock markers (`*` vs `!`) may affect tool behavior differences if tests are strict.
- Study notes: `lastchg` values are static historical day counts, suggesting deterministic fixture snapshots rather than runtime-generated account state.

