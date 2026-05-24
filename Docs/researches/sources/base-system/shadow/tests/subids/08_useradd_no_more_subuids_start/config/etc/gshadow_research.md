# Research: sources/base-system/shadow/tests/subids/08_useradd_no_more_subuids_start/config/etc/gshadow

Source group: `group-007007-e67a8cf08ca4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/08_useradd_no_more_subuids_start/config/etc/group`

- **Purpose**: Baseline group database fixture for the test environment; provides stable GID/name mapping while `useradd` subid behavior is exercised.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `users`, `nogroup`, etc.).
  - No extra test-specific groups beyond common Debian-like defaults.
- **Dependencies**: Consumed by NSS/libc lookups and shadow tools expecting valid `/etc/group`.
- **Integration role**: Keeps group resolution deterministic so test outcomes focus on subordinate ID allocation, not group creation side effects.
- **Risks**:
  - Drift from expected distro defaults could change implicit behavior in account tools.
  - Missing group entries could cause unrelated failures and mask subid logic.
- **Study notes**: Treat as control data; likely not the primary assertion target in this case.

---

### `sources/base-system/shadow/tests/subids/08_useradd_no_more_subuids_start/config/etc/gshadow`

- **Purpose**: Shadow-group companion fixture matching `/etc/group`.
- **Important symbols/config**:
  - Most groups use `*` (locked/no valid group password).
  - `crontab` and `Debian-exim` use `x`, indicating shadowed password field semantics.
- **Dependencies**: Read by group-management utilities (`gpasswd`, shadow suite) when group shadow support is enabled.
- **Integration role**: Ensures consistency between group and gshadow state during test execution.
- **Risks**:
  - Mismatch with `/etc/group` can trigger parser or integrity-check failures unrelated to subids.
- **Study notes**: Presence confirms the fixture models a realistic full `/etc` account database, not just minimal files.

---

### `sources/base-system/shadow/tests/subids/08_useradd_no_more_subuids_start/config/etc/passwd`

- **Purpose**: Baseline passwd database fixture for account/user namespace operations.
- **Important symbols/config**:
  - Only system/service accounts plus `root`; no regular human user pre-created.
  - `UID/GID` mappings are conventional (`root` 0:0, `nobody` 65534:65534).
- **Dependencies**: Core dependency for `useradd` checks (name/UID existence, primary group defaults, shell/home metadata).
- **Integration role**: Provides a clean starting point so new-user creation logic can be tested against subid constraints specifically.
- **Risks**:
  - Any hidden assumptions in test scripts about absent/present users could break if this list changes.
- **Study notes**: Useful to verify that failures in this test are not due to username collisions.

---

### `sources/base-system/shadow/tests/subids/08_useradd_no_more_subuids_start/config/etc/shadow`

- **Purpose**: Password-aging/authentication shadow fixture paired with `/etc/passwd`.
- **Important symbols/config**:
  - `root` has empty password field; many system users are locked with `*`; `Debian-exim` locked with `!`.
  - Aging fields are populated with old-style day counters (`12977`, `12991`) and standard max/warn (`99999`, `7`).
- **Dependencies**: Parsed by shadow-auth/account tools; supports integrity expectations of the shadow suite.
- **Integration role**: Completes account DB realism so `useradd` test runs in a consistent shadow-enabled environment.
- **Risks**:
  - Inconsistent passwd/shadow pairs can fail early and obscure subordinate ID allocation behavior.
- **Study notes**: Not likely the direct assertion point, but critical for avoiding false negatives.

---

### `sources/base-system/shadow/tests/subids/08_useradd_no_more_subuids_start/config/etc/subgid`

- **Purpose**: Pre-seeded subordinate GID allocation state.
- **Important symbols/config**:
  - Single mapping: `root:110000:600100000` (`name:start:count` format).
  - Very large allocated span suggests intentional pressure/exhaustion of allocatable subordinate range.
- **Dependencies**: Used by shadow subid allocator logic (`useradd` subordinate range assignment paths).
- **Integration role**: Sets initial conditions so creating another user likely cannot obtain a new subgid range at/near normal start offsets.
- **Risks**:
  - Boundary/off-by-one behavior is sensitive here; tiny changes in `start` or `count` can flip expected outcome.
- **Study notes**: Key file for this scenario; inspect allocator min/max policy to interpret exact failure condition.

---

### `sources/base-system/shadow/tests/subids/08_useradd_no_more_subuids_start/config/etc/subuid`

- **Purpose**: Pre-seeded subordinate UID allocation state, parallel to `subgid`.
- **Important symbols/config**:
  - Single mapping: `root:109999:600100000`.
  - Start differs by 1 from `subgid` (`109999` vs `110000`), which looks deliberate for boundary testing.
- **Dependencies**: Parsed by `useradd`/subid management code when assigning subordinate UIDs.
- **Integration role**: Creates a near-fully-consumed (or strategically positioned) range so “no more subuids at start” behavior can be asserted.
- **Risks**:
  - Off-by-one and overlap logic can differ between UID/GID allocators; this asymmetry may be probing that.
  - Test fragility if default subuid policy constants change upstream.
- **Study notes**: Primary evidence for the work item’s intent; compare with test assertions to confirm whether expected result is hard failure, skip, or alternate range search.

