# Research: sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/data/gshadow

Source group: `group-007233-2f78749667a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/data/group`
- **Purpose**: Static `/etc/group` fixture for a `shadow` subids test case (`64_useradd_fill_gap5`), establishing baseline group IDs before `useradd` runs.
- **Important symbols/config**:
  - Standard `name:x:gid:members` format.
  - `foo:x:1000:` is the target non-system account/group in this scenario.
  - Mix of system GIDs plus `nogroup:65534`.
- **Dependencies**:
  - Must stay aligned with `gshadow` entries (same group names).
  - Related to `passwd` via primary GIDs.
- **Integration role**:
  - Provides deterministic group namespace so test logic can focus on subordinate ID allocation behavior, not group creation edge cases.
- **Risks**:
  - Name/order mismatch with `gshadow` can cause false failures unrelated to subid logic.
  - Changing `foo` GID or removing it may alter test path unexpectedly.
- **Study notes**:
  - Confirm whether the tested command expects pre-existing `foo` group vs creating/modifying it.

### `sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/data/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture matching `group`.
- **Important symbols/config**:
  - `*` and `!` password markers used to represent locked/non-usable group passwords.
  - Entries include `crontab:x::`, `Debian-exim:x::`, and `foo:!::`.
- **Dependencies**:
  - One-to-one name consistency with `group`.
- **Integration role**:
  - Ensures group shadow data exists so account/group operations run in realistic “shadow-enabled” mode.
- **Risks**:
  - Missing corresponding entry for a group can trigger parser/update errors during tests.
- **Study notes**:
  - Useful for verifying that subid-related operations do not accidentally mutate unrelated group-shadow state.

### `sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/data/passwd`
- **Purpose**: `/etc/passwd` fixture defining existing users and UID/GID landscape.
- **Important symbols/config**:
  - `foo:x:1000:1000::/tmp/foo:/bin/foobar` marks a pre-existing regular user with unusual shell path.
  - Includes system accounts and `nobody:65534`.
- **Dependencies**:
  - Must align with `shadow` (same account set).
  - Primary group IDs should exist in `group`.
- **Integration role**:
  - Drives whether `useradd` path is “new user” vs “modify existing”; also provides UID context while subuid/subgid logic is tested.
- **Risks**:
  - Inconsistency with `shadow` can fail early and mask subid behavior.
  - Nonexistent shell path may be intentional; avoid “fixing” it in test data.
- **Study notes**:
  - Check the test harness to see if `foo` is being modified or a new account is being allocated around existing ranges.

### `sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/data/shadow`
- **Purpose**: `/etc/shadow` fixture for password-aging/account-lock state.
- **Important symbols/config**:
  - `foo:!:@TODAY@:0:99999:7:12:13849:` includes `@TODAY@` token (template placeholder replaced by test harness).
  - Most system users have `*`; some locked with `!`.
- **Dependencies**:
  - Must match user names from `passwd`.
  - Depends on harness preprocessing for `@TODAY@`.
- **Integration role**:
  - Keeps auth/account metadata valid so subordinate ID tests run without unrelated auth-file failures.
- **Risks**:
  - If `@TODAY@` substitution is skipped, parsing or expected-output comparisons may fail.
- **Study notes**:
  - Verify where token replacement happens and whether expected golden files compare post-substitution values.

### `sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/data/subgid`
- **Purpose**: `/etc/subgid` fixture defining subordinate GID allocations.
- **Important symbols/config**:
  - Format `owner:start:count`.
  - `root:100000:599990001` and `foo:600090001:10000` are contiguous (no visible gap between these two ranges).
- **Dependencies**:
  - Consumed by subid allocation logic under test.
- **Integration role**:
  - Baseline subordinate GID state to compare against subordinate UID behavior in paired `subuid` file.
- **Risks**:
  - Large ranges can expose integer-boundary bugs if parser uses narrow types.
- **Study notes**:
  - Compare allocator behavior between `subuid` and `subgid`; this fixture suggests asymmetry may be intentional for the test.

### `sources/base-system/shadow/tests/subids/64_useradd_fill_gap5/data/subuid`
- **Purpose**: `/etc/subuid` fixture central to “fill gap” behavior.
- **Important symbols/config**:
  - Multiple ranges for same owner (`root`) plus one range for `foo`.
  - Includes comment line `# This is after max`.
  - Numeric layout creates a 1-ID hole between `foo` and the second `root` range (`...600100000`, gap `600100001`, then `600100002...`).
- **Dependencies**:
  - Parsed by subordinate UID allocator (likely code path under test in this case).
- **Integration role**:
  - Encodes edge conditions: duplicate owner entries, comments, large ranges, ordering-sensitive allocation.
- **Risks**:
  - Off-by-one handling and range-merging bugs are likely here.
  - If parser ignores comments/order incorrectly, expected “fill gap” behavior may diverge.
- **Study notes**:
  - Key checks: whether allocator scans globally vs per-owner, how “max” boundary is defined, and whether tiny gaps are considered usable for requested block size.

