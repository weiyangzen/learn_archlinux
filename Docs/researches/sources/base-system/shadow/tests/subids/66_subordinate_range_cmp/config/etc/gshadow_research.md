# Research: sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/config/etc/gshadow

Source group: `group-007239-ebab40a8560c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for the `66_subordinate_range_cmp` test environment.
- **Important symbols/config**: Canonical system groups (`root`, `daemon`, `nogroup`, etc.) with fixed GIDs; includes `crontab` and `Debian-exim`.
- **Dependencies**: Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role**: Provides baseline NSS-style group database so subid logic is tested in a realistic account/group context.
- **Risks**: Name/GID mismatch against `passwd` or missing matching `gshadow` entries can cause unrelated account-resolution failures that mask subid behavior.
- **Study notes**: This file is mostly boilerplate; key value is deterministic identity mapping, not group membership complexity.

### `sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture for `/etc/group`.
- **Important symbols/config**: One entry per group; mostly `*` (locked/no valid password), with `x` for `crontab` and `Debian-exim`.
- **Dependencies**: Must mirror group names from `group` exactly.
- **Integration role**: Ensures group-shadow parsing paths are satisfied during test setup.
- **Risks**: Divergence from `group` can fail group DB reads and make subid test results non-diagnostic.
- **Study notes**: No admin/member lists populated, so fixture minimizes side effects from group membership logic.

### `sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/config/etc/passwd`
- **Purpose**: User-account fixture for the test sandbox.
- **Important symbols/config**: Standard system users plus `Debian-exim`; fixed UID/GID mappings; shells mostly non-interactive.
- **Dependencies**: References GIDs defined in `group`; usernames must align with `shadow`.
- **Integration role**: Supplies account namespace in which subordinate ID lookups/comparisons execute.
- **Risks**: Missing user records (especially `root`) would invalidate `subuid/subgid` ownership interpretation.
- **Study notes**: No `sfoo` user appears here, which is relevant because `sfoo` exists in `subuid`; this likely tests behavior for subordinate mappings independent of full account presence.

### `sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/config/etc/shadow`
- **Purpose**: Password-shadow fixture paired with `passwd`.
- **Important symbols/config**: Locked system accounts (`*`), empty root password field, `Debian-exim` locked with `!`; aging fields present.
- **Dependencies**: Username parity with `passwd` required.
- **Integration role**: Completes account database realism so tests don’t fail on missing shadow data.
- **Risks**: Username mismatch vs `passwd` can break account initialization before subid comparator logic runs.
- **Study notes**: Security semantics are test-local; focus is structural validity rather than authentication behavior.

### `sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/config/etc/subgid`
- **Purpose**: Subordinate GID allocation fixture.
- **Important symbols/config**: Single range `root:100000:599990001` (very large count).
- **Dependencies**: `root` should exist in account DB (`passwd`).
- **Integration role**: Provides subordinate group-ID range data for parser/comparator behavior under large numeric spans.
- **Risks**: Extremely large range may expose integer boundary/overflow issues depending on implementation type widths.
- **Study notes**: Simplicity (one record) isolates range-size handling from sorting/multi-entry merge concerns.

### `sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/config/etc/subuid`
- **Purpose**: Core subordinate UID comparison fixture for this test case.
- **Important symbols/config**:  
  - Includes comment markers `#1`, `#2`, `#3` suggesting scenario blocks/order variants.  
  - Repeated `root` ranges, overlapping starts (`200000` with counts `15000` and `10000`), repeated `90000:5000`, plus `sfoo:300000:10000`.  
  - Entries are intentionally out of normalized order in places.
- **Dependencies**: Parsed by subid comparison/sorting logic; logically tied to presence of `root` (and optionally `sfoo`) in account DB.
- **Integration role**: Likely the main input stressing comparator determinism, duplicate handling, and ordering stability for subordinate ranges.
- **Risks**: Ambiguity from duplicate/overlapping ranges can produce nondeterministic expectations unless comparator tie-break rules are explicit.
- **Study notes**: This is the highest-value file for understanding test intent; examine how the test harness interprets `#1/#2/#3` and whether duplicates are expected to collapse, preserve insertion order, or sort by `(owner,start,count)`.

