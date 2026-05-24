# Research: sources/base-system/shadow/tests/convtools/14_pwunconv_error_shadow_locked/data/pwunconv.err

Source group: `group-005069-f21ce0aa236f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/14_pwunconv_error_shadow_locked/data/pwunconv.err`

**Purpose**  
Golden stderr fixture for a `pwunconv` failure case where `/etc/shadow.lock` exists but is invalid (no PID), so locking `/etc/shadow` fails.

**Important symbols / configuration**  
- Error text is exact and line-ordered:
  - `pwunconv: existing lock file /etc/shadow.lock without a PID`
  - `pwunconv: cannot lock /etc/shadow; try again later.`
- Implies test scenario setup includes a preexisting malformed lock file.

**Dependencies**  
- Consumed by the shadow test harness under `tests/convtools/...` for output comparison.
- Coupled to `pwunconv` diagnostics wording and lock-file behavior in shadow utilities.

**Integration role**  
- Verifies regression-sensitive UX/diagnostics for lock contention/error handling.
- Ensures `pwunconv` does not proceed when lock state is unsafe/inconsistent.

**Risks**  
- Brittle against upstream message wording, punctuation, or path-format changes.
- Locale/i18n differences could break strict string matching if not forced to `C` locale.
- If lock semantics evolve (e.g., richer metadata), fixture may become outdated.

**Study notes**  
- Treat as an assertion artifact, not implementation logic.
- When tests fail here, inspect both lockfile parsing logic and stderr normalization rules.
- Check neighboring `convtools` cases to map full lock/error behavior matrix.

