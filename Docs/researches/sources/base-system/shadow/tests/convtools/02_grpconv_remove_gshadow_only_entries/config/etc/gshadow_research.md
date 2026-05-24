# Research: sources/base-system/shadow/tests/convtools/02_grpconv_remove_gshadow_only_entries/config/etc/gshadow

Source group: `group-005033-d1a709970548`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/convtools/02_grpconv_remove_gshadow_only_entries/config/etc/group`
- **Purpose**: Primary group database fixture for a `grpconv` test case. Acts as the authoritative group list the conversion tool should align `gshadow` against.
- **Important symbols/config**:
  - Format: `group_name:passwd_placeholder:gid:members`.
  - `users:x:100:foo` is a key membership record.
  - `foo:x:1000:` defines a real group for user `foo`.
- **Dependencies**:
  - Must be consistent with `gshadow` group names after conversion.
  - Cross-checks with `passwd` for user `foo` existence and group IDs.
- **Integration role**:
  - Baseline input used by convtools tests; expected to drive pruning of `gshadow` entries not present here.
- **Risks**:
  - Any unintended change in group names/GIDs can invalidate expected conversion behavior.
  - Membership mismatch (`users` has `foo` here, but not in initial `gshadow`) may affect assertions if test also checks member sync.
- **Study notes**:
  - This file appears to be the canonical set; test name suggests `gshadow` should be reduced to this name set.

### `sources/base-system/shadow/tests/convtools/02_grpconv_remove_gshadow_only_entries/config/etc/gshadow`
- **Purpose**: Secure group database fixture containing the pre-conversion state with intentional inconsistency.
- **Important symbols/config**:
  - Format: `group_name:encrypted_or_special_passwd:admins:members`.
  - Contains `bar:*::` even though `bar` is absent in `group` (critical anomaly for this test).
  - `crontab:x::` and `Debian-exim:x::` use `x` instead of `*` (intentional variety in password marker values).
- **Dependencies**:
  - Must be reconciled with `group` by `grpconv`.
  - Member/admin fields may be regenerated/synced from `group` membership.
- **Integration role**:
  - Main “dirty input” demonstrating `gshadow`-only entry cleanup behavior.
- **Risks**:
  - If implementation removes too aggressively, valid entries could be lost.
  - If implementation only appends and never prunes, `bar` persists and test should fail.
- **Study notes**:
  - `bar` is the obvious sentinel for “remove gshadow-only entries” behavior.

### `sources/base-system/shadow/tests/convtools/02_grpconv_remove_gshadow_only_entries/config/etc/passwd`
- **Purpose**: User account fixture supporting group/shadow conversion context.
- **Important symbols/config**:
  - Format: `user:passwd_placeholder:uid:gid:gecos:home:shell`.
  - Includes `foo:x:1000:1000::/home/foo:/bin/false`.
  - System/service accounts align with many system groups.
- **Dependencies**:
  - Linked with `shadow` by username.
  - Linked with `group` via primary GID and possible supplementary membership (`users` group member `foo`).
- **Integration role**:
  - Provides realistic NSS account context so conversion tools run under expected account/group relationships.
- **Risks**:
  - UID/GID drift versus `group` can introduce unrelated test failures.
- **Study notes**:
  - Presence of `foo` validates that membership references in `group` are not dangling.

### `sources/base-system/shadow/tests/convtools/02_grpconv_remove_gshadow_only_entries/config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture paired with `passwd`; mostly contextual for this grpconv test group.
- **Important symbols/config**:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a hash; many accounts use `*`; `Debian-exim` and `foo` use `!` (locked).
- **Dependencies**:
  - Must align one-to-one with `passwd` usernames.
- **Integration role**:
  - Keeps the fixture set coherent for shadow-utils tooling that may validate account databases together.
- **Risks**:
  - Username mismatches with `passwd` can cause setup/tooling failures unrelated to the gshadow-prune objective.
- **Study notes**:
  - Not directly about group conversion logic, but necessary for realistic and stable test environment.

