# Research: sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config/etc/gshadow

Source group: `group-004673-bd6f40862ec7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config/etc/group`
**Purpose:** Baseline `/etc/group` fixture for the chrooted `chpasswd --root` PAM test, defining group names and stable GIDs.

**Important symbols/configuration:**
- Format: `group_name:x:GID:member_list`.
- Mostly classic Debian-like system groups (`root`, `daemon`, `adm`, `sudo`, `shadow`, etc.).
- Contains test-relevant service groups like `crontab` (101) and `Debian-exim` (102).
- Member lists are empty, so membership is driven primarily by primary GID in `/etc/passwd`.

**Dependencies:** Must stay consistent with `/etc/gshadow` group names and with GIDs referenced in `/etc/passwd`.

**Integration role:** Provides NSS/group resolution context while PAM + shadow tools operate inside test chroot.

**Risks:**  
- Any name/GID drift vs `/etc/gshadow` or `/etc/passwd` can break account/group resolution in tests.
- Debian-specific IDs may reduce portability if reused outside this fixture context.

**Study notes:** Verify whether test assertions depend on exact numeric GIDs or only group presence.

---

### `sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config/etc/gshadow`
**Purpose:** Secure group database fixture paired with `/etc/group` for the same chroot test environment.

**Important symbols/configuration:**
- Format: `group_name:password_field:admins:members`.
- Most entries use `*` in password field (no usable group password).
- `crontab` and `Debian-exim` use `x`, indicating shadowed/managed group-password semantics.

**Dependencies:** One-to-one name alignment with `/etc/group` is required; tools that validate group security state may consult this file.

**Integration role:** Completes group-account model so PAM/shadow tooling sees realistic secure group metadata.

**Risks:**  
- Inconsistency with `/etc/group` can cause failures in group-related checks.
- Mixed `*`/`x` semantics can be confusing if tests assume one policy.

**Study notes:** Check whether this specific test actually exercises group-password behavior or just needs structural presence.

---

### `sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config/etc/passwd`
**Purpose:** User account identity fixture for chroot test execution.

**Important symbols/configuration:**
- Format: `user:x:UID:GID:GECOS:home:shell`.
- `x` means password hashes are expected in `/etc/shadow`.
- `root` is `UID 0`, shell `/bin/bash`.
- Service/system users mostly non-interactive (`/bin/sh`, `/bin/false`, `/nonexistent` homes).

**Dependencies:**  
- UID/GID mappings depend on `/etc/group`.
- Password/auth state depends on `/etc/shadow`.
- Consumed via libc NSS and PAM-aware account checks during `chpasswd` test flow.

**Integration role:** Defines account namespace that `chpasswd` and PAM operate on under `--root`.

**Risks:**  
- Missing or mismatched GIDs/names across files can produce auth/account lookup errors.
- Service account shells/homes may affect behavior if tests unexpectedly invoke login semantics.

**Study notes:** Confirm whether the test targets only `root` password mutation or also validates non-root account invariants.

---

### `sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config/etc/shadow`
**Purpose:** Credential/aging fixture backing `/etc/passwd` for PAM-authenticated password update tests.

**Important symbols/configuration:**
- Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has an MD5-crypt hash (`$1$...`) with aging fields `12991:0:99999:7`.
- Most system users use `*` (no password login).
- `Debian-exim` uses `!` (locked account).

**Dependencies:** Must align user names with `/etc/passwd`; directly read/updated by shadow suite and consulted by PAM modules.

**Integration role:** Primary file likely asserted by `chpasswd` test (before/after hash update, especially for `root` under PAM + chroot).

**Risks:**  
- MD5 hash format is weak by modern standards, though common in legacy test fixtures.
- Aging fields are static/old; time-sensitive logic could behave unexpectedly if a test depends on current dates.
- Any parser mismatch on lock markers (`*` vs `!`) can alter auth behavior.

**Study notes:** Inspect test expectations for exact hash algorithm/output and whether PAM policy upgrades hash scheme during password change.

