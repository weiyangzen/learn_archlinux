# Research: `sources/base-system/bash/examples/complete/cdfunc`

## Purpose
Standalone example completion function for `cd` (`_comp_cd`) demonstrating directory completion behavior with `CDPATH`, tilde expansion, and optional `cdable_vars` support.

## Important Symbols / Config
- Function: `_comp_cd()`
- Completion registration:
  - `complete -o filenames -o nospace -o bashdefault -F _comp_cd cd`
- Internal state variables:
  - `cur`, `_skipdot`, `_cdpath`, plus index locals `i j k`
- Behaviors:
  - normalizes `IFS`
  - expands leading `~` via `eval`
  - if `CDPATH` absent or absolute/relative path prefix provided, uses direct `compgen -d`
  - otherwise expands each `CDPATH` entry and strips base prefix from completion candidates
  - falls back to variable completion (`compgen -v`) when `shopt -q cdable_vars` and no directory match
  - appends trailing `/` when there is exactly one matching directory and readline would otherwise miss it

## Dependencies
- Bash programmable completion primitives (`complete`, `compgen`, `COMPREPLY`, `shopt`).
- Uses pattern matching with `extglob`-style token `@(./*|../*|/*)`.

## Integration Role
- Minimal teaching/reference script for command-specific completion.
- Encapsulates one command (`cd`) and can be sourced independently from the larger `bash_completion` file.

## Risks
- Uses `eval` for tilde expansion; low but non-zero quoting risk if modified incorrectly.
- `CDPATH` string rewriting logic is compact and can be fragile when unusual path contents appear.

## Study Notes
- Good compact example of multi-source completion list construction and post-processing.
- Demonstrates a practical pattern for preserving default behavior while layering command semantics (`CDPATH`, `cdable_vars`).
