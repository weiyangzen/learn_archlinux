# Research: sources/base-system/bash/CWRU/sh-redir-hack

## Purpose
Tiny parser hack note for `parse.y` enabling shell syntax compatibility for redirection before subshell compound commands (example: `< file (command)`) when compiled with `-DREDIRECTION_HACK`.

## Important Symbols / Config
- Parser production to add under `subshell`:
- `redirections '(' list ')'` alternative.
- Compile-time gate:
- `#if defined (REDIRECTION_HACK)` controls whether grammar accepts this form.
- Semantic actions under hack:
- `$3->redirects = $1;`
- `$3->flags |= CMD_WANT_SUBSHELL;`
- `$$ = $3;`
- Fallback behavior without macro: `yyerror(); YYABORT;`.

## Dependencies
- Directly depends on Bash parser grammar (`parse.y`) and command AST field conventions (`redirects`, `flags`, `CMD_WANT_SUBSHELL`).
- Requires recompilation with CPP define `REDIRECTION_HACK`.

## Integration Role
Provides an opt-in compatibility extension for historical `sh` behavior (not default). It modifies parse-time construction of subshell command nodes to attach pre-parsed redirections.

## Risks
- Grammar conflict/regression risk in parser states when introducing an extra `subshell` alternative.
- Non-standard behavior divergence if enabled broadly.
- Maintenance risk: patch is minimal and undocumented beyond snippet; no tests included.

## Study Notes
- Represents a targeted compatibility shim rather than a complete feature.
- Should be treated as a local experimental patch requiring parser conflict checks and behavioral tests.
