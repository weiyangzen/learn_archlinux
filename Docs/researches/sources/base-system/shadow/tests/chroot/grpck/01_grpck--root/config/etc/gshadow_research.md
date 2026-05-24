# Research: sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config/etc/gshadow

Source group: `group-004705-d8de9ee30619`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config/etc/group)
- **Purpose:** Group database fixture for a chrooted `grpck` test (`--root` scenario), providing canonical `name:passwd:GID:members` records.
- **Important symbols/config:** Mostly `x` in password field (shadowed group password convention), fixed low/system GIDs (`0..102`, plus `65534`), empty member lists across entries.
- **Dependencies:** Must stay aligned with `gshadow` group names; GIDs should satisfy primary GIDs referenced from `passwd`.
- **Integration role:** Baseline structural input that `grpck` validates for syntax, duplicate names/GIDs, and cross-file coherence in the test root.
- **Risks:** Distro-specific account set (notably `Debian-exim`) can make fixture assumptions non-portable; empty members means this fixture does not exercise supplementary-group parsing edge cases.
- **Study notes:** Compare one-to-one name coverage with `gshadow`; verify every `passwd` primary GID exists here (including `102`, `65534`).

### [/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config/etc/gshadow)
- **Purpose:** Shadow-group companion fixture (`group:passwd:admins:members`) used for consistency checks with `group`.
- **Important symbols/config:** Most password fields are `*` (non-usable/locked style); `crontab` and `Debian-exim` use `x`; admins/members columns are empty for all groups.
- **Dependencies:** Group names must match `/etc/group`; semantics interact with `gpasswd`/group password handling logic in shadow tools.
- **Integration role:** Supplies the “secure side” of group metadata so `grpck` can verify synchronized entries across both files under chroot.
- **Risks:** Mixed `*` vs `x` values may encode edge behavior intentionally, but can confuse maintainers if undocumented; no admin/member examples means limited coverage of privileged group-maintenance paths.
- **Study notes:** Confirm whether this test expects permissive handling of both `*` and `x`; check that line ordering stays stable with `group` if test harness does direct diffs.

### [/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config/etc/passwd)
- **Purpose:** User-account fixture (`name:passwd:UID:GID:GECOS:home:shell`) for the same chroot test environment.
- **Important symbols/config:** Password placeholder `x`; service accounts with non-login shells (`/bin/false` for `Debian-exim`); `nobody`/`65534`; primary GIDs map into `group`.
- **Dependencies:** Cross-checks against `group` (primary GID existence) and `shadow` (same usernames).
- **Integration role:** Provides identity-side context that group-check tooling may consult when validating account/group consistency.
- **Risks:** Only system/service accounts present, so no realistic human-user supplementary group patterns; historical paths/shells may drift from modern distro defaults.
- **Study notes:** Validate username parity with `shadow` and ensure no orphan primary GIDs (e.g., `60`, `102`, `65534`).

### [/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config/etc/shadow)
- **Purpose:** Secure password/aging fixture (`name:hash:lastchg:min:max:warn:inactive:expire:reserved`) paired with `passwd`.
- **Important symbols/config:** `root` has a real hash (`$1$...`, MD5-crypt style), many service accounts use `*` (locked), `Debian-exim` uses `!` (explicitly disabled), common aging tuple `12977:0:99999:7`.
- **Dependencies:** Must maintain strict username alignment with `passwd`; interpreted by shadow-utils account validation codepaths.
- **Integration role:** Completes the chroot account database so tests can run with realistic passwd/shadow coupling while focusing on group-check behavior.
- **Risks:** Embedded real hash (even test-only) can trigger policy/tooling concerns; legacy hash scheme may be flagged by modern security checks.
- **Study notes:** Check whether tests rely on exact aging values versus only parse validity; confirm all `passwd` users are present and uniquely defined here.

