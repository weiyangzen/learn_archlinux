# Research: sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/config/etc/gshadow

Source group: `group-007231-e7d1885fe710`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for the test environment, defining baseline system groups and GIDs.
- **Important symbols/config**:
  - Standard `name:x:GID:members` format.
  - Mostly classic Debian-style system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.).
  - Includes `crontab` (GID 101) and `Debian-exim` (GID 102), matching service accounts in other files.
- **Dependencies**: Must stay consistent with `/etc/gshadow` and `/etc/passwd` primary GID references.
- **Integration role**: Provides deterministic NSS-local group state so `useradd`/shadow tooling tests run without host contamination.
- **Risks**:
  - Any mismatch with `gshadow` can cause group-auth/parsing failures in strict checks.
  - Editing numeric GIDs can silently break cross-file identity mapping.
- **Study notes**: No custom members listed; this fixture is about identity topology, not membership behavior.

### `sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/config/etc/gshadow`
- **Purpose**: Shadow group credential fixture paired with `/etc/group`.
- **Important symbols/config**:
  - `group:passwd:admins:members` format.
  - Most entries use `*` (locked/no direct group password use).
  - `crontab` and `Debian-exim` use `x`, signaling password data should be elsewhere/disabled for direct use depending on semantics.
- **Dependencies**: Name alignment with `/etc/group` is required.
- **Integration role**: Ensures group security metadata exists during shadow suite execution.
- **Risks**:
  - Divergence from `/etc/group` entry set can break tools expecting 1:1 mapping.
- **Study notes**: Empty admins/members fields reinforce that this is a minimal system-account fixture.

### `sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/config/etc/passwd`
- **Purpose**: Baseline `/etc/passwd` fixture with only system/service identities.
- **Important symbols/config**:
  - `name:x:UID:GID:GECOS:home:shell`.
  - Includes root + typical low-UID service users; `nobody` at `65534`.
  - `Debian-exim` uses `/bin/false`, reflecting non-login service account behavior.
- **Dependencies**:
  - GID references depend on `/etc/group`.
  - Password-placeholder `x` expects `/etc/shadow` entries.
- **Integration role**: Starting account state before `useradd` subid allocation logic is exercised.
- **Risks**:
  - Missing user entries in `/etc/shadow` for passwd accounts can fail account validation paths.
- **Study notes**: No normal interactive users are present; this keeps test effects attributable to the action under test.

### `sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture corresponding to `/etc/passwd`.
- **Important symbols/config**:
  - `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - Root has empty password field (`root::...`) in fixture; most system accounts are `*` (locked).
  - `Debian-exim` uses `!` (explicitly disabled login password).
- **Dependencies**: Must include matching usernames from `/etc/passwd`.
- **Integration role**: Lets shadow utilities run with complete account metadata while focusing tests on subid behavior.
- **Risks**:
  - Empty root password in fixture is acceptable for isolated test data but unsafe in real systems.
  - Inconsistent lock markers (`*` vs `!`) may affect tool-specific lock interpretation if reused elsewhere.
- **Study notes**: Aging values are mostly uniform, reducing noise from password-policy logic.

### `sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/config/etc/subgid`
- **Purpose**: Subordinate GID allocation baseline for the test.
- **Important symbols/config**:
  - `owner:start:count` format.
  - Single large range: `root:100000:599990001`.
- **Dependencies**: Parsed by shadow subid logic (`useradd`/libsubid paths).
- **Integration role**: Defines occupied/known subgid space against which new allocations are computed.
- **Risks**:
  - Very large count can expose integer-boundary/overflow bugs in weak implementations.
- **Study notes**: Only `root` owns ranges here; test likely isolates allocation algorithm behavior over multi-range complexity in `subuid`, not `subgid`.

### `sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/config/etc/subuid`
- **Purpose**: Core subuid fixture for the `fill_gap5` scenario.
- **Important symbols/config**:
  - Two `root` ranges:
    - `100000:599990001` (ends at `600090000`).
    - `600100002:10000` with comment `# This is after max`.
  - There is a numeric hole between ranges (`600090001`..`600100001`).
- **Dependencies**:
  - Consumed by subuid allocation code and any max-bound checks (likely from shadow config defaults or test harness settings not shown here).
- **Integration role**: Creates a deliberate “gap + after-max segment” topology to validate allocator behavior (fill valid gap vs reject/ignore out-of-bounds region).
- **Risks**:
  - Duplicate owner entries and non-contiguous ranges require correct merge/sort/validation logic.
  - Off-by-one errors are likely around end-of-range and gap computations.
  - If max-bound enforcement is inconsistent, allocator may choose an invalid post-max block.
- **Study notes**: This is the highest-value file for understanding the test intent; compare allocator decisions against the computed gap boundaries first.

