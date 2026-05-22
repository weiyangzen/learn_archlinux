# Research: sources/base-system/bash/config-top.h

## Purpose
Static policy/default configuration header for Bash features not directly controlled by autoconf probing.

## Important symbols/config
- Behavior defaults and UX policies:
  - `CONTINUE_AFTER_KILL_ERROR`, `BREAK_COMPLAINS`, `CD_COMPLAINS`, `ONESHOT`, `V9_ECHO`, signal-reporting toggles.
- Path and prompt defaults:
  - `DEFAULT_PATH_VALUE`, `STANDARD_UTILS_PATH`, `DEFAULT_LOADABLE_BUILTINS_PATH`, `PPROMPT`, `SPROMPT`.
- Startup/runtime options:
  - `DEFAULT_BASHRC`, optional system bashrc/logout defines.
  - `KSH_COMPATIBLE_SELECT`, `CHECKWINSIZE_DEFAULT`, `CHECKHASH_DEFAULT`.
- Feature toggles and limits:
  - `MULTIPLE_COPROCS`, `OPTIMIZE_SEQUENTIAL_ARRAY_ASSIGNMENT`, `FATAL_READERROR`, `HISTEXPAND_DEFAULT`, `ASSOC_KVPAIR_ASSIGNMENT`, `PATSUB_REPLACE_DEFAULT`.
  - recursion limits `EVALNEST_MAX`, `SOURCENEST_MAX`.
- Tempfile implementation preferences:
  - `USE_MKTEMP`, `USE_MKSTEMP`, `USE_MKDTEMP`.

## Dependencies
- Included by `config.h` template; interacts with later fixups in `config-bot.h`.

## Integration role
- Encodes distribution/build maintainer policy choices and default shell behavior semantics.
- Serves as high-level knob surface for downstream builders before configure-generated specialization.

## Risks
- Changing defaults here can alter user-visible shell behavior globally.
- Some defines are conditionally nullified later (e.g., in `config-bot.h`), so assumptions must be validated after full config preprocessing.

## Study notes
- This file is the key for understanding why default runtime behavior differs from strict POSIX or historical shell expectations.
