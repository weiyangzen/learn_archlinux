# Research: sources/base-system/shadow/tests/grouptools/groupadd/18_groupadd_no_more_GID/data/groupadd.err

Source group: `group-006081-7b39c0682744`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/18_groupadd_no_more_GID/data/groupadd.err`

**Purpose**
- Golden stderr fixture for a `groupadd` test case where no unique GID can be allocated.
- Verifies exact user-facing failure text for the “GID space exhausted” path.

**Important symbols / configuration**
- Literal expected line:
  - `groupadd: Can't get unique GID (no more available GIDs)`
- Implies test scenario is configured so all eligible GIDs are already consumed (or allocation range is exhausted).

**Dependencies**
- Consumed by the Shadow test harness for `groupadd` (likely via stderr diff/compare).
- Depends on locale/message stability (typically C locale in tests) and exact punctuation/capitalization.

**Integration role**
- Acts as a regression guard for error handling and diagnostics in `groupadd`.
- Confirms both behavior (failure) and message contract (exact text) for CLI/test tooling.

**Risks**
- Fragile to upstream wording changes, i18n/localization differences, or punctuation tweaks.
- If test environment locale is not pinned, false negatives can occur.
- Exact-match fixtures can fail even when functional behavior remains correct.

**Study notes**
- Check companion test inputs to see how GID exhaustion is forced (range config vs pre-seeded groups).
- Confirm whether the suite normalizes locale (`LC_ALL=C`) and newline handling.
- Compare with adjacent `groupadd` error fixtures to map full failure-surface consistency.

