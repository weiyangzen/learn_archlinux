# setattr.def research

## Purpose
Implements attribute-oriented builtins `export` and `readonly` through shared attribute engine `set_or_show_attributes`.

## Important symbols and behavior
- Entry points: `export_builtin`, `readonly_builtin`.
- `set_or_show_attributes(list, attribute, nodefs)`: unified parser and mutator for `-f/-n/-p` and array-specific flags.
- Handles assignments inline (`name=value`, `+=`) and applies `do_assignment_no_expand` before setting attrs.
- Function handling with `-f`: resolves via `find_function`, validates exportability.
- Display helpers: `show_all_var_attributes`, `show_local_var_attributes`, `show_var_attributes`, `var_attribute_string`.
- POSIX-influenced output differences (`declare` vs builtin name, function-def suppression).

## Dependencies
- Core: `shell.h`, `execute_cmd.h`, `flags.h`, `common.h`, `bashgetopt.h`, `builtext.h`.
- Optional `ARRAY_VARS` path calls `declare_builtin` for array assignment forms.
- Uses variable attribute macros (`SETVARATTR`, `readonly_p`, `exported_p`, etc.).

## Integration role
- Canonical layer for exported/readonly state transitions and listing output format.
- Supports declaration ecosystem (`declare`/`local` interactions) through shared attribute-printing helpers.

## Risks
- Mixed responsibilities: parsing, assignment, attr mutation, and rendering in one function.
- Error-mode differences in POSIX vs default can produce subtle utility-status divergences.
- Exporting functions/invalid identifiers is security and compatibility sensitive.

## Study notes
- Compare reuse boundaries with `declare` implementation for potential refactor opportunities.
- Exercise tests for `-n readonly`, array flags, and function export restrictions.
