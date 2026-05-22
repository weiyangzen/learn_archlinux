# Research: sources/base-system/bash/examples/loadables/whoami.c

## Purpose
Implements a loadable `whoami` builtin that prints the current user name.

## Important symbols/config
- `whoami_builtin(WORD_LIST *list)`: rejects options/extra args, then prints `current_user.user_name`.
- Calls `get_current_user_info()` if user info cache is uninitialized.

## Dependencies
- Bash internals: `current_user` state from shell core, `builtins.h`, `bashgetopt.h`, `common.h`.
- libc stdio for printing.

## Integration role
Provides shell-native identity query equivalent to external `whoami`.

## Risks
- Depends on shell-maintained user cache; unusual NSS/account states can still affect resolved name.

## Study notes
- Minimal but demonstrates accessing Bash global user context from a loadable.
