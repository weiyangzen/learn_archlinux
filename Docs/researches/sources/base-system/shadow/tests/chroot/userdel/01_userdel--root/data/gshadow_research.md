# Research: sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/data/gshadow

Source group: `group-004776-598c881e6b22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/data/group`
- **Purpose:** Baseline `/etc/group` fixture for a `userdel --root` chroot test; defines group namespace before deletion logic runs.
- **Important symbols/config:** Classic system groups (`root`, `daemon`, `sudo`, `nogroup`) with fixed GIDs; `crontab` (101) and `Debian-exim` (102) align with service users in passwd fixtures.
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and with `gshadow` group names.
- **Integration role:** Input state for group database rewriting when `userdel` updates/removes user memberships under alternate root.
- **Risks:** If a target user’s supplementary memberships are absent here, test may miss membership-cleanup behavior. GID/name drift vs `passwd` can cause false failures.
- **Study notes:** No explicit membership lists (4th field empty), so this case mostly validates account existence and structural consistency, not complex supplementary-group pruning.

### `sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/data/gshadow`
- **Purpose:** Companion secure group database fixture (`/etc/gshadow`) for the same chrooted `userdel` test.
- **Important symbols/config:** Group names mirror `group`; most passwords locked with `*`; `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Name-for-name alignment with `group` is critical; tools that touch both files expect synchronized entries.
- **Integration role:** Lets test validate that `userdel` path handling under `--root` does not desynchronize `group`/`gshadow`.
- **Risks:** Inconsistent group sets/order between `group` and `gshadow` can trigger parser/update edge cases unrelated to target behavior.
- **Study notes:** Empty admin/member fields indicate minimal fixture complexity; focus is file-pair integrity, not delegated group administration semantics.

### `sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/data/passwd`
- **Purpose:** `/etc/passwd` fixture containing system/service accounts plus a test account (`testsuite` UID/GID 424243) likely intended deletion target.
- **Important symbols/config:** `testsuite::424243:424243::/home:/bin/bash` has empty password field in passwd (shadow-style auth expected); service account `Debian-exim` maps to GID 102.
- **Dependencies:** Primary GIDs should exist in `group`; shadow-enabled systems expect corresponding `shadow` entries for password aging/auth state.
- **Integration role:** Primary identity source used by `userdel` to locate removable account and associated UID/GID references.
- **Risks:** `testsuite` appears in `passwd` but not in provided `shadow`, which may intentionally exercise missing-shadow handling, but can also mask unrelated failure modes if not intended.
- **Study notes:** Fixture resembles Debian-like defaults with one synthetic high-UID user to isolate destructive test effects from low system IDs.

### `sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/data/shadow`
- **Purpose:** `/etc/shadow` fixture for authentication/aging metadata during `userdel --root` operations.
- **Important symbols/config:** Most non-login/service accounts use `*`; `Debian-exim` is `!` (locked); root has an md5-crypt style hash (`$1$...`), indicating legacy hash format in fixture.
- **Dependencies:** Username set should track `passwd`; update/remove logic may touch both files.
- **Integration role:** Validates that account deletion under chroot updates shadow records safely and in sync with passwd mutations.
- **Risks:** Absence of `testsuite` shadow entry (present in passwd) is a key edge case; behavior may differ by implementation path (warn/continue/fail).
- **Study notes:** Aging fields are uniform (`0:99999:7`) for most entries, keeping this fixture focused on existence/removal semantics rather than expiration policy behavior.

