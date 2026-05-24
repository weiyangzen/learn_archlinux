# Research: sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/config/etc/gshadow

Source group: `group-006055-19ff73f2af95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for the `groupadd` negative-GID test case; provides a realistic preexisting group namespace before test actions run.
- **Important symbols/config:** Canonical system groups (`root`..`users`), service groups (`www-data`, `Debian-exim`), and sentinel `nogroup:x:65534:`. GID space is strictly non-negative in this baseline.
- **Dependencies:** Must stay consistent with [`.../config/etc/gshadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/config/etc/gshadow ) for group name parity; indirectly tied to primary GIDs used in [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/config/etc/passwd ).
- **Integration role:** Input state for `groupadd` behavior validation (likely ensuring negative GID creation is rejected and files remain valid).
- **Risks/study notes:** `nogroup` at `65534` is an edge-value anchor; tests around signed/unsigned handling should watch this boundary. No negative GID appears here, so negative-path stimulus is expected from test commands, not fixture data.

### `sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture to `/etc/group`, enabling group password/admin/member metadata checks during the same test.
- **Important symbols/config:** Nearly one-to-one group list with mostly `*` password fields; notable exceptions `crontab:x::` and `Debian-exim:x::`.
- **Dependencies:** Must remain name-synchronized with [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/config/etc/group ); tools like `groupadd`/`grpconv` can fail or behave differently if desynced.
- **Integration role:** Verifies group database updates don’t break gshadow consistency when an invalid (negative) GID operation is attempted.
- **Risks/study notes:** Mixed `*` vs `x` password markers may be intentional legacy realism; if test assertions are strict on exact file text, this heterogeneity is fragile.

### `sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/config/etc/passwd`
- **Purpose:** User account fixture providing primary GID references and typical system-account layout.
- **Important symbols/config:** Primary GIDs map to groups in `group` (e.g., `root:0`, `games:60`, `nobody:65534`, `Debian-exim:102`). Shell diversity (`/bin/sh`, `/bin/bash`, `/bin/false`) mirrors real systems.
- **Dependencies:** Relies on valid group IDs in [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/config/etc/group ); shadow passwords are externalized to [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/config/etc/shadow ).
- **Integration role:** Ensures test environment has coherent UID/GID identity data while group manipulation logic is exercised.
- **Risks/study notes:** If group IDs are altered in fixture evolution, passwd primary-GID references can silently drift and invalidate assumptions in unrelated test steps.

### `sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture paired with `/etc/passwd` for full NSS-like account realism in test runs.
- **Important symbols/config:** Locked/system entries mostly `*`; `Debian-exim:!` locked; `root` has an MD5-style hash (`$1$...`). Common aging tuple pattern `12977:0:99999:7`.
- **Dependencies:** Username parity with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupadd/12_groupadd_negative_GID/config/etc/passwd ) is required for toolchain consistency.
- **Integration role:** Usually not directly targeted by `groupadd`, but present so account tooling/tests run in a complete, realistic account database context.
- **Risks/study notes:** Contains real-looking hash material; even in test fixtures, teams may prefer obvious dummy hashes to avoid policy/security noise.

