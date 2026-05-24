# Research: sources/base-system/glibc/nss/tst-initgroups2.root/etc/nsswitch.conf

Source group: `group-002494-c8ae316fd078`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/nss/tst-initgroups2.root/etc/group`
- **Purpose**: Test fixture for group database entries used by `tst-initgroups2` under a controlled root.
- **Important symbols/config**:
  - `ghi:x:30:dj`, `m:x:50:not,dj`, `n:x:51:dj,not` are the key memberships for user `dj`.
  - `np:x:60:djx` is a boundary case to ensure `dj` is not matched as a substring of `djx`.
  - `def:x:20:` aligns with the user’s primary GID from `passwd`.
- **Dependencies**: Parsed by NSS `files` backend when `initgroups` lookup is configured to `files`.
- **Integration role**: Supplies supplementary-group truth data for `initgroups(dj, ...)` behavior checks.
- **Risks**:
  - Incorrect member-token parsing could wrongly include/exclude groups.
  - Substring bugs (`dj` vs `djx`) are explicitly probed here.
  - Duplicate/ordering behavior may vary if callers assume sorted/stable output.
- **Study notes**: Expected supplementary groups for `dj` from this file are GIDs `30, 50, 51` (plus primary `20` from passwd context).

### `sources/base-system/glibc/nss/tst-initgroups2.root/etc/nsswitch.conf`
- **Purpose**: Drives NSS resolution paths for this test scenario.
- **Important symbols/config**:
  - `initgroups : files`
  - `group : notfiles`
- **Dependencies**: NSS dispatcher in glibc; `files` backend for `initgroups`; a `notfiles` service label for `group`.
- **Integration role**: Separates `initgroups` resolution from normal `group` DB resolution, forcing the test to validate that `initgroups` honors its own service line.
- **Risks**:
  - If `notfiles` is absent/misconfigured, generic group lookups may fail by design.
  - Test can become brittle if implementation accidentally falls back from `initgroups` to `group`.
- **Study notes**: This config is intentionally asymmetric and is the core control knob of the test.

### `sources/base-system/glibc/nss/tst-initgroups2.root/etc/passwd`
- **Purpose**: Minimal passwd fixture defining the target account.
- **Important symbols/config**:
  - `dj:x:84:20:DJ:/:/bin/sh`
  - Username `dj`, UID `84`, primary GID `20`.
- **Dependencies**: Used with NSS `files` passwd parsing; primary GID cross-references `group` entry `def:x:20:`.
- **Integration role**: Establishes identity and base group for `initgroups` expansion.
- **Risks**:
  - If passwd parsing fails, initgroups tests may fail before exercising supplementary-group logic.
  - Primary GID handling (dedup/ordering relative to supplemental groups) may differ by caller expectations.
- **Study notes**: This single-user fixture keeps the test focused on NSS group-membership mechanics rather than account enumeration.

