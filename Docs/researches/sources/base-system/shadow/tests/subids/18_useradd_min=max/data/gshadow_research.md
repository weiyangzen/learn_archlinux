# Research: sources/base-system/shadow/tests/subids/18_useradd_min=max/data/gshadow

Source group: `group-007049-11c5770502af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/18_useradd_min=max/data/group`
- **Purpose:** Group database fixture for this test case; seeds canonical system groups plus test group `foo`.
- **Important symbols/config:** `foo:x:1000:` establishes GID 1000; many low-numbered Debian-style system groups are preloaded.
- **Dependencies:** Must stay consistent with `passwd` (`foo` primary GID 1000) and `gshadow` (matching group names).
- **Integration role:** Input state for shadow test harness before running `useradd`/subid logic in `18_useradd_min=max`.
- **Risks:** Any mismatch of group names/GIDs across `group`/`gshadow`/`passwd` can cause false failures unrelated to subid behavior.
- **Study notes:** Fixture intentionally includes realistic noise (many system groups) so test assertions should target only relevant deltas.

### `sources/base-system/shadow/tests/subids/18_useradd_min=max/data/gshadow`
- **Purpose:** Shadow-group companion fixture for `group`.
- **Important symbols/config:** Most entries use locked marker `*`; `crontab` and `Debian-exim` use `x`; `foo:!::` indicates locked/disabled group password.
- **Dependencies:** Names must mirror `group` exactly for parser and consistency checks.
- **Integration role:** Ensures group-shadow presence does not interfere with subuid/subgid allocation test.
- **Risks:** Divergence from `group` can break account-management tools before subid path is reached.
- **Study notes:** Password field variations (`*`, `x`, `!`) help exercise tolerant parsing of common real-world states.

### `sources/base-system/shadow/tests/subids/18_useradd_min=max/data/passwd`
- **Purpose:** User account fixture baseline, including test user `foo`.
- **Important symbols/config:** `foo:x:1000:1000::/tmp/foo:/bin/foobar` sets UID/GID 1000 and a nonstandard shell.
- **Dependencies:** Must align with `group` (`foo` GID 1000) and `shadow` (`foo` entry present).
- **Integration role:** Provides existing principal that `subuid`/`subgid` entries attach to in this scenario.
- **Risks:** Nonstandard shell (`/bin/foobar`) may be invalid on real systems, but acceptable for fixture parsing; should not leak into runtime assumptions.
- **Study notes:** Presence of many service accounts suggests tests should avoid asserting on full file equality unless normalized.

### `sources/base-system/shadow/tests/subids/18_useradd_min=max/data/shadow`
- **Purpose:** Password-aging/auth fixture corresponding to `passwd`.
- **Important symbols/config:** `foo:!:@TODAY@:0:99999:7:12:13849:` includes template token `@TODAY@` for date substitution by harness.
- **Dependencies:** Must keep account names synchronized with `passwd`; date token handling depends on test framework preprocessing.
- **Integration role:** Validates account creation/update flows with realistic shadow metadata while focusing test on subid constraints.
- **Risks:** If `@TODAY@` replacement is skipped, parser/tests may fail for the wrong reason; mixed lock markers (`*`, `!`, empty root hash) can alter auth semantics if interpreted literally.
- **Study notes:** This file encodes temporal behavior; reproducibility depends on deterministic token expansion.

### `sources/base-system/shadow/tests/subids/18_useradd_min=max/data/subgid`
- **Purpose:** Subordinate GID allocation fixture.
- **Important symbols/config:** `foo:100000:1` gives `foo` exactly one subordinate GID starting at 100000.
- **Dependencies:** Relies on `foo` existing in account fixtures; semantically paired with `subuid`.
- **Integration role:** Core data point for `min=max` scenario (single-ID range).
- **Risks:** Off-by-one logic in allocator/parsers is easy here because count is `1`; test should verify no spillover allocation.
- **Study notes:** Minimal record makes intended assertion clear: boundary behavior at the smallest nonzero range size.

### `sources/base-system/shadow/tests/subids/18_useradd_min=max/data/subuid`
- **Purpose:** Subordinate UID allocation fixture.
- **Important symbols/config:** `foo:100000:1` mirrors `subgid` with a single subordinate UID.
- **Dependencies:** Must stay aligned with `subgid` and `foo` user identity in `passwd`.
- **Integration role:** Paired boundary-condition input for subid handling under `18_useradd_min=max`.
- **Risks:** If test code assumes larger ranges, this fixture exposes incorrect defaults or range-validation bugs.
- **Study notes:** Symmetry with `subgid` suggests the test likely checks consistent UID/GID subid behavior under identical limits.

