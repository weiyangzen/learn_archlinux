# Research: sources/base-system/shadow/tests/subids/52_usermod_-v_invalid_range7/data/usermod.err

Source group: `group-007185-d3f494276531`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/52_usermod_-v_invalid_range7/data/usermod.err`

**Purpose**
- Expected stderr fixture for a negative test in Shadow’s `subids` test suite.
- Captures validation behavior when `usermod` receives an invalid subordinate UID range format.

**Important symbols/configuration**
- Error text: `usermod: invalid subordinate uid range '100000--110000'`
- Key invalid input token: `100000--110000` (double hyphen indicates malformed range syntax).
- Path context suggests this belongs to test case `52_usermod_-v_invalid_range7` (likely tied to `usermod -v` range parsing).

**Dependencies**
- Depends on `usermod` emitting this exact diagnostic (or sufficiently matching expected output in test harness).
- Coupled to subuid/subid parsing logic in Shadow tools.

**Integration role**
- Acts as a golden-output file used by test comparison logic (`expected stderr` vs actual stderr).
- Ensures parser/input validation rejects malformed subordinate UID ranges.

**Risks**
- Brittle if diagnostic wording changes (message text assertions can fail on minor wording updates).
- Locale/i18n differences could break strict string matching if tests are not locale-pinned.

**Study notes**
- Verify how the harness compares output (exact match vs regex/substring).
- Check adjacent `invalid_range*` cases to map full accepted/invalid range grammar.
- Confirm whether both UID and GID subordinate range parsers share the same validation and error style.

