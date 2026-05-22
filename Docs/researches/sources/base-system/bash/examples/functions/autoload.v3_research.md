# Research: sources/base-system/bash/examples/functions/autoload.v3
- Purpose: Third-generation autoloader that defers `FPATH` resolution until first function invocation (closer to ksh semantics).
- Important symbols/config: `_aload` installs shim calling `_autoload_resolve` at runtime; supports `autoload -p`/`-u` and registry updates.
- Dependencies: `getopts`, `eval`, `declare -F`/`unset -f` patterns, `FPATH` splitting via subshell with `IFS`.
- Integration role: Better lazy-loading behavior for mutable environments where function files may appear later.
- Risks: Runtime failure deferred to first call; still unquoted expansions in resolver loops; shim generation remains `eval`-based.
- Study notes: Semantically strongest early variant; useful for studying lazy resolution versus eager registration tradeoffs.
