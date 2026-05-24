# Research: sources/base-system/shadow/man/useradd.8.xml

Source group: `group-004464-45ff8f4f6c50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/man/shadow.3.xml`
- **Purpose:** Man page for `libshadow`-style APIs that read/write `/etc/shadow` entries and coordinate locking for safe updates.
- **Important symbols/config:** `struct spwd` fields (`sp_namp`, `sp_pwdp`, aging/expiry fields, `sp_flag`), APIs `getspent/getspnam/fgetspent/sgetspent/putspent/setspent/endspent/lckpwdf/ulckpwdf`.
- **Dependencies:** `<shadow.h>`, `FILE*` stdio streams, shadow locking internals (`pw_lock`, `spw_lock`), privileged access to `/etc/shadow`.
- **Integration role:** Defines the contract consumed by account-management tools (`passwd`, `useradd`, `usermod`, `chage`, etc.) for parsing and mutating secure password metadata.
- **Risks:** Returns `NULL` for both EOF and error (easy to mis-handle); lock timeout behavior (15s total) can cause update failure under contention; docs show `getspname` once in prose (likely typo vs `getspnam`).
- **Study notes:** Treat this as authoritative field semantics for shadow aging math (days since Unix epoch) and locking expectations before file writes.

### `sources/base-system/shadow/man/shadow.5.xml`
- **Purpose:** File-format specification for `/etc/shadow` (9 colon-separated fields) including password and aging semantics.
- **Important symbols/config:** Password field states (`empty`, `!`, `*`, valid `crypt(3)` hash), aging fields (`lastchg`, `min`, `max`, `warn`, `inactive`), account expiry field and reserved final field.
- **Dependencies:** `/etc/passwd` account linkage, `crypt(3)` hash interpretation, tools reading both passwd and shadow DBs.
- **Integration role:** Baseline schema for all shadow-utils and authentication components that enforce password aging and lock/expiry behavior.
- **Risks:** Ambiguous/unsafe values (`0` for account expiry), empty fields disable controls, non-crypt strings block UNIX password auth but may still allow alternate auth methods.
- **Study notes:** Distinguish password expiry from account expiry; this distinction drives tool behavior and incident triage.

### `sources/base-system/shadow/man/su.1.xml`
- **Purpose:** User command reference for `su` user switching, shell invocation, environment handling, and exit status behavior.
- **Important symbols/config:** Options `-`, `-l`, `-m/-p`, `-c`, `-s`; environment reset/copy rules; login.defs entities (`ENV_PATH`, `ENV_SUPATH`, `SU_WHEEL_ONLY`, `SULOG_FILE`, `SYSLOG_SU_ENAB`, etc.) with PAM/no-PAM conditional text.
- **Dependencies:** `/etc/passwd`, `/etc/shadow`, `/etc/login.defs`, `/etc/shells`, PAM modules (or no-PAM path), syslog/sulog controls.
- **Integration role:** Documents how identity transitions are mediated and audited; links policy knobs in `login.defs` to runtime behavior.
- **Risks:** `--preserve-environment` can retain risky env state; restricted-shell exceptions differ for root vs non-root; `-c` has no controlling TTY (breaks interactive commands, avoids TTY hijack).
- **Study notes:** Option parsing nuances matter (`-` position rules and `--` handling); map docs to implementation paths for PAM vs non-PAM builds.

### `sources/base-system/shadow/man/suauth.5.xml`
- **Purpose:** Rule format for `/etc/suauth`, a fine-grained authorization layer for `su`.
- **Important symbols/config:** Rule syntax `to-id:from-id:ACTION`; selectors `ALL`, `ALL EXCEPT`, `GROUP`; actions `DENY`, `NOPASS`, `OWNPASS`; first-match-wins processing.
- **Dependencies:** `su(1)` invocation path, `/etc/group` membership resolution, syslog (`AUTH`/`ERR`) for parser errors.
- **Integration role:** Optional policy file enabling per-source/per-target su constraints beyond standard password checks.
- **Risks:** Parser is intentionally strict (whitespace/token sensitivity); ordering mistakes can silently change policy outcome; syntax errors can degrade expected controls.
- **Study notes:** Treat file order as policy priority; test with representative users/groups after any change.

### `sources/base-system/shadow/man/subgid.5.xml`
- **Purpose:** Defines subordinate GID delegation model and `/etc/subgid` format for user namespaces.
- **Important symbols/config:** `nsswitch.conf` `subid` source selection (`files` or plugin `libsubid_$value.so`), fallback to files, triplet format `login-or-uid:start_gid:count`.
- **Dependencies:** `/etc/nsswitch.conf`, `/etc/subgid`, `newgidmap`, namespace tooling, and user-management tools creating entries when file backend is active.
- **Integration role:** Core contract for delegating GID ranges used by container/rootless workflows and user namespace mappings.
- **Risks:** Large files cause parsing overhead; doc warns name-based entries are slower than UID-based entries (up to 20x difference).
- **Study notes:** Backend choice (files vs plugin) affects where provisioning writes happen (`useradd/newusers/usermod` behavior is backend-dependent).

### `sources/base-system/shadow/man/subuid.5.xml`
- **Purpose:** Parallel to `subgid.5`, but for subordinate UID delegation via `/etc/subuid`.
- **Important symbols/config:** Same `subid` delegation source model, plugin naming `libsubid_$value.so`, format `login-or-uid:start_uid:count`.
- **Dependencies:** `/etc/nsswitch.conf`, `/etc/subuid`, `newuidmap`, namespace-aware account tooling.
- **Integration role:** Enables unprivileged user namespace UID mappings; foundational for rootless containers.
- **Risks:** Same scalability/performance caveat for very large mapping files; backend mismatch can lead to absent expected entries.
- **Study notes:** Keep subuid/subgid policy and allocation strategy aligned to avoid partial namespace capability.

### `sources/base-system/shadow/man/sulogin.8.xml`
- **Purpose:** Single-user mode authentication tool, typically invoked by `init` before maintenance shell access.
- **Important symbols/config:** Optional `tty-device` argument; control flow (`root` password opens session, EOF proceeds to normal boot); no-PAM config entities `ENV_HZ`, `ENV_TZ`.
- **Dependencies:** `init`/`inittab` wiring, `/etc/passwd`, `/etc/shadow`, console/tty availability.
- **Integration role:** Recovery/maintenance gate in boot pipeline, replacing direct `/bin/sh` single-user entry on configured systems.
- **Risks:** Availability/security depends on init integration correctness; limited environment in single-user mode can affect troubleshooting assumptions.
- **Study notes:** Operationally important for break-glass flows; verify distro/init-system specific activation path.

### `sources/base-system/shadow/man/useradd.8.xml`
- **Purpose:** Comprehensive reference for creating users and editing `useradd` defaults (`-D`) with modern options.
- **Important symbols/config:** Broad option surface (`-m/-M`, `-g/-G/-N/-U`, `-r/-F`, `-K`, `-R/-P`, SELinux flags, Btrfs subvolume home option, run-parts hooks). Config entities include UID/GID ranges, password aging defaults, subid ranges, `CREATE_HOME`, `UMASK`, etc.
- **Dependencies:** `/etc/passwd`, `/etc/shadow`, `/etc/group` (+optional `/etc/gshadow`), `/etc/default/useradd`, `/etc/login.defs`, `/etc/skel`, optional subid files, SELinux `semanage`, filesystem capabilities (Btrfs, ACL/xattr).
- **Integration role:** Primary account-provisioning entrypoint; coordinates identity DB updates, home creation, default policy application, and optional extension hooks.
- **Risks:** CLI `-p` leaks hash via process list; `--badname` weakens naming policy; filesystem detection failures for `--btrfs-subvolume-home` are fatal (`E_HOMEDIR` 12); cross-root modes (`-R/-P`) have verification/security limitations.
- **Study notes:** Newer docs include hook directories (`/etc/shadow-maint/useradd-*.d/*`) and Btrfs-specific behavior; track implementation parity in code review.

### `sources/base-system/shadow/man/userdel.8.xml`
- **Purpose:** User deletion command reference, including account file edits and optional home/mail cleanup.
- **Important symbols/config:** Key options `-r`, `-f`, `-R/-P`, `-Z`; login.defs knobs (`MAIL_DIR`, `USERDEL_CMD`, `USERGROUPS_ENAB`, TCB settings).
- **Dependencies:** `/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/login.defs`, optional subid files, SELinux mapping cleanup, run-parts hooks (`userdel-pre.d/post.d`).
- **Integration role:** Deprovisioning path ensuring account DB consistency and optional artifact cleanup.
- **Risks:** `--force` can leave inconsistent state; active processes block normal deletion; non-home filesystem artifacts are not automatically cleaned; group auto-removal under `USERGROUPS_ENAB` can create edge cases.
- **Study notes:** Exit codes clearly separate DB update failures vs existence/login-state issues; hook scripts can enforce org-specific teardown policy.

### `sources/base-system/shadow/man/usermod.8.xml`
- **Purpose:** User account mutation interface for identity fields, groups, password/account status, IDs, home relocation, subids, and SELinux mapping.
- **Important symbols/config:** Option families: identity (`-l/-u/-g/-G/-a/-r`), home/shell (`-d/-m/-s`), password/account state (`-L/-U/-p/-e/-f`), subid range edits (`-v/-V/-w/-W/-S`), chroot/prefix (`-R/-P`), SELinux (`-Z/--selinux-range`).
- **Dependencies:** passwd/shadow/group DBs, optional gshadow/subid files, login.defs defaults, SELinux `semanage`, filesystem ownership/ACL/xattr operations for moves.
- **Integration role:** Central lifecycle tool for post-provision account changes and namespace delegation maintenance.
- **Risks:** UID/GID/home changes require process quiescence; partial automatic ownership fixes only inside qualifying home directory; `-p` exposure risk; subid add/del intentionally bypasses SUB_* bounds validation.
- **Study notes:** Subid operations have deterministic order (deletions before additions); safety checks for special homes (e.g., `/`) are explicit and important.

### `sources/base-system/shadow/man/vipw.8.xml`
- **Purpose:** Safe interactive editing wrapper for passwd/group and shadow/gshadow databases with lock management.
- **Important symbols/config:** Commands `vipw` and `vigr`; options `-s`, `-g`, `-p`, `-q`, `-R`, conditional `-u` (TCB); editor selection precedence `VISUAL` > `EDITOR` > `vi`.
- **Dependencies:** Account DB files, lock mechanisms, environment variables, optional TCB configuration (`USE_TCB`).
- **Integration role:** Manual emergency/admin editing path designed to reduce corruption risk versus direct file edits.
- **Risks:** Manual edits still risk semantic inconsistencies despite locking; editor env vars may invoke unexpected binaries; chroot mode has SELinux limitations.
- **Study notes:** Useful as the “human override” tool in incident response; lock semantics make it safer than direct editor use on `/etc/*` account files.

