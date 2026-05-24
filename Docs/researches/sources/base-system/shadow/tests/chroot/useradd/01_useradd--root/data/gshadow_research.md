# Research: sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/data/gshadow

Source group: `group-004748-71a24b5af0ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/data/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/data/group)
- **Purpose:** Seed `/etc/group` fixture for `useradd --root` chroot tests.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, etc.), plus test-relevant groups: `myuser:x:424242:` and `foo:x:1000:`.
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Baseline group database that `useradd` reads/updates inside test root.
- **Risks:** UID/GID assumptions are baked in; changing IDs/order can break deterministic assertions.
- **Study notes:** Format is `name:passwd:GID:members`; members are empty for all entries here.

### [sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/data/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/data/gshadow)
- **Purpose:** Seed `/etc/gshadow` companion fixture for secure group metadata.
- **Important symbols/config:** Mostly `*`-locked group passwords; explicit variants include `crontab:x::`, `Debian-exim:x::`, `myuser:x::`, `foo:!::`.
- **Dependencies:** Name-level parity with `group` is critical for shadow-utils behavior.
- **Integration role:** Validates that group-shadow handling works in chrooted `useradd` flows.
- **Risks:** `*`, `x`, `!` have different lock/placeholder semantics; incorrect expectations can cause false test failures.
- **Study notes:** Format is `name:passwd:admins:members`; admin/member lists are empty across fixture.

### [sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/data/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/data/passwd)
- **Purpose:** Seed `/etc/passwd` fixture with system and test accounts.
- **Important symbols/config:**  
  - `myuser:x:424242:424242::/home/:/bin/sh`  
  - `testsuite::424243:424243::/home:/bin/bash` (empty passwd field)  
  - `foo:x:1000:1000::/home/foo:` (empty shell field)
- **Dependencies:** Must align with `group` (GIDs) and `shadow` (password-aging records).
- **Integration role:** Input state for verifying account creation/modification under `--root`.
- **Risks:** Nonstandard/edge entries (empty shell/password field) are useful for coverage but fragile if parsers/expectations change.
- **Study notes:** Format is `name:passwd:UID:GID:GECOS:home:shell`; this fixture mixes normal and edge-case records.

### [sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/data/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/chroot/useradd/01_useradd--root/data/shadow)
- **Purpose:** Seed `/etc/shadow` fixture for password hashes and aging behavior.
- **Important symbols/config:**  
  - Real hashes for `root` and `myuser` (`$1$...`, MD5-crypt style).  
  - Locked accounts via `*` or `!`.  
  - `foo:!:@TODAY@:0:99999:7:::` uses `@TODAY@` placeholder for dynamic date substitution.
- **Dependencies:** Must correspond to usernames in `passwd`; test harness likely replaces `@TODAY@`.
- **Integration role:** Enables deterministic checks of `useradd` effects on shadow aging fields in chroot.
- **Risks:** If `@TODAY@` substitution is skipped, parsing/expected comparisons fail; hash algorithm assumptions may become outdated.
- **Study notes:** Format is `name:hash:lastchg:min:max:warn:inactive:expire:flag`; here mostly defaults (`0/99999/7`) are used.

