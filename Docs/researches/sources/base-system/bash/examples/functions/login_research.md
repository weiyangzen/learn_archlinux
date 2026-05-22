# Research: sources/base-system/bash/examples/functions/login
- Purpose: Replaces shell builtins `login` and `newgrp` with functions that `exec` external programs.
- Important symbols/config: `login(){ exec login "$@"; }`, `newgrp(){ exec newgrp "$@"; }`.
- Dependencies: External `login` and `newgrp` binaries.
- Integration role: Compatibility patch for older Bourne-like shells lacking equivalent builtins.
- Risks: `exec` replaces current shell process; unintended invocation ends current session context.
- Study notes: Very small shim, primarily historical portability glue.
