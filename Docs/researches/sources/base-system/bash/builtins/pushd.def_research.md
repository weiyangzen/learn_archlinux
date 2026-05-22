# Research: sources/base-system/bash/builtins/pushd.def

## Purpose
Implements directory stack builtins `pushd`, `popd`, and `dirs` plus helper APIs for dirstack access and mutation.

## Important symbols and config
- Entry points: `pushd_builtin`, `popd_builtin`, `dirs_builtin`.
- Global stack storage:
  - `static char **pushd_directory_list`
  - `directory_list_size`, `directory_list_offset`.
- Core helpers: `cd_to_string`, `change_to_temp`, `add_dirstack_element`, `get_dirstack_index`, `clear_directory_stack`, `pushd_error`.
- Public integration hooks: `get_dirstack_from_string`, `set_dirstack_element`, `get_directory_stack`.
- Supports options `-n`, rotation by `+N/-N`, display modes `-c/-l/-p/-v`.

## Dependencies
- Compile gate: `$DEPENDS_ON PUSHD_AND_POPD`.
- Uses `cd_builtin`, working-directory helpers, and tilde formatting (`polite_directory_format`).
- Provides loadable-builtin doc/struct definitions under `LOADABLE_BUILTIN`.

## Integration role
Maintains shell-level directory stack state used by user workflows and tilde/dirstack expansion logic.

## Risks and edge cases
- Rotation/index semantics are subtle (left/right counting and special `0` handling).
- Stack mutations rely on manual allocation/shift logic; memory correctness is critical.
- `pushd -n` stores argument path without chdir verification, potentially persisting non-canonical entries.

## Study notes
- Test interoperability with `PWD` changes done outside these builtins.
- Validate `dirs +/-N` behavior against docs and historical Bash behavior.
