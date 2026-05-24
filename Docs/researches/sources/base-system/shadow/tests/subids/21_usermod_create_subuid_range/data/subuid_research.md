# Research: sources/base-system/shadow/tests/subids/21_usermod_create_subuid_range/data/subuid

Source group: `group-007061-2396f5c33a84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/21_usermod_create_subuid_range/data/subuid`

**Purpose**
- Test fixture for a `shadow` subids test (`usermod_create_subuid_range`), providing initial `/etc/subuid`-style state before `usermod` runs.

**Important symbols / configuration**
- Single record: `foo:100000:501`
- Field structure appears to be `name:start:count` (standard subuid file format).
- For user `foo`, allocated subordinate UID block starts at `100000` with length `501` (range implied by count, not explicit end).

**Dependencies**
- Consumed by the test harness under `tests/subids/...`, likely read by `usermod`/libsubid parsing logic.
- Semantics depend on shadow’s subuid parser and whatever assertion files/scripts this case pairs with.

**Integration role**
- Acts as baseline input data for case `21_usermod_create_subuid_range`.
- Lets the test verify behavior when an existing subuid range is already present for the target user.

**Risks / edge considerations**
- Off-by-one interpretation risk (`count=501` vs expected end UID handling).
- Hardcoded numeric range may mask overlap/collision behavior unless companion fixtures include competing entries.
- If parser behavior differs for duplicate usernames/malformed lines, this fixture alone does not cover those branches.

**Study notes**
- Cross-check this fixture against expected post-`usermod` output files in the same test directory to confirm what mutation is being validated (append vs replace vs preserve).
- Verify whether this case targets idempotency (existing range retained) or forced reallocation behavior.

