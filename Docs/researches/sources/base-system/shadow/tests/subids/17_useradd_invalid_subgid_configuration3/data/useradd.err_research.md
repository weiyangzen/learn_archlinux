# Research: sources/base-system/shadow/tests/subids/17_useradd_invalid_subgid_configuration3/data/useradd.err

Source group: `group-007045-00033db14dfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/17_useradd_invalid_subgid_configuration3/data/useradd.err`

**Purpose**
- Golden stderr fixture for a `shadow` test case validating `useradd` behavior when subordinate GID configuration is invalid.
- Confirms `useradd` rejects an impossible range/count combination and reports failure to create subordinate group IDs.

**Important symbols / configuration**
- `SUB_GID_MIN=100000`
- `SUB_GID_MAX=100000`
- `SUB_GID_COUNT=2`
- Error text indicates the invalid tuple `(min, max, count)` and follow-up failure: `can't create subordinate group IDs`.

**Dependencies**
- Consumed by the test harness under `tests/subids/...` (likely via exact stderr comparison).
- Log wording depends on `useradd` implementation and possibly localization settings (tests usually require C locale).

**Integration role**
- Acts as expected-output contract for regression testing in subordinate ID allocation logic.
- Protects CLI UX and config-validation behavior from accidental message/flow changes.

**Risks**
- Brittle to wording/punctuation changes in error messages.
- Locale or formatting drift can cause false negatives even if validation logic remains correct.
- If config semantics evolve, fixture may become stale and fail valid new behavior.

**Study notes**
- This case demonstrates boundary inconsistency: single-value range cannot satisfy `count=2`.
- Useful anchor when tracing where `SUB_GID_*` is parsed/validated before allocation attempts.
- Pair with adjacent `subids` test cases to map full validation matrix (range order, count size, missing values).

