# Research: sources/base-system/shadow/src/useradd.c

Source group: `group-004548-ec245b727651`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/shadow/src/useradd.c](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/src/useradd.c)
- **Purpose:** Implements `useradd`: create local user account entries, optional user-private group, supplementary groups, home directory, mail spool, and optional SELinux/subid/tcb metadata.
- **Important symbols/config:**  
  - Global defaults (`def_group`, `def_home`, `def_shell`, `def_template`, `def_create_mail_spool`, `def_btrfs_subvolume_home`, `def_log_init`) loaded from `/etc/default/useradd` via `get_defaults()` / persisted by `set_defaults()`.  
  - CLI state booleans (`Dflg`, `mflg`, `Mflg`, `Uflg`, `Nflg`, `rflg`, etc.) parsed in `process_flags()`.  
  - Exit code contract (`E_UID_IN_USE`, `E_GRP_UPDATE`, `E_HOMEDIR`, `E_SE_UPDATE`, subid-specific codes).  
  - Core write path: `open_files()` -> `usr_update()` -> `close_files()`, with rollback-ish `fail_exit()`.
- **Dependencies:** `pwio/groupio/shadowio/sgroupio` for account DBs, `subordinateio` for `/etc/subuid` and `/etc/subgid`, `btrfs.h` for subvolume homes, SELinux hooks, `run_parts` pre/post hooks, `nscd`/`sssd` cache flush.
- **Integration role:** Primary account provisioning entrypoint in shadow suite; coordinates policy defaults (`login.defs`/`/etc/default/useradd`) with persistent identity stores and system hooks.
- **Risks:**  
  - Heavy global mutable state increases coupling and error-surface.  
  - Partial side effects remain possible (e.g., filesystem changes vs DB update timing) despite cleanup paths.  
  - `--prefix`/`--root` and SELinux interactions are branchy; misconfiguration can silently skip SELinux/subsystem behavior.  
  - Btrfs/home creation and mail creation rely on runtime FS/group conditions; warnings can mask incomplete setup.
- **Study notes:** Trace `main()` branches first (`-D` defaults mode vs real add), then follow lock lifecycle (`open_*`/`close_*`/`unlock_*`) and failure paths (`fail_exit`). Review `process_selinux = !chroot && !prefix` as a key behavioral switch.

## [sources/base-system/shadow/src/userdel.c](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/src/userdel.c)
- **Purpose:** Implements `userdel`: remove user from passwd/shadow, clean group memberships, optionally remove home/mail, optional SELinux/subid/tcb cleanup.
- **Important symbols/config:**  
  - Flags: `fflg` (`--force`), `rflg` (`--remove`), optional `Zflg`.  
  - Core mutators: `update_user()`, `update_groups()`, `remove_usergroup()`, `remove_mailbox()`, optional `remove_tcbdir()`.  
  - Exit codes include `E_USER_BUSY`, `E_HOMEDIR`, subid update codes.
- **Dependencies:** Same DB backends (`pwio`, `groupio`, `shadowio`, optional `sgroupio`, `subordinateio`), `run_parts` pre/post hooks, `btrfs` home removal path, SELinux mapping removal, cache flush via `nscd`/`sssd`.
- **Integration role:** Deprovisioning counterpart to `useradd`; enforces ownership/safety checks before destructive filesystem cleanup and identity removal.
- **Risks:**  
  - “Best effort” logged-in check (`user_busy`) can race with new sessions.  
  - `--force` bypasses ownership safety, increasing accidental deletion risk.  
  - Home/mail removal can partially fail after identity entries are already removed.  
  - User-group removal logic depends on current passwd scan and can be sensitive to concurrent edits.
- **Study notes:** Follow order in `main()`: lookup -> busy check -> open/lock -> DB removal -> optional file removal -> close/unlock. Focus on ownership guards (`is_owner`) and `USERGROUPS_ENAB` behavior.

## [sources/base-system/shadow/src/usermod.c](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/src/usermod.c)
- **Purpose:** Implements `usermod`: mutate existing account fields (name/uid/gid/home/shell/password aging/lock state/groups), optionally move home/mailbox and manage subid ranges.
- **Important symbols/config:**  
  - Flag matrix is broad (`-a/-G/-r`, `-l/-u/-g/-d/-m`, `-L/-U/-p`, `-v/-V/-w/-W/-S`, optional `-Z`).  
  - Data transformers: `new_pwent()`, `new_spent()`, `new_pw_passwd()`.  
  - Group sync logic split into `update_group_file()` / `update_gshadow_file()` with rename/member add/remove behavior.  
  - Subid range parsing via `getid_range()`, `prepend_range()`, `find_range()`.
- **Dependencies:** passwd/group/shadow I/O libs, optional gshadow/subid/SELinux/tcb, filesystem helpers (`copy_tree`, `remove_tree`, `chown_tree`, btrfs checks), lastlog/faillog handling, cache flush.
- **Integration role:** Central “in-place account evolution” tool; bridges identity DB updates with filesystem and ancillary logs.
- **Risks:**  
  - Very high option-interaction complexity; correctness depends on many exclusivity/normalization rules in `process_flags()`.  
  - Multi-stage mutations can produce mixed outcomes if later steps fail (e.g., DB updated but home move fails).  
  - Password lock/unlock path explicitly prevents empty-password unlock, but mixed shadow/non-shadow states remain delicate.
- **Study notes:** Read `process_flags()` validation and flag normalization first; then inspect staged execution in `main()` (`usr_update`, `grp_update`, subids, close, SELinux, move_home/mailbox, log migration).

## [sources/base-system/shadow/src/vipw.c](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/src/vipw.c)
- **Purpose:** Implements `vipw`/`vigr` editor wrapper for safe manual editing of passwd/group/shadow/gshadow (and per-user TCB shadow in TCB mode).
- **Important symbols/config:**  
  - `vipwedit()` is the core workflow: lock target DB -> create temp editable copy preserving metadata -> spawn editor -> detect changes -> backup + atomic rename -> unlock.  
  - Editor selection: `VISUAL` then `EDITOR` then `vi`.  
  - `-s` switches to shadow/gshadow; `-g`/binary name selects group mode; `-q` suppresses unchanged message.
- **Dependencies:** DB lock/unlock entry points (`pw_lock`, `gr_lock`, `spw_lock`, `sgr_lock`), temp file helper `fmkomstemp`, SELinux create context support, optional TCB privilege drop/gain and scratch area, `nscd`/`sssd` cache flush.
- **Integration role:** Administrative low-level maintenance tool for direct file edits with lock discipline and backup semantics.
- **Risks:**  
  - No built-in semantic validation after edit (comment notes missing `pwck/grpck` pass), so malformed edits can be committed.  
  - Uses `system()` with editor command string; environment-controlled editor adds operational/security caution.  
  - Complex job-control/tty handling around suspended editors can be fragile across terminal environments.
- **Study notes:** Focus on lock/backup/rename sequence and failure cleanup (`vipwexit`). Pay attention to consistency warning messages prompting edits of paired files (`passwd` vs `shadow`, `group` vs `gshadow`).

