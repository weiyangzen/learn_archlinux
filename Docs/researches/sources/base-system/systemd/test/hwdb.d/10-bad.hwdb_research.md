# Research: sources/base-system/systemd/test/hwdb.d/10-bad.hwdb

Source group: `group-008942-a6b38cf4e059`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/hwdb.d/10-bad.hwdb`

### Purpose
Negative/edge-case fixture for `systemd-hwdb` parsing tests.  
It intentionally mixes malformed records plus a couple `GOOD:*` entries containing invalid properties, to verify parser validation and error handling paths.

### Important Symbols / Configuration
- Match keys used as test markers: `BAD:<n>:...` and `GOOD:<n>:...`.
- Repetition patterns:
  - Duplicate match lines (`BAD:2`, `BAD:3`) to test repeated entries without properties.
  - Match lines separated by property-like lines in wrong positions (`BAD:7`, `BAD:8`).
- Property syntax stress cases:
  - `NO_VALUE` (no `=`),
  - `=NO_NAME` (missing key),
  - `NO_VALUE=` (empty value),
  - valid-looking property lines (`X=Y`, `Z=z`) placed under invalid structural contexts.
- EOF case: trailing `BAD:8:match at EOF` with no following property block.

### Dependencies
- Consumed by systemd test tooling for hwdb parser/validator behavior (this file itself has no code dependencies).
- Depends on hwdb grammar expectations: match lines vs indented property lines and record boundaries.

### Integration Role
Acts as a canonical “bad input” sample in the hwdb test dataset, likely paired with expected failure outcomes in adjacent test logic.  
Helps prevent regressions where malformed records are accidentally accepted.

### Risks
- Test brittleness if parser diagnostics/rules evolve and fixture expectations are not updated.
- Ambiguity from mixed `GOOD`/`BAD` labels could confuse future maintainers unless test harness comments map labels to expected outcomes.
- Duplicate and near-duplicate cases may hide coverage gaps if not tied to distinct assertions.

### Study Notes
- hwdb structure appears line-oriented with:
  - non-indented match selectors,
  - indented property assignments.
- This fixture is useful for learning boundary rules:
  - record must include valid properties,
  - property syntax must be `KEY=VALUE`,
  - match lines cannot appear where properties are expected,
  - EOF handling must reject incomplete records.

