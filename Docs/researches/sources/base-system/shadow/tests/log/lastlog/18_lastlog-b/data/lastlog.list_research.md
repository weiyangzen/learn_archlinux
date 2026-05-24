# Research: sources/base-system/shadow/tests/log/lastlog/18_lastlog-b/data/lastlog.list

Source group: `group-006573-90b6430b5e05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/18_lastlog-b/data/lastlog.list`

**Purpose**
- Fixture input for a `shadow` test case (`lastlog`, scenario `18_lastlog-b`).
- Provides an ordered list of account names used by the test harness.

**Important symbols/configuration**
- Header line: `Username`.
- Account entries include standard system users (`root`, `daemon`, `bin`, `nobody`, etc.) plus case-specific names like `Debian-exim` and `baz`.
- Ordering appears intentional and should be treated as part of test data unless harness docs say otherwise.

**Dependencies**
- Consumed by nearby test scripts/data loaders under `tests/log/lastlog/18_lastlog-b`.
- Semantics likely depend on `lastlog` parsing/lookup behavior in the `shadow` test framework.

**Integration role**
- Acts as deterministic identity input for validating `lastlog` behavior against expected users.
- Helps ensure coverage of both common system accounts and additional/custom-like accounts.

**Risks**
- Any rename, reordering, or header change can silently invalidate expected test behavior.
- Environment-specific assumptions about available users could cause mismatch if tests incorrectly depend on host `/etc/passwd` rather than fixture data.
- Mixed naming patterns (`Debian-exim` with hyphen, lowercase short names) may expose parser edge cases; accidental normalization would be a regression risk.

**Study notes**
- Confirm how the harness maps this list to UID/records (by name only vs name+index).
- Check companion expected-output files in `18_lastlog-b` to see whether order is asserted.
- Verify whether `Username` is a required literal token or just a human-readable label.

