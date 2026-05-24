# Research: sources/base-system/shadow/tests/usertools/usermod/49_usermod_change_gid+move_homedir_other_device/usermod.test

Source group: `group-008208-3da0f055f58f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config.txt](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/49_usermod_change_gid+move_homedir_other_device/config.txt)
- **Purpose:** Declares the initial fixture state for the test: user `foo` exists with UID `1000` and home `/home/foo`.
- **Important symbols/config:** Encodes baseline identity/home assumptions consumed by the test harness (`change_config`/expected account files).
- **Dependencies:** Relies on common test framework behavior to materialize this declared state before `usermod.test` runs.
- **Integration role:** Serves as precondition input for a targeted regression/behavior test of `usermod -m -d ... -g ...`.
- **Risks:** Minimal by itself; if fixture interpretation changes in harness code, test intent can silently drift.
- **Study notes:** This file is declarative only; all behavioral assertions live in `usermod.test` and its expected output files.

### [usermod.test](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/usermod/49_usermod_change_gid+move_homedir_other_device/usermod.test)
- **Purpose:** Verifies `usermod` can move a home directory across a different mount device (`mount --bind /home /tmp/home`) while changing primary GID (`-g 1001`) and preserving/adjusting ownership/link semantics.
- **Important symbols/configuration:**
  - `set -e` for fail-fast behavior.
  - `save_config`, `change_config`, `restore_config` from common harness.
  - Exit `trap` cleans account files and filesystem state (`/home/foo`, `/home/foo2`, `/tmp/home` mountpoint).
  - Test action: `usermod -m -d /tmp/home/foo2 -g 1001 foo`.
  - Assertions against golden files via `compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
  - Filesystem checks via `stat`, `diff`, and inode comparisons for hardlinks.
- **Dependencies:**
  - Shell + coreutils (`stat`, `diff`, `ln`, `mknod`, `mount`, `umount`, `chown`, `chgrp`).
  - Privileged operations (mount, mknod, editing system account DBs) imply root-capable test environment.
  - Common harness scripts in `../../../common/`.
- **Integration role:** One scenario in Shadow’s usermod test matrix focusing on cross-device move + group change + metadata correctness.
- **Risks / gaps:**
  - Hardlink-to-outside-home behavior check is explicitly marked **NOT IMPLEMENTED** (assertion commented), leaving a known coverage hole.
  - Uses real global paths (`/home`, `/etc`, `/tmp/home`), so isolation depends heavily on harness/environment.
  - Trap runs on exit status `0` signal too; cleanup logic must remain robust to partial setup.
- **Study notes:**
  - The test intentionally creates mixed ownership (`root`-owned/chgrp-root files, hardlinks, symlink, device node) to validate nuanced ownership migration behavior.
  - `stat` snapshot comparison (`data/home_ls-a`) is the central content/metadata oracle after move.

