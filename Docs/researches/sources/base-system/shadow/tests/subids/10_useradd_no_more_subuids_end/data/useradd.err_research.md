# Research: sources/base-system/shadow/tests/subids/10_useradd_no_more_subuids_end/data/useradd.err

Source group: `group-007017-5ab87d1ec3a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/10_useradd_no_more_subuids_end/data/useradd.err`

**Purpose**
- Golden stderr fixture for a Shadow test case where `useradd` fails because no unique subordinate UID range is available.
- Verifies exact user-facing failure messaging in the `subids` test scenario `10_useradd_no_more_subuids_end`.

**Important symbols/configuration**
- Message 1: `useradd: Can't get unique subordinate UID range`
- Message 2: `useradd: can't create subordinate user IDs`
- The capitalization difference (`Can't` vs `can't`) is part of expected output and may be assertion-sensitive.

**Dependencies**
- Consumed by the test harness under `shadow/tests/subids/...` (likely compared against actual `useradd` stderr).
- Indirectly depends on `useradd` subordinate ID allocation logic and test setup that exhausts subuid ranges.

**Integration role**
- Acts as a regression guard for error-path behavior when subordinate UID allocation reaches end-of-range.
- Ensures both low-level allocation failure and higher-level creation failure are surfaced in stderr.

**Risks**
- Brittle to wording/punctuation/capitalization changes in `useradd` diagnostics.
- Locale/i18n differences could break strict text comparisons if tests are not locale-pinned.
- If upstream consolidates/changes error layering, this fixture may become outdated even if behavior is still correct.

**Study notes**
- This fixture documents a two-step failure chain: allocation failure -> subordinate ID creation failure.
- When debugging failing tests here, check whether failure is semantic (wrong behavior) or textual drift (message changed).

