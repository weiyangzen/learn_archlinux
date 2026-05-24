# Research: sources/base-system/shadow/tests/newgidmap/02_newgidmap_relaxed_gid_check/config/etc/login.defs

Source group: `group-006590-94ed8c2cce5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newgidmap/02_newgidmap_relaxed_gid_check/config/etc/group`
- **Purpose:** Group database fixture for a `newgidmap` test scenario (`relaxed_gid_check`).
- **Important symbols/config:**
  - Standard system groups plus test users/groups: `foo` (gid `1000`), `bar` (gid `1001`).
  - `foo` appears as a supplementary member in multiple groups (`adm`, `lp`, `fax`, `floppy`, `users`, `bar`), creating non-trivial aux-group state.
- **Dependencies:** Consumed by NSS/libc group lookup and shadow tools that resolve supplementary groups.
- **Integration role:** Provides the group-membership graph used when validating whether `newgidmap` accepts/rejects mappings under “relaxed gid check” logic.
- **Risks:** If parser behavior differs across environments (NSS backend, missing groups), test outcomes can drift.
- **Study notes:** Focus on how membership of `foo` in auxiliary groups may interact with `GRANT_AUX_GROUP_SUBIDS` and subid authorization rules.

### FILE: `sources/base-system/shadow/tests/newgidmap/02_newgidmap_relaxed_gid_check/config/etc/login.defs`
- **Purpose:** Shadow/login policy fixture; central knob file for uid/gid/subid-related behavior in this test.
- **Important symbols/config:**
  - `GRANT_AUX_GROUP_SUBIDS yes` is the standout test-relevant setting.
  - `UID_MIN/GID_MIN 1000`, `UID_MAX/GID_MAX 60000` match user/group IDs used by `foo`.
  - Security/logging defaults are mostly Debian-like baseline and likely incidental.
- **Dependencies:** Read by shadow utilities (`useradd`, `newusers`, and subid-related tooling depending on build/version).
- **Integration role:** Enables/controls relaxed behavior where auxiliary group relationships may affect subid grant decisions.
- **Risks:** Semantics of `GRANT_AUX_GROUP_SUBIDS` can be version-sensitive; if ignored or unsupported, this test path may silently collapse to stricter behavior.
- **Study notes:** Correlate this flag with the exact `newgidmap` code path and test assertions to confirm expected authorization source (primary vs auxiliary group linkage).

### FILE: `sources/base-system/shadow/tests/newgidmap/02_newgidmap_relaxed_gid_check/config/etc/passwd`
- **Purpose:** User account fixture paired with group/subid data.
- **Important symbols/config:**
  - Test principal: `foo:x:1000:1000:...`.
  - System accounts provide realistic baseline but likely not target actors.
- **Dependencies:** NSS/libc passwd resolution; `newgidmap` caller identity resolution.
- **Integration role:** Establishes UID/GID identity for `foo`, matching `group`, `subuid`, and `subgid` fixtures.
- **Risks:** Missing `foo` or mismatched UID/GID would invalidate mapping authorization assumptions.
- **Study notes:** Verify that `foo`’s primary gid (`1000`) aligns with group definitions and any aux-group checks in test logic.

### FILE: `sources/base-system/shadow/tests/newgidmap/02_newgidmap_relaxed_gid_check/config/etc/subgid`
- **Purpose:** Subordinate GID allocation fixture for `foo`.
- **Important symbols/config:**
  - `foo:1000000:1000` grants a contiguous 1000-GID range starting at `1000000`.
- **Dependencies:** Read by subid library/code used by `newgidmap`.
- **Integration role:** Defines the permissible target GID map range for `foo` in the test.
- **Risks:** Off-by-one interpretation of count/range can cause false pass/fail around boundaries.
- **Study notes:** Confirm whether test cases hit range start/end and whether aux-group relaxation changes who can consume this range.

### FILE: `sources/base-system/shadow/tests/newgidmap/02_newgidmap_relaxed_gid_check/config/etc/subuid`
- **Purpose:** Subordinate UID allocation fixture parallel to `subgid`.
- **Important symbols/config:**
  - `foo:1000000:1000` mirrors subgid range for UID space.
- **Dependencies:** Subid parsing components shared across uid/gid mapping utilities.
- **Integration role:** Keeps fixture symmetric; may support shared setup utilities even if this case targets `newgidmap`.
- **Risks:** If harness assumes both files exist/are coherent, inconsistency could break setup even for gid-focused tests.
- **Study notes:** Check whether `newgidmap` test harness reuses generic subid initialization that validates both `subuid` and `subgid`.

