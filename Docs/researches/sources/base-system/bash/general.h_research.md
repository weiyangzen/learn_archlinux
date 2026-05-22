# Research: sources/base-system/bash/general.h

## Purpose
Global utility header defining widely used macros, type aliases, file-status/path constants, and prototypes for cross-cutting helpers in `general.c` (and related modules).

## Important symbols/config
- Utility macros: `savestring`, `STREQ`, `STREQN`, `FREE`, `RESIZE_MALLOCED_BUFFER`.
- Numeric bounds helpers: `TYPE_WIDTH`, `INT_STRLEN_BOUND`, `INT_BUFSIZE_BOUND`.
- Shell identifier rules: `legal_variable_starter`, `legal_variable_char`.
- File-status bits shared with lookup logic: `FS_EXISTS`, `FS_EXECABLE`, `FS_DIRECTORY`, `FS_READABLE`, etc.
- Path predicates: `ABSPATH`, `RELPATH`, `ISDIRSEP`, `PATHSEP`, `DOT_OR_DOTDOT`.
- Typedef suite for callback signatures (`sh_*func_t`) used across Bash internals.
- Prototypes for fd/path/tilde/group/posix utility functions.

## Dependencies
- Pulls in `bashtypes.h`, `chartypes.h`, I/O/memory headers (`unlocked-io.h`, `xmalloc.h`).

## Integration role
A foundational include for many source files; centralizes policy macros and shared API declarations to keep behavior consistent across modules.

## Risks
- Very broad scope can cause accidental macro collisions and hidden coupling.
- Inlined/string macros require careful argument safety to avoid side effects.

## Study notes
`FS_*` constants are critical glue between path search (`findcmd.c`) and file/permission semantics.
