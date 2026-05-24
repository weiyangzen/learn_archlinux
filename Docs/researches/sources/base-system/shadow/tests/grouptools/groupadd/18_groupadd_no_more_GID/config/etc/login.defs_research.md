# Research: sources/base-system/shadow/tests/grouptools/groupadd/18_groupadd_no_more_GID/config/etc/login.defs

Source group: `group-006079-6e6fe58e278b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Primary fixture for group database state in `18_groupadd_no_more_GID`; it pre-seeds GID space so automatic allocation should fail.
- **Important symbols/config:** `GID_MIN/GID_MAX` (from `login.defs`) are effectively saturated here by `foo1:x:1000:` and `foo2:x:1001:`; system groups occupy low IDs; `nogroup` at `65534`.
- **Dependencies:** Read by `groupadd` and NSS/file-backed group lookup during test execution.
- **Integration role:** This file is the decisive source for “no more available GID” behavior; if allocator scans inclusive range `[1000,1001]`, both are already taken.
- **Risks:** Potential mismatch with `gshadow` (`foo1`/`foo2` vs `foo`) may surface as consistency warnings in stricter tooling.
- **Study notes:** Confirm whether test expects exact `groupadd` exit code/message for GID exhaustion and whether it validates no file mutation on failure.

### `config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture to `/etc/group`.
- **Important symbols/config:** Most entries use locked password marker `*`; some use `x` (`crontab`, `Debian-exim`); trailing `foo:*::` entry exists.
- **Dependencies:** Used by shadow suite group-management tools for secure group metadata.
- **Integration role:** Provides sidecar metadata so group tooling runs in realistic conditions with both group stores present.
- **Risks:** Name alignment issue: contains `foo` but `/etc/group` contains `foo1` and `foo2`; this can create non-fatal fixture inconsistency or tool-specific errors.
- **Study notes:** Check whether this test intentionally ignores gshadow sync, or whether setup scripts normalize/repair it before assertions.

### `config/etc/login.defs`
- **Purpose:** Configuration driver for account/group allocation behavior in test fixture.
- **Important symbols/config:** `GID_MIN 1000`, `GID_MAX 1001` is the core constraint; `UID_MIN 1000`, `UID_MAX 60000`; many defaults for login/security are present but secondary here.
- **Dependencies:** Parsed by `groupadd` for automatic GID selection bounds; other tools may also read it but are not central to this case.
- **Integration role:** Defines a deliberately tiny allocatable GID window that the preloaded `/etc/group` fully consumes.
- **Risks:** If allocator behavior changes (exclusive/inclusive bounds, fallback strategy), test expectations could drift.
- **Study notes:** Verify test asserts behavior specifically under automatic GID assignment (without explicit `-g`), since this file affects that path.

### `config/etc/passwd`
- **Purpose:** Baseline user account fixture for the test environment.
- **Important symbols/config:** Standard system users plus `Debian-exim`; user primary GIDs map to system group IDs.
- **Dependencies:** `groupadd` does not require heavy passwd interaction, but many suite utilities expect coherent passwd/group presence.
- **Integration role:** Supplies realistic NSS/account context so group tool tests run in a full account database snapshot.
- **Risks:** Minimal direct risk for this case; stale mappings could matter only if test scripts validate cross-file account/group coherence.
- **Study notes:** No high-ID regular users here; this keeps focus on GID exhaustion driven by group entries, not user-derived group creation.

### `config/etc/shadow`
- **Purpose:** Password-aging/auth shadow fixture paired with `/etc/passwd`.
- **Important symbols/config:** Locked service accounts (`*`/`!`), root hash present, aging fields populated (`:0:99999:7` pattern).
- **Dependencies:** Primarily for login/auth tools; included to keep fixture complete for shadow test harness.
- **Integration role:** Indirect for `groupadd` path; ensures environment resembles a valid shadow-based system image.
- **Risks:** Contains real-looking root hash string in fixture; safe in test context but should remain confined to non-production data.
- **Study notes:** For this work item, shadow content is mostly orthogonal; failures are more likely from group/gshadow/login.defs interplay than passwd/shadow auth state.

