# Research: sources/base-system/shadow/tests/usertools/01/14_useradd_out_of_range_UID/gshadow

Source group: `group-007295-5835a02c6905`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/01/14_useradd_out_of_range_UID/group`
- **Purpose**: Baseline `/etc/group` fixture for the `useradd` out-of-range UID test case.
- **Important symbols/config**:  
  - Canonical system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.).  
  - GID coverage includes low system IDs and `nogroup:x:65534:` as a high-bound marker.
- **Dependencies**: Must stay aligned with `gshadow` group names and with `passwd` primary GIDs.
- **Integration role**: Provides deterministic pre-state so test logic can detect whether `useradd` incorrectly mutates group data when UID validation fails.
- **Risks**:  
  - Fixture drift vs expected distro defaults can break assertions.  
  - Name/GID mismatch with `passwd` or `gshadow` can cause false failures unrelated to UID-range behavior.
- **Study notes**: Check whether post-test diffs show any unintended group creation or member changes when invalid UID is requested.

### `sources/base-system/shadow/tests/usertools/01/14_useradd_out_of_range_UID/gshadow`
- **Purpose**: Baseline `/etc/gshadow` fixture paired with `group`.
- **Important symbols/config**:  
  - Mirrors group names from `group`.  
  - Most entries use `*` (locked/no usable group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Strong 1:1 dependency with `group` entries/order; parsed by shadow utilities during account/group operations.
- **Integration role**: Ensures secure-group metadata remains stable during a failing `useradd` path.
- **Risks**:  
  - Divergence from `group` (missing/extra names) can trigger parser or validation errors before UID-range logic is exercised.  
  - Special password markers (`*` vs `x`) may affect behavior in stricter checks.
- **Study notes**: Validate the test is targeting UID bounds, not accidental `gshadow` consistency errors.

### `sources/base-system/shadow/tests/usertools/01/14_useradd_out_of_range_UID/passwd`
- **Purpose**: Baseline `/etc/passwd` fixture used before invoking `useradd` with an out-of-range UID.
- **Important symbols/config**:  
  - Standard system accounts with low UIDs.  
  - High-end sentinel account: `nobody` at UID/GID `65534`.  
  - No regular human users present, minimizing collision noise.
- **Dependencies**: Primary GIDs must exist in `group`; account names should have corresponding entries in `shadow`.
- **Integration role**: Defines initial UID namespace so the test can confirm invalid UID input is rejected and no new passwd entry is written.
- **Risks**:  
  - If UID bounds are environment-configurable, fixed fixture assumptions may mismatch runtime policy.  
  - Inconsistent shell/home fields are usually harmless here but can affect unrelated validation in some builds.
- **Study notes**: For this scenario, key observation is absence of newly added user after command failure, not login semantics.

### `sources/base-system/shadow/tests/usertools/01/14_useradd_out_of_range_UID/shadow`
- **Purpose**: Baseline `/etc/shadow` fixture corresponding to `passwd`.
- **Important symbols/config**:  
  - Typical aging fields (`lastchg:min:max:warn`) mostly `12977:0:99999:7`.  
  - Password states include hashed root password, `*` locked system users, and `!` for `Debian-exim`.
- **Dependencies**: Must stay name-synchronized with `passwd`; consumed by shadow suite auth/account tools.
- **Integration role**: Confirms failing `useradd` does not append or alter shadow credentials when UID is out of allowed range.
- **Risks**:  
  - Missing parity with `passwd` can cause test failure before UID validation path.  
  - Hash/aging format sensitivity across shadow versions can introduce fixture fragility.
- **Study notes**: When reviewing test outputs, compare pre/post `shadow` to ensure no credential-side side effects from rejected user creation.

