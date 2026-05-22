# Research: `sources/base-system/bash/examples/complete/complete-examples`

## Purpose
Reference script containing early Bash programmable completion examples for builtins and selected external commands. It is an instructional catalog of `complete` usage patterns and small custom completer functions.

## Important Symbols / Config
- Core helper functions:
  - `_bash_def_completion`: emulates default bash completion fallback chain
  - `_redir_op`, `_redir_test`: detect redirection context and trigger filename completion
  - `_complete_meta_func`: completion for `complete`/`compgen` meta-options
  - `_make_targets`: extracts make targets from makefiles
  - `_configure_func`: parses `--help` output for long options
  - `_wait_func`, `_declare_func`, `_enable_func`, `_exec_func`, `_fc_func`, `_hash_func`, `_history_func`, `_set_func`, `_trap_func`
- Global option setup:
  - `shopt -s extglob`
- Completion registrations cover:
  - builtins (`builtin`, `cd`, `declare`, `enable`, `set`, `trap`, etc.)
  - job-control commands (`bg`, `fg`, `wait`, `jobs`, `disown`)
  - utility commands and file-type filtered examples (`gzip`, `bzip2`, `unzip`, `xv`, `perl`, network tools, TeX/PDF tools)

## Dependencies
- Bash completion internals (`COMP_WORDS`, `COMP_CWORD`, `COMPREPLY`, `complete`, `compgen`).
- External commands used inside functions: `jobs`, `grep`, `awk`, `sort`, `tr`, `mount`, shell command invocations for option extraction.

## Integration Role
- Documentation-by-example for developers writing custom completions.
- Provides reusable snippets but is not a production-optimized completion package.

## Risks
- Some comments explicitly mark incomplete logic (“not quite right yet”), so direct production reuse can cause inaccurate suggestions.
- Relies on parsing command output and local makefile conventions, which may fail across implementations.
- Uses legacy command lists/options from 2002 timeframe.

## Study Notes
- Useful for understanding composable completion design patterns:
  - contextual branching on previous token
  - option-mode vs argument-mode behavior
  - extension filtering with `-X` glob negation
  - filename completion fallback as safety net
