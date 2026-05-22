# Research: sources/arch-packaging/pacman/build-aux/print-failed-test-output

- Purpose: Reads line-delimited JSON test results and prints detailed sections only for failed tests.
- Important symbols/config:
  - Shebang `#!/usr/bin/python` (generic python executable).
  - `print_result(result)` formats separators, test `name`, command string, and `stdout`.
  - Failure filter: `if result['result'] == 'FAIL':`.
- Dependencies: Python runtime with `json` and `sys` stdlib modules; input file expected as first CLI arg with one JSON object per line.
- Integration role: CI/test debugging tool that reduces noise by surfacing only failed case output from aggregated result logs.
- Risks:
  - Shebang ambiguity (`python` vs explicit `python3`) can break on systems lacking `python` shim.
  - No defensive parsing for malformed JSON lines or missing keys.
  - Only prints `stdout`; failures requiring `stderr` context may be under-reported.
- Study notes:
  - Size/type: 482 bytes, Python executable script, ASCII text.
  - Strongly coupled to a specific result schema: `name`, `command`, `result`, `stdout`.
