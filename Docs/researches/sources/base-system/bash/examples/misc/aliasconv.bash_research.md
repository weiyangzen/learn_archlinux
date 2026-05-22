# Research: `sources/base-system/bash/examples/misc/aliasconv.bash`

## Purpose
`aliasconv.bash` converts csh-style alias definitions from stdin into Bash-compatible output, emitting either `alias` lines or Bash functions when csh history-style expansions are detected.

## Important Symbols and Flow
- `trap 'rm -f $TMPFILE' ...`: ensures temp cleanup on exit/signals.
- `TMPFILE=$(mktemp -t cb.XXXXXX)`: creates scratch script for staged conversion.
- `T=$'\t'`: tab delimiter used to parse csh alias output format (`name<TAB>value`).
- `mkalias()` (generated in temp file):
  - Empty value -> `alias name="''"`
  - Value containing `#` or `!` -> emits a function using `command ...`
  - Otherwise emits single-quoted Bash alias with quote escaping.
- Input transform:
  - Protects single quotes.
  - Wraps each parsed alias as `mkalias name 'body'`.
- Final normalization (`sed`): rewrites common csh vars (`$cwd`, `$term`, `$home`, `$user`, `$prompt`) to Bash vars (`$PWD`, `$TERM`, `$HOME`, `$USER`, `$PS1`).

## Dependencies
- Runtime: `/bin/bash` (via shebang and `$BASH`), `mktemp`, `sed`, `cat`, standard shell utilities.
- Input contract: expects csh alias lines separated by a literal tab.

## Integration Role
This script is a focused converter utility in Bash examples. It likely serves standalone use or as a component pattern reused by broader conversion tools (e.g., `cshtobash`) for alias migration from csh to Bash shells.

## Risks and Edge Cases
- Assumes tab-delimited input and restricted alias names (`[a-zA-Z0-9_-]*` in sed pattern).
- Escaping logic is fragile for complex quoting or unusual metacharacters.
- Function conversion only recognizes limited history syntax (`!*`, `!:N`).
- Uses `$BASH` to execute generated script; behavior depends on environment having it set correctly.

## Study Notes
- Core technique: generate an intermediate Bash script (`mkalias` calls), then execute it to centralize conversion logic.
- Demonstrates practical shell migration strategy: lexical rewrite + semantic fallbacks (functions for nontrivial aliases).
