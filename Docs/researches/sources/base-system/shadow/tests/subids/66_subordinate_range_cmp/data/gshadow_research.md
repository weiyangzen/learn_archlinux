# Research: sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/data/gshadow

Source group: `group-007241-52d014465d7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/data/group`
- **Purpose**: Fixture for `/etc/group`-style data in a `subids` test case.
- **Important symbols/config**: Standard system groups plus `foo:x:1000:`; includes `nogroup` and Debian-like service groups.
- **Dependencies**: Must align with `gshadow`; partially aligns with `passwd` primary GIDs.
- **Integration role**: Provides group namespace context while subuid/subgid comparison logic runs; helps ensure unrelated NSS files are present and parseable.
- **Risks**: Inconsistencies vs `passwd` or missing gshadow entries could change failure mode from subid logic to account-database validation issues.
- **Study notes**: Mostly baseline distro-like data; `foo` is the custom actor likely tied to subordinate ID tests.

### FILE: `sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/data/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture for the group file.
- **Important symbols/config**: Most entries use `*`; `crontab`/`Debian-exim` use `x`; `foo:!::` indicates locked/no password.
- **Dependencies**: Mirrors group names from `group`; parser behavior depends on exact 4-field `name:passwd:admins:members` format.
- **Integration role**: Ensures group security file exists so test environment resembles real account DB layout.
- **Risks**: Any name mismatch with `group` can cause test harness/account parsing noise unrelated to subordinate range compare.
- **Study notes**: Password markers (`*`, `x`, `!`) likely irrelevant to subid logic, but useful to catch accidental coupling.

### FILE: `sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/data/passwd`
- **Purpose**: `/etc/passwd` fixture providing user principals for subid ownership lookups.
- **Important symbols/config**: Includes `root` and `foo` (`uid/gid 1000`, shell `/bin/foobar`), plus common system users.
- **Dependencies**: Should correspond with `shadow` usernames and with `group` GIDs.
- **Integration role**: Enables resolution of subuid/subgid owners by name (not just numeric handling).
- **Risks**: Nonexistent shell (`/bin/foobar`) and partial user/group asymmetries may intentionally test robustness but can confuse broader auth tests.
- **Study notes**: `foo` is clearly the non-system target account for subordinate-ID scenarios.

### FILE: `sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/data/shadow`
- **Purpose**: `/etc/shadow` fixture paired with `passwd`.
- **Important symbols/config**: `foo:!:@TODAY@:0:99999:7:12:13849:` uses `@TODAY@` placeholder; many system users locked with `*`.
- **Dependencies**: Username parity with `passwd`; test harness likely substitutes `@TODAY@` at runtime.
- **Integration role**: Keeps account DB complete so subid tests run in realistic user-management context.
- **Risks**: If `@TODAY@` substitution fails, parsing/comparison tests may fail for date-token reasons rather than subid behavior.
- **Study notes**: Presence of aging fields indicates fixtures may reuse generic account-test infrastructure.

### FILE: `sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/data/subgid`
- **Purpose**: Subordinate GID allocation fixture (`/etc/subgid` style).
- **Important symbols/config**:  
  - `root:100000:599990001` (very large block)  
  - `foo:600090001:10000` (adjacent continuation after root range end)
- **Dependencies**: Owner names should exist in `passwd`; parsed by libsubid/subid tools.
- **Integration role**: Likely used to verify ordering/adjacency/size handling and compare logic for large ranges.
- **Risks**: Large counts can expose integer overflow/width bugs on 32-bit assumptions.
- **Study notes**: Boundary between root and foo ranges looks intentional for edge comparison.

### FILE: `sources/base-system/shadow/tests/subids/66_subordinate_range_cmp/data/subuid`
- **Purpose**: Core subordinate UID comparison fixture with duplicates/overlaps/comments.
- **Important symbols/config**:
  - Repeated identical lines (e.g., `root:90000:5000` twice, `root:100000:5000` twice).
  - Repeated overlapping starts with different counts (`root:200000:10000` and `root:200000:15000`, each duplicated).
  - Duplicate foreign owner `sfoo:300000:10000` (not present in passwd fixture).
  - Comment lines `#3`, `#2`, `#1`.
  - Final `foo:105000:10000`.
- **Dependencies**: Parsed as `/etc/subuid`; may or may not require owner existence depending on code path.
- **Integration role**: Main stress input for `subordinate_range_cmp` behavior: equality, dedup, ordering, and tie-break logic.
- **Risks**: Ambiguous expected behavior if comparator is not strict weak ordering; duplicates and same-start/different-count entries can reveal sort instability or dedup regressions.
- **Study notes**: This file is the likely focal point of the test; comments and intentional duplication suggest deterministic ordering assertions.

