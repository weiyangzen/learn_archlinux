# Research: `sources/base-system/bash/examples/misc/aliasconv.sh`

## Purpose
`aliasconv.sh` performs the same csh-alias-to-Bash conversion as `aliasconv.bash`, but in a more portable/older shell style using backticks and `sh` execution.

## Important Symbols and Flow
- `trap 'rm -f $TMPFILE' ...` and `mktemp`: lifecycle and temp script management.
- `T='\t'`: explicit tab separator for csh alias parsing.
- Embedded `mkalias()` function in temp file:
  - Empty aliases -> empty Bash alias.
  - Aliases with `#`/`!` -> converted to function with `command ...`.
  - Others -> escaped single-quoted alias text.
- Input preprocessing:
  - Protects `'` before wrapping alias text in single quotes.
  - Converts `name<TAB>value` into `mkalias name 'value'` lines.
- Output postprocessing maps csh variable references to Bash equivalents (`PWD`, `TERM`, `HOME`, `USER`, `PS1`).

## Dependencies
- Runtime: `/bin/bash` shebang, but uses `sh $TMPFILE` for generated script execution.
- Tools: `mktemp`, `sed`, `cat`.
- Input: tab-delimited alias records.

## Integration Role
Acts as a compatibility-oriented variant of `aliasconv.bash` in examples/misc, useful for systems where strict Bash-only constructs are avoided in generated execution path.

## Risks and Edge Cases
- Mixed shell assumptions (`#!/bin/bash` + `sh $TMPFILE`) can vary by platform.
- Backtick command substitutions and heavy escaping are harder to maintain and audit.
- Same parser limitations as `.bash` variant: naming regex constraints and partial history syntax support.

## Study Notes
- Good comparison point against `aliasconv.bash` for modernization patterns (`$(...)`, `$'\t'`, `$BASH` vs legacy forms).
- Conversion model is intentionally lightweight and best-effort, not a full csh grammar parser.
