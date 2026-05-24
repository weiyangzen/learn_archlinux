# Research: sources/base-system/shadow/tests/convtools/12_pwconv_error_shadow_locked/data/pwconv.err

Source group: `group-005063-2c219d2b8e47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/12_pwconv_error_shadow_locked/data/pwconv.err`

**Purpose**
- Golden stderr fixture for a negative test case in `shadow`’s `convtools` suite.
- Captures expected `pwconv` failure output when `/etc/shadow.lock` exists but is malformed (no PID).

**Important symbols / configuration**
- Hard-coded expected lines:
  - `pwconv: existing lock file /etc/shadow.lock without a PID`
  - `pwconv: cannot lock /etc/shadow; try again later.`
- Implies test setup creates or simulates `/etc/shadow.lock` in an invalid state.

**Dependencies**
- Consumed by test harness/assert logic (likely exact or near-exact stderr comparison).
- Depends on `pwconv` emitting stable message text for this lock failure path.

**Integration role**
- Verifies lock-handling/error-reporting behavior in account database conversion tooling.
- Acts as regression guard so lock-file corruption/missing PID continues to produce a clear, user-facing failure.

**Risks**
- Brittle to upstream wording, punctuation, or path formatting changes in `pwconv`.
- Locale/i18n differences could break strict string matching if tests are not forced to C locale.

**Study notes**
- If this test fails after updating `shadow`, first diff actual stderr vs this fixture.
- Check whether failure is behavioral (lock semantics changed) or textual (message update only).
- Consider matching key substrings instead of full lines if reducing fragility is desired.

