# Research: sources/base-system/shadow/tests/subids/55_userdel_no_subuid/data/gshadow

Source group: `group-007197-20e9220fea50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/55_userdel_no_subuid/data/group`
- **Purpose:** Baseline `/etc/group` fixture for a `shadow` subids test scenario (`55_userdel_no_subuid`), representing a system-only account/group set.
- **Important symbols/config:** Standard `name:x:GID:members` format; mostly Debian-style system groups and GIDs (`root=0`, `users=100`, `nogroup=65534`), with sparse explicit members (for example `sys`/`adm`/`lp` include `root`).
- **Dependencies:** Must stay consistent with `gshadow` group names/GIDs and with `passwd` primary GIDs.
- **Integration role:** Input state for tools like `userdel` to validate account/group cleanup behavior without custom user groups/subid mappings.
- **Risks:** Fixture is distro-convention-sensitive (Debian numbering/layout). Any mismatch with sibling files can produce false failures unrelated to subid logic.
- **Study notes:** Check whether test assertions require preservation/removal of any shared groups after deletion attempts; this file defines the authoritative group namespace.

### `sources/base-system/shadow/tests/subids/55_userdel_no_subuid/data/gshadow`
- **Purpose:** Companion `/etc/gshadow` fixture mirroring `group`.
- **Important symbols/config:** `name:passwd:admins:members`; mostly `*` (no usable group password), with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Must mirror `group` entries one-for-one by group name; member/admin fields should align with membership expectations.
- **Integration role:** Ensures group-shadow metadata handling is exercised when account deletion happens.
- **Risks:** Desynchronization from `group` commonly causes parser or consistency errors that can mask the real subid test intent.
- **Study notes:** In this dataset, admin/member lists are mostly empty, so the test likely targets structural consistency more than membership mutation.

### `sources/base-system/shadow/tests/subids/55_userdel_no_subuid/data/passwd`
- **Purpose:** Baseline `/etc/passwd` fixture containing root + system/service accounts only.
- **Important symbols/config:** `name:x:UID:GID:gecos:home:shell`; no normal human user entries, shells largely `/bin/sh`, and service account examples (`Debian-exim` with `/bin/false`).
- **Dependencies:** UID/GID references must resolve against `group`; usernames must exist in `shadow`.
- **Integration role:** Primary account table for deletion logic under test; defines what identities exist before test actions.
- **Risks:** No obvious non-system target user in this snapshot means target account may be created dynamically by the harness; misunderstanding that can mislead manual debugging.
- **Study notes:** Verify harness setup steps for user creation/removal timing, since static fixture alone does not show a dedicated test user.

### `sources/base-system/shadow/tests/subids/55_userdel_no_subuid/data/shadow`
- **Purpose:** `/etc/shadow` credentials/aging fixture paired with `passwd`.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; root has an MD5-style hash (`$1$...`), most system users are `*` (disabled), `Debian-exim` is `!` (locked).
- **Dependencies:** Must stay username-synchronized with `passwd`; aging fields are uniform (`0:99999:7`) for most entries.
- **Integration role:** Lets deletion flows update/remove secure account records consistently with passwd changes.
- **Risks:** Credential marker semantics (`*` vs `!`) differ; tests may implicitly rely on that distinction if auth-state checks are present.
- **Study notes:** For this work item’s theme, shadow content is mostly control data; key check is whether userdel touches only expected records.

### `sources/base-system/shadow/tests/subids/55_userdel_no_subuid/data/subgid`
- **Purpose:** Empty subordinate GID mapping file fixture.
- **Important symbols/config:** No entries at all (true empty file).
- **Dependencies:** Relevant to subid-aware account-management paths; expected companion behavior with other account databases during deletion.
- **Integration role:** Core edge condition for this case: deletion should succeed/behave correctly when no subgid allocations exist to clean up.
- **Risks:** Empty-file handling bugs (treating empty as missing, newline sensitivity, parser edge cases) can cause false negatives.
- **Study notes:** Confirm whether test distinguishes “empty file exists” from “file absent”; this fixture explicitly models the former.

