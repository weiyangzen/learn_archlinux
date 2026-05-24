# Research: sources/base-system/shadow/tests/subids/11_useradd_no_more_subgids_end/config/etc/gshadow

Source group: `group-007019-e8acc73a1a04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/11_useradd_no_more_subgids_end/config/etc/group`
- **Purpose**: Baseline group database for a `shadow` test fixture; provides deterministic pre-existing GIDs before running `useradd` subid allocation behavior.
- **Important symbols/config**: Standard system groups (`root`, `daemon`, `users`, `nogroup`) plus service groups (`www-data`, `Debian-exim`), with fixed numeric GIDs.
- **Dependencies**: Must stay consistent with `gshadow` entries and with primary GIDs referenced in `passwd`.
- **Integration role**: Supplies group namespace and collision context when test code creates users/groups and evaluates subgid handling near range end.
- **Risks**: Any mismatch with `gshadow` or `passwd` can cause failures unrelated to subgid logic (false negatives).
- **Study notes**: Group list is Debian-like and intentionally static; no obvious custom test-only group markers.

### FILE: `sources/base-system/shadow/tests/subids/11_useradd_no_more_subgids_end/config/etc/gshadow`
- **Purpose**: Secure group-shadow companion to `group` for the same fixture.
- **Important symbols/config**: Most groups use `*` (no direct group password login); `crontab` and `Debian-exim` use `x`.
- **Dependencies**: One-to-one name alignment with `/etc/group` is required by shadow tools.
- **Integration role**: Ensures `useradd` runs in a realistic environment where group metadata is complete.
- **Risks**: Divergence from `/etc/group` can trigger parsing/consistency errors that mask the targeted “no more subgids” boundary behavior.
- **Study notes**: File appears boilerplate; significance is structural consistency, not special permissions logic.

### FILE: `sources/base-system/shadow/tests/subids/11_useradd_no_more_subgids_end/config/etc/passwd`
- **Purpose**: Baseline account database used by the test fixture.
- **Important symbols/config**: System/service users only; includes `nobody` and `Debian-exim`; shells mostly non-interactive (`/bin/sh`, `/bin/false`).
- **Dependencies**: Primary GIDs must exist in `/etc/group`; usernames should match `/etc/shadow`.
- **Integration role**: Provides existing UID/GID namespace so `useradd` behavior is tested against realistic preloaded accounts.
- **Risks**: Inconsistencies with `shadow` or `group` could fail account operations before subgid exhaustion logic is exercised.
- **Study notes**: No ordinary human users are pre-created, reducing side effects from home-dir/shell policies.

### FILE: `sources/base-system/shadow/tests/subids/11_useradd_no_more_subgids_end/config/etc/shadow`
- **Purpose**: Password-aging/auth metadata for users in the fixture.
- **Important symbols/config**: Most accounts locked (`*`), `Debian-exim` explicitly disabled (`!`), root has empty hash field.
- **Dependencies**: Must match usernames in `/etc/passwd`.
- **Integration role**: Completes account backend expected by shadow utilities so test focuses on subid allocation path.
- **Risks**: Security-field parsing differences across builds can affect tool behavior if account consistency checks are strict.
- **Study notes**: Aging values are uniform (`0:99999:7`) and likely irrelevant except to satisfy parser expectations.

### FILE: `sources/base-system/shadow/tests/subids/11_useradd_no_more_subgids_end/config/etc/subgid`
- **Purpose**: Defines available subordinate GID pool for allocator logic under test.
- **Important symbols/config**: Single range: `root:100000:599990002` (start 100000, large count).
- **Dependencies**: Consumed by `useradd`/subid allocation components (and possibly `libsubid` depending on build).
- **Integration role**: Core data for this scenario; likely crafted to hit end-of-range behavior for subgid assignment.
- **Risks**: Off-by-one interpretation (count vs end) is exactly where allocator bugs can surface; fixture is sensitive to parser semantics.
- **Study notes**: Single-owner, single-range setup minimizes confounders and isolates boundary math.

### FILE: `sources/base-system/shadow/tests/subids/11_useradd_no_more_subgids_end/config/etc/subuid`
- **Purpose**: Defines subordinate UID pool counterpart to `subgid`.
- **Important symbols/config**: Single range: `root:100000:599990001`.
- **Dependencies**: Read by same subid subsystem as `subgid`; expected to be interpreted with identical range rules.
- **Integration role**: Provides comparative UID capacity alongside GID capacity in this boundary-focused test case.
- **Risks**: The one-count difference vs `subgid` suggests intentional edge shaping; if misunderstood, test intent can be misread.
- **Study notes**: Combined with test name (`no_more_subgids_end`), this likely encodes a “GID exhaustion at range end” condition while UID space differs slightly.

