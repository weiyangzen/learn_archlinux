# Research: sources/base-system/shadow/tests/chroot/groupadd/01_groupadd--root/config/etc/gshadow

Source group: `group-004690-d7b0dced0a68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
- Baseline group database fixture for `groupadd --root` chroot test.
- Provides a realistic pre-existing namespace of system and regular groups.

**Important symbols/config**
- Standard `/etc/group` format: `group_name:passwd_placeholder:GID:members`.
- Dense low-ID system groups (`0..102`) plus `nogroup` at `65534`.
- Includes `crontab` and `Debian-exim` near the test boundary IDs.

**Dependencies**
- Must stay aligned with `config/etc/gshadow` group name set.
- GID references should match primary GIDs used in `config/etc/passwd`.

**Integration role**
- Input state that `groupadd` reads/writes inside the chroot target given by `--root`.
- Lets test assert correct next-GID selection, collision handling, and file update semantics.

**Risks**
- Any mismatch with `gshadow` can cause tool behavior differences or noisy failures.
- Changing GID ordering/content can alter expected allocation behavior in tests.

**Study notes**
- Track which GID ranges are already occupied before evaluating expected `groupadd` output.
- Note this fixture resembles Debian defaults, useful for distro-realistic behavior.

---

### `config/etc/gshadow`
**Purpose**
- Shadowed group database fixture paired with `/etc/group` for secure group metadata.

**Important symbols/config**
- `/etc/gshadow` format: `group_name:encrypted_passwd:admins:members`.
- Most entries use `*` (locked/no password use); `crontab` and `Debian-exim` use `x`.
- Empty admin/member fields across all groups in this baseline.

**Dependencies**
- Group names should correspond 1:1 with `/etc/group`.
- `groupadd` updates should keep both files synchronized.

**Integration role**
- Validates that chrooted group operations maintain shadow-group consistency, not just `/etc/group`.

**Risks**
- Divergence from `/etc/group` can break assumptions in account-management tooling.
- `*` vs `x` semantics may affect edge-case behavior if tests inspect password markers.

**Study notes**
- When reviewing test outcomes, check both created record presence and field defaults in `gshadow`.

---

### `config/etc/passwd`
**Purpose**
- Baseline user account database fixture for chroot test environment.

**Important symbols/config**
- `/etc/passwd` format: `user:passwd_placeholder:UID:GID:GECOS:home:shell`.
- Contains core system users and service accounts; `nobody` at `65534`.
- `Debian-exim` user exists with UID/GID `102`.

**Dependencies**
- Primary GIDs here should exist in `/etc/group`.
- Password placeholders (`x`) correspond to entries in `/etc/shadow`.

**Integration role**
- Provides realistic account/group linkage context while testing group creation in isolated root.
- Helps ensure new group creation does not break existing UID/GID mappings.

**Risks**
- Missing or inconsistent GID targets can produce misleading failures unrelated to `groupadd`.
- Service-account IDs near tested ranges may influence assumptions about “free” IDs.

**Study notes**
- Cross-check UID/GID pairs before interpreting allocation logic failures as `groupadd` bugs.

---

### `config/etc/shadow`
**Purpose**
- Baseline secure password/aging database fixture complementing `/etc/passwd`.

**Important symbols/config**
- `/etc/shadow` format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has an MD5-crypt style hash (`$1$...`); most system accounts are locked with `*`.
- `Debian-exim` uses `!` (explicitly disabled login).

**Dependencies**
- Username set should match `/etc/passwd`.
- Password placeholders in `/etc/passwd` rely on this file for actual auth state.

**Integration role**
- Not directly edited by `groupadd`, but part of coherent chroot account fixture.
- Ensures test root resembles a valid Unix account database set.

**Risks**
- If user lists diverge from `/etc/passwd`, unrelated account parsing issues may contaminate test results.
- Old hash scheme on `root` is fine for fixture realism but should not be treated as security guidance.

**Study notes**
- For this work item, treat `/etc/shadow` mainly as structural consistency data, not groupadd target data.

