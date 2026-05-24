# Research: sources/base-system/shadow/tests/subids/03_useradd_no_subgid/data/gshadow

Source group: `group-006989-aadcf4afdfb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/03_useradd_no_subgid/data/group`
- **Purpose**: Group database fixture for the `03_useradd_no_subgid` test scenario.
- **Important symbols/config**:
  - Standard `/etc/group` format: `name:x:GID:members`.
  - Includes many baseline system groups plus `foo:x:1000:`.
  - `nogroup` at `65534` preserves common Debian-like baseline.
- **Dependencies**:
  - Must align with `passwd` primary GIDs (notably `foo` user uses GID `1000`).
  - Paired with `gshadow` entries for the same group names.
- **Integration role**:
  - Provides initial group state before `useradd` behavior is exercised.
  - Presence of `foo` group indicates user/group namespace already partially populated.
- **Risks / study notes**:
  - Any mismatch with `passwd`/`gshadow` can invalidate test intent.
  - No explicit subgroup membership lists; test likely focuses on ID allocation, not membership semantics.

### FILE: `sources/base-system/shadow/tests/subids/03_useradd_no_subgid/data/gshadow`
- **Purpose**: Secure group-shadow fixture corresponding to `group`.
- **Important symbols/config**:
  - `/etc/gshadow` format: `group:passwd:admins:members`.
  - Mostly `*` (no direct group password usage), while some entries use `x`/`!` (`foo:!::`).
- **Dependencies**:
  - Entry set mirrors `group`; names must stay synchronized.
- **Integration role**:
  - Ensures tooling under test sees a coherent group + gshadow state.
- **Risks / study notes**:
  - Divergence from `group` (missing/extra groups) is a common fixture failure mode.
  - `foo` being locked (`!`) is likely intentional hardening of fixture realism, not auth-focus.

### FILE: `sources/base-system/shadow/tests/subids/03_useradd_no_subgid/data/passwd`
- **Purpose**: User account fixture for test preconditions.
- **Important symbols/config**:
  - `/etc/passwd` format: `user:x:UID:GID:gecos:home:shell`.
  - Includes system users plus `foo:x:1000:1000::/tmp/foo:/bin/foobar`.
  - `foo` already exists with matching UID/GID 1000.
- **Dependencies**:
  - `foo` GID `1000` must exist in `group`.
  - Password hash indirection via `x` ties to `shadow`.
- **Integration role**:
  - Establishes baseline identities before subid-related `useradd` logic runs.
- **Risks / study notes**:
  - Nonstandard shell `/bin/foobar` may be intentionally inert; avoid assuming login-validity.
  - Existing `foo` account suggests this test may validate behavior when subgid is absent rather than first-time user creation from empty state.

### FILE: `sources/base-system/shadow/tests/subids/03_useradd_no_subgid/data/shadow`
- **Purpose**: Password/aging fixture corresponding to `passwd`.
- **Important symbols/config**:
  - `/etc/shadow` format with aging fields.
  - `foo:!:@TODAY@:0:99999:7:12:13849:` includes template token `@TODAY@` for dynamic test-time substitution.
  - Most system accounts locked with `*`; `Debian-exim`/`foo` use `!`.
- **Dependencies**:
  - Must map exactly to usernames in `passwd`.
  - `@TODAY@` implies test harness preprocessing step.
- **Integration role**:
  - Makes account aging deterministic while still date-relative.
- **Risks / study notes**:
  - If `@TODAY@` substitution fails, parser/aging assertions may break.
  - Mixed lock markers (`*` vs `!`) can affect edge-case behavior if auth state is indirectly evaluated.

### FILE: `sources/base-system/shadow/tests/subids/03_useradd_no_subgid/data/subuid`
- **Purpose**: Subordinate UID allocation fixture for user namespaces.
- **Important symbols/config**:
  - Single mapping: `foo:100000:10000` (start, count).
- **Dependencies**:
  - Tied to existing `foo` user in `passwd`.
  - Notably, companion `subgid` data is absent in this work item context.
- **Integration role**:
  - Core condition for “no subgid” scenario: user has subuid range but no declared subgid range.
- **Risks / study notes**:
  - This asymmetry is likely the exact trigger under test; adding subgid would change scenario semantics.
  - Verify harness expectations for whether missing `subgid` should warn, fail, or be tolerated.

