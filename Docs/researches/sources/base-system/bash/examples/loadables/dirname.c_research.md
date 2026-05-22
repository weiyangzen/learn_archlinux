# Research: sources/base-system/bash/examples/loadables/dirname.c

## Purpose
`dirname` builtin implementing POSIX dirname component extraction.

## Important Symbols/Config
- `dirname_builtin` strips trailing slashes, handles all-slash and no-slash edge cases, prints directory component.
- Uses strict no-option/one-arg contract.

## Dependencies
- Bash builtin scaffolding and C string operations.

## Integration Role
In-process replacement for external `dirname` command.

## Risks
- Mutates argument buffer in place during slash trimming.

## Study Notes
Complements `basename.c`; both are straightforward portability helpers.
