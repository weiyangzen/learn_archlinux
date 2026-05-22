# Research: `util.sh.in`

## Purpose
General-purpose helper module for membership checks, path handling, safe directory/file operations, and controlled sourcing.

## Important Symbols / Config
- `in_array(needle, haystack...)`: generic membership test.
- `is_array(varname)`: detects array attribute via `${!v@a}`.
- `canonicalize_path(path)`: returns physical path for existing dirs (`pwd -P`), otherwise echoes input unchanged.
- `dir_is_empty(path)`: tests emptiness including dotfiles.
- `cd_safe(path)`: `cd` with fatal localized error on failure.
- `ensure_writable_dir(dirtype, dirpath)`: create/check writable directory, returns failure with detailed message.
- `source_safe(file...)`: temporarily disables `extglob`, sources file, exits `E_MISSING_FILE` on failure, then restores extglob state.
- `append_once(ref, value)`: appends token to string var only if not present.

## Dependencies
- Sources `util/error.sh` and `util/message.sh` for structured failures.
- External commands: `mkdir`, `pwd`, shell builtins.

## Integration Role
Foundational utility layer consumed by config/schema and other modules to standardize safety checks and error handling.

## Risks
- `append_once` uses regex-style `[[ ... =~ ... ]]` on space-delimited strings; values containing regex metacharacters/spaces can behave unexpectedly.
- `source_safe` exits process on failure, so callers must treat source files as required.

## Study Notes
- Extglob toggle in `source_safe` avoids side effects from callers that rely on specific glob behavior.
