# Research: sources/base-system/shadow/tests/cktools/grpck/05_grpck_missing_field_group_keep/config/etc/gshadow

Source group: `group-004852-e9243cc82cdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/05_grpck_missing_field_group_keep/config/etc/group`
- **Purpose:** Primary malformed fixture for `grpck` in the `missing_field_group_keep` scenario.
- **Important symbols/config:** Standard Debian-like system group entries plus `foo:x` as the key anomaly. `foo:x` is missing required trailing fields (at least GID, and member list), so the record is structurally incomplete for `/etc/group` format.
- **Dependencies:** Must align with `gshadow` group names; many GIDs correspond to `passwd` users’ primary GIDs.
- **Integration role:** Drives the test’s core condition: group-file parse/validation failure on a missing field while other entries remain normal.
- **Risks:** If parser behavior differs by build/options, additional warnings may appear and obscure the intended single failure. Any auto-fix mode could mutate this line and change expected outputs.
- **Study notes:** `/etc/group` expects colon-separated fields with stable arity; malformed tail entries are a classic boundary case for line-oriented parsers.

### `sources/base-system/shadow/tests/cktools/grpck/05_grpck_missing_field_group_keep/config/etc/gshadow`
- **Purpose:** Companion secure group database to keep group-name synchronization mostly valid.
- **Important symbols/config:** Most entries are `*::` style (locked/no admins/no members). `foo:*::` is present and structurally complete, unlike its `/etc/group` counterpart.
- **Dependencies:** Name-level coupling to `/etc/group`; `grpck` commonly cross-checks consistency between these two files.
- **Integration role:** Helps isolate the defect to `/etc/group` field structure rather than a missing `gshadow` group entry.
- **Risks:** Mixed password markers (`*` vs `x`) may trigger extra diagnostics in stricter checks, depending on tool semantics.
- **Study notes:** `gshadow` line arity is also fixed; this file appears intentionally valid to avoid confounding the target failure.

### `sources/base-system/shadow/tests/cktools/grpck/05_grpck_missing_field_group_keep/config/etc/passwd`
- **Purpose:** Baseline account database for the test environment.
- **Important symbols/config:** System users map to many group GIDs; `foo:x:1000:1000:::/bin/false` introduces a non-login user with primary GID 1000.
- **Dependencies:** Cross-relates with `/etc/group` via primary GID references; also paired with `/etc/shadow` for account completeness.
- **Integration role:** Reduces unrelated account-level noise so `grpck` behavior can focus on group-file integrity.
- **Risks:** Some group/user mismatches can produce secondary warnings in certain validation paths, depending on how strictly membership/ownership is checked.
- **Study notes:** Presence of `foo` user does not repair malformed `foo` group syntax; structure errors are independent of user existence.

### `sources/base-system/shadow/tests/cktools/grpck/05_grpck_missing_field_group_keep/config/etc/shadow`
- **Purpose:** Password-aging/auth companion for `passwd`, completing the fixture set.
- **Important symbols/config:** Locked/service-style entries (`*` or `!`) dominate; includes `foo:!` and `Debian-exim:!`.
- **Dependencies:** One-to-one username alignment with `/etc/passwd`.
- **Integration role:** Keeps account auth metadata coherent so group-check tests are not derailed by missing shadow entries.
- **Risks:** Minimal direct impact on `grpck`; risk is mostly indirect (unexpected global account consistency checks in harness scripts).
- **Study notes:** This file looks intentionally routine; no obvious malformed records, supporting isolation of the `/etc/group` missing-field condition.

