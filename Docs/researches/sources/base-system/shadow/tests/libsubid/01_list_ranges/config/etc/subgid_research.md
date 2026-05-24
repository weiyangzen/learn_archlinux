# Research: sources/base-system/shadow/tests/libsubid/01_list_ranges/config/etc/subgid

Source group: `group-006301-962becc71664`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/libsubid/01_list_ranges/config/etc/subgid`

**Purpose**
- Test fixture for `libsubid` range-listing behavior on a `subgid` file.
- Exercises parsing of `owner:start:count` records using both names and numeric IDs.

**Important symbols/config**
- Entries:
  - `bin:190000:10000`
  - `nobody:200000:10000`
  - `65534:210000:10000`
  - `root:500000:1000`
  - `0:510000:1000`
- Mixes symbolic owners (`bin`, `nobody`, `root`) with numeric owner IDs (`65534`, `0`).
- Includes both `root` and `0` as distinct keys (same identity in many systems, but different textual form).

**Dependencies**
- Depends on `libsubid` parser semantics for `/etc/subgid` format.
- Likely coupled to test harness expectations in `01_list_ranges` (ordering, grouping, or lookup behavior).

**Integration role**
- Serves as controlled input data for unit/integration tests in Shadow’s `libsubid` suite.
- Helps validate handling of name-vs-numeric owner specifiers.

**Risks**
- Potential ambiguity if code normalizes `root` and `0` to one principal.
- Behavior may vary if tests rely on NSS/user DB resolution for names.

**Study notes**
- No overlapping ranges; data is clean and intentional for deterministic assertions.
- Compare expected output against whether the library preserves textual owner identity or canonicalizes numeric IDs.

---

## FILE: `sources/base-system/shadow/tests/libsubid/01_list_ranges/config/etc/subuid`

**Purpose**
- Companion fixture for `libsubid` range-listing over `subuid`.
- Expands coverage versus `subgid` by adding duplicate owner entries and an additional numeric user.

**Important symbols/config**
- Entries:
  - `1000:100000:10000`
  - `bin:190000:10000`
  - `65534:200000:10000`
  - `nobody:300000:10000`
  - `nobody:400000:10000`
  - `root:500000:1000`
  - `0:510000:1000`
- Key test characteristics:
  - Numeric owner `1000` present only here.
  - Repeated owner `nobody` with two non-contiguous ranges.
  - Both `root` and `0` included.

**Dependencies**
- Depends on `/etc/subuid` parsing logic in `libsubid`.
- Depends on test-case logic that checks multiple ranges per owner and mixed owner token types.

**Integration role**
- Inputs for `01_list_ranges` to validate:
  - multi-range aggregation/listing,
  - handling of duplicate principals,
  - consistent behavior across name and numeric owner notation.

**Risks**
- Duplicate-owner handling may differ (merge vs emit separately) and can break assertions.
- Canonicalization of `root` vs `0` may produce surprising output differences.

**Study notes**
- Ranges are non-overlapping, so failures are more likely from identity handling/order semantics than collision logic.
- This fixture is stronger than `subgid` for testing “one owner, many ranges” behavior.

