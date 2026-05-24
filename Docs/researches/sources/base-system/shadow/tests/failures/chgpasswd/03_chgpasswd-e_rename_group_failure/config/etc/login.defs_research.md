# Research: sources/base-system/shadow/tests/failures/chgpasswd/03_chgpasswd-e_rename_group_failure/config/etc/login.defs

Source group: `group-005197-2c30f1117d34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
**Purpose**
Provides the primary group database fixture for the `chgpasswd -e` failure case (`rename_group_failure`).

**Important symbols/configuration**
- Standard system groups plus test group `foo:x:1000:`.
- `nogroup:foo:65534:` is intentionally unusual (`foo` in the password field instead of `x`/`*`), useful for edge-behavior checks.
- GID mapping is consistent with Debian-like defaults (`users:100`, `foo:1000`, `nogroup:65534`).

**Dependencies**
- Must stay coherent with `config/etc/gshadow` group names.
- Indirectly tied to `config/etc/passwd` primary GIDs.

**Integration role**
Baseline input that `chgpasswd` rewrites (typically via temp file + rename). This file is central to exercising rename-failure handling.

**Risks**
- Any group-name mismatch vs `gshadow` can cause failures unrelated to rename logic.
- The nonstandard `nogroup` password field may affect parsing behavior in unexpected ways if test expectations are broad.

**Study notes**
- Verify whether test assertions expect preservation of the `nogroup` second field during failed writes.
- Track whether `foo` group is the intended mutation target.

---

### `config/etc/gshadow`
**Purpose**
Shadow group database companion fixture for the same failure scenario.

**Important symbols/configuration**
- Mirrors most group names from `group`.
- Many entries use `*`; some use `x` (`crontab`, `Debian-exim`), creating mixed states for parser/update coverage.
- Contains `foo:*::` for the test group.

**Dependencies**
- Strong one-to-one name coupling with `config/etc/group`.
- Used when tools are built with shadow-group support.

**Integration role**
Ensures `chgpasswd` test runs with both visible and shadowed group metadata present, so failure-path behavior can be validated across both DB files.

**Risks**
- If `group` and `gshadow` diverge, test may fail for sync/integrity reasons instead of rename failure.
- Mixed `*`/`x` markers can change behavior if utility logic branches on lock-state semantics.

**Study notes**
- Confirm whether rename failure is injected for `group`, `gshadow`, or both.
- Check whether expected rollback semantics require no partial update across paired files.

---

### `config/etc/login.defs`
**Purpose**
Supplies full shadow-utils runtime defaults to make the test environment deterministic and realistic.

**Important symbols/configuration**
- Includes core defaults: `MAIL_DIR`, `ENV_SUPATH`, `ENV_PATH`, password aging, UID/GID ranges.
- `GID_MIN 100`, `GID_MAX 60000`; `UID_MIN 1000`, `UID_MAX 60000`.
- Many legacy/PAM-obsoleted options remain commented (expected in distro-style templates).

**Dependencies**
- Parsed by shadow utilities (including `chgpasswd`) for behavior/defaults.
- Not tightly coupled to specific group entries but required for stable tool initialization.

**Integration role**
Acts as environmental scaffolding so the failure test isolates file-operation behavior instead of config-missing behavior.

**Risks**
- Large template can hide accidental behavior toggles if modified.
- Distro-specific defaults may differ from upstream assumptions in some test runners.

**Study notes**
- For this test, most knobs are likely non-critical; prioritize options directly consulted by `chgpasswd` in code path tracing.

---

### `config/etc/passwd`
**Purpose**
User account database fixture to complete the minimal `/etc` identity set.

**Important symbols/configuration**
- System users plus test user `foo:x:1000:1000:::/bin/false`.
- `foo` user/group IDs align with `group` entry `foo:x:1000:`.
- Debian-like service accounts (`www-data`, `Debian-exim`, etc.).

**Dependencies**
- Coupled to `shadow` by username presence.
- Coupled to `group` through primary GID values.

**Integration role**
May not be directly edited by `chgpasswd`, but provides coherent NSS/account context for tool execution in test harnesses.

**Risks**
- UID/GID mismatches could create side failures in account/group resolution.
- Sparse GECOS/home fields for `foo` are intentional but could affect unrelated checks if harness expands scope.

**Study notes**
- Treat as supporting fixture; main mutation surface remains group databases.

---

### `config/etc/shadow`
**Purpose**
Password shadow database fixture paired with `passwd` for full account-state realism.

**Important symbols/configuration**
- Locked/non-login style entries for most service users (`*`), explicit lock for `Debian-exim` and `foo` (`!`).
- Standard aging fields present (`lastchg:min:max:warn` style), mostly consistent.

**Dependencies**
- Username parity with `passwd` is required.
- Parsed by shadow-utils stack during account operations.

**Integration role**
Context file to keep the identity subsystem coherent while testing group-password update failure handling.

**Risks**
- Username drift vs `passwd` can trigger integrity errors unrelated to target scenario.
- Hash/lock marker differences (`*` vs `!`) may alter auth-related branches if test harness unexpectedly invokes them.

**Study notes**
- Likely not directly touched by `chgpasswd -e` for group operations, but important to avoid environmental false positives.

