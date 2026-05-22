# Research: sources/base-system/bash/tests/misc/test-minus-e.1

## Purpose
Explores `set -e` behavior when toggled inside a `while` condition/body.

## Important symbols and config
- Creates sentinel `.file`.
- Loop condition: `while set -e ; test -r .file ; do`.
- On `y*` reply: `rm .file non-dash-file` intentionally includes likely-missing file.
- `set +e` at loop end toggles errexit off for next evaluation path.

## Dependencies
- Interactive input via `read reply`.
- Bash `set -e` semantics for compound commands.

## Integration role
Regression probe for errexit corner cases in loops, especially failures inside conditional control flow.

## Risks
- Subtle, version-dependent `set -e` semantics can produce surprising exits.
- Uses undeclared `non-dash-file` to force command failure side effects.

## Study notes
Pairs with `test-minus-e.2` to contrast different placement/order of `set -e` and `set +e`.
