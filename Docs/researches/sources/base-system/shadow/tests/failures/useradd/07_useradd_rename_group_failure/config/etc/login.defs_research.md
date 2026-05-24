# Research: sources/base-system/shadow/tests/failures/useradd/07_useradd_rename_group_failure/config/etc/login.defs

Source group: `group-005487-cb4daded2e29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `config/etc/group`
**Purpose**
- Provides the group database fixture for the `useradd` failure test case `07_useradd_rename_group_failure`.

**Important symbols/configuration**
- Standard system groups with fixed low GIDs (`root:0`, `daemon:1`, etc.).
- `users:x:100` establishes a non-system baseline group.
- `nogroup:x:65534` maps to the high “nobody-style” GID.
- Includes service groups like `crontab:101` and `Debian-exim:102`.

**Dependencies**
- Read by shadow tools (`useradd`, `groupadd`, `groupmod`) and NSS/group lookup logic.
- Consistency expected with `/etc/gshadow` and `/etc/passwd` primary GIDs.

**Integration role**
- Acts as the authoritative visible group map during the rename-group failure path.
- Likely used to trigger collision/rename constraints in the test scenario.

**Risks**
- Any mismatch with `gshadow` can produce unrelated failures and mask intended behavior.
- Existing names/GIDs may accidentally make rename operations succeed/fail for the wrong reason.

**Study notes**
- Compare with expected post-failure state to confirm rollback behavior.
- Track whether `useradd` attempts group creation/rename when `USERGROUPS_ENAB` is enabled.

---

### FILE: `config/etc/gshadow`
**Purpose**
- Secure group-shadow companion fixture for the same failure scenario.

**Important symbols/configuration**
- Most entries use `*` in password field (group password effectively disabled).
- `crontab:x::` and `Debian-exim:x::` are notable deviations from `*`.
- Empty admin/member lists across all groups.

**Dependencies**
- Must stay name-aligned with `/etc/group`.
- Parsed by shadow utilities during group operations and validation.

**Integration role**
- Ensures group metadata updates touch both public (`group`) and shadow (`gshadow`) stores.
- Relevant to failure semantics if rename/update is partial.

**Risks**
- Divergence from `/etc/group` is a common source of hard-to-diagnose test failures.
- `x` vs `*` semantics may influence edge behavior in some tooling paths.

**Study notes**
- Verify the test asserts no partial rename in either file when failure is injected.
- Check whether lock/update order between `group` and `gshadow` is part of this case.

---

### FILE: `config/etc/login.defs`
**Purpose**
- Global shadow/login policy fixture consumed by `useradd` and related tools.

**Important symbols/configuration**
- `USERGROUPS_ENAB yes` is the key flag for user-private-group behavior.
- UID/GID allocation ranges: `UID_MIN 1000..60000`, `GID_MIN 100..60000`.
- Password aging defaults (`PASS_MAX_DAYS 99999`, etc.).
- Mail spool path `MAIL_DIR /var/mail`.
- Environment defaults: `ENV_SUPATH`, `ENV_PATH`.

**Dependencies**
- Parsed by shadow suite (`useradd`, `groupadd`, `userdel`, login tools).
- Interacts with actual account/group files and PAM behavior (some options marked obsolete-by-PAM).

**Integration role**
- Drives policy decisions in the failing `useradd` path, especially group creation/handling.
- Supplies deterministic ranges and defaults for reproducible tests.

**Risks**
- If defaults change between shadow versions, test intent can drift.
- Presence of many legacy/obsolete settings may hide which knobs are truly active.

**Study notes**
- For this case, prioritize `USERGROUPS_ENAB`, UID/GID ranges, and any useradd-specific defaults.
- Ignore commented historical guidance except where parsing behavior itself is under test.

---

### FILE: `config/etc/passwd`
**Purpose**
- User account fixture defining existing principals before the failure test runs.

**Important symbols/configuration**
- Only system/service users present; no regular UID >=1000 accounts.
- `nobody:x:65534:65534` pairs with `nogroup` GID from `group`.
- `Debian-exim` exists with shell `/bin/false` and service home.

**Dependencies**
- Must be coherent with `/etc/shadow` entries and `/etc/group` GIDs.
- Consumed by shadow account tools and NSS user resolution.

**Integration role**
- Baseline state that `useradd` modifies (or should leave unchanged on failure).
- Existing names help test collision and rollback correctness.

**Risks**
- Name/GID inconsistencies across files can trigger parser/consistency errors unrelated to rename failure.
- Service-account-heavy fixture may not cover edge cases with existing normal users.

**Study notes**
- Confirm target test user/group name is absent initially.
- Verify post-failure that no unintended passwd entry is left behind.

---

### FILE: `config/etc/shadow`
**Purpose**
- Secure password-aging companion fixture for `/etc/passwd`.

**Important symbols/configuration**
- `root` has a hashed password; most others are locked (`*`), `Debian-exim` uses `!`.
- Aging fields mostly uniform (`0:99999:7` pattern), with historical day counts.

**Dependencies**
- Entry names must match `/etc/passwd`.
- Used by login/auth tooling and by shadow utilities when creating/updating users.

**Integration role**
- Ensures account creation failure handling can be checked for shadow-file side effects.
- Part of atomicity expectations: failed `useradd` should not leave partial shadow entries.

**Risks**
- Mixed lock markers (`*` vs `!`) can complicate assumptions in tests that inspect account lock state.
- If a partial write occurs here, it indicates rollback failure even when passwd/group look correct.

**Study notes**
- In this scenario, focus less on password semantics and more on entry presence/absence after failure.
- Cross-check timestamps/aging fields only if test asserts exact template values.

