# Research: sources/base-system/power-profiles-daemon/.ci/fail_skipped_tests.py

Source group: `group-004359-3a79a413f336`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/power-profiles-daemon/.ci/fail_skipped_tests.py`

### Purpose
CI guard script that parses a JUnit-style XML report and fails the job if any test suite reports skipped tests. It enforces a strict policy: no skipped tests allowed in CI.

### Important Symbols / Configuration
- `format_title(title)`: helper that renders a Unicode box around an error message for visible CI logs.
- `tree = etree.parse(sys.argv[1])`: reads XML report path from first CLI argument.
- `tree.xpath("/testsuites/testsuite")`: expects suites under `<testsuites><testsuite ...>`.
- `suite.get("skipped")` + `int(skipped) != 0`: core policy check.
- `sys.exit(1)`: immediate failure on first suite with skips.

### Dependencies
- External: `lxml.etree` (non-stdlib XML parser).
- Stdlib: `sys`.
- Runtime assumption: Python 3 (`#!/usr/bin/python3`).

### Integration Role
Lives under `.ci/`, so it is likely called by CI pipeline after tests generate XML. It acts as a post-test quality gate, complementing normal pass/fail status by rejecting partial execution (skips).

### Risks / Edge Cases
- Missing argument (`sys.argv[1]`) causes `IndexError`.
- Missing or non-numeric `skipped` attribute causes `TypeError`/`ValueError`.
- XPath is strict; different report roots/namespace layouts may silently skip suites and not enforce policy.
- Exits on first violation; does not report all offending suites.
- Unicode box characters may render poorly in some minimal CI terminals.

### Study Notes
- This script enforces execution completeness, not test correctness.
- If adapting across CI systems, verify JUnit XML shape and whether `skipped` is per-suite or per-case.
- A robustness improvement would be argument validation and clearer error messages for malformed reports.

