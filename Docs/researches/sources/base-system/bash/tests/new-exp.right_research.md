# Research: `sources/base-system/bash/tests/new-exp.right`

## Purpose
Expected output baseline consumed by test harness diff checks for deterministic regression validation.

## Important Symbols / Config
- `basename`: `new-exp.right`
- `extension`: `.right`
- `encoding`: `utf-8`
- `shebang`: `(none)`
- `referenced test assets`: `./new-exp.tests`, `./new-exp10.sub`, `./new-exp13.sub`, `./new-exp2.sub`, `./new-exp3.sub`
- `declared variables (sample)`: (none obvious)
- `declared functions (sample)`: `foo ()`, `foo ()`, `bar () { echo < <(cat x1) }`, `bar ()`

## Dependencies
- Bash test harness runtime in `sources/base-system/bash/tests`

## Integration Role
- Compared against actual stdout/stderr snapshots to detect regressions in behavior and diagnostics.

## Risks
- Encoding-sensitive content; locale/charset drift can cause false negatives.
- Contains long output lines; normalization/wrapping in tooling may corrupt baseline comparisons.
- Golden-output fragility: harmless message formatting changes can break tests.

## Study Notes
- File stats: `144994` bytes, `810` lines, detected type `ASCII text, with very long lines (9895)`.
- Decode path: `utf-8`; non-ASCII character count: `38`.
- Key shell option lines: `set -- 'ab' 'cd ef' '' 'gh'`
- Function declarations seen: `foo ()` | `foo ()` | `bar () { echo < <(cat x1) }` | `bar ()`
- Keyword density hints: declare:17, local:3, set:1, test:3, function:2
