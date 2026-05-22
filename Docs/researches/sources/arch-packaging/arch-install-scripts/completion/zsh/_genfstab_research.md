# Research: `sources/arch-packaging/arch-install-scripts/completion/zsh/_genfstab`

## Purpose
Zsh completion definition for `genfstab`, covering identifier mode flags and path arguments for mountpoint scanning.

## Important Symbols And Config
- `#compdef genfstab`: binds completion to `genfstab`.
- `args` array defines:
  - `-h` / `--help`
  - `-p` (omit pseudofs mounts)
  - `-f` (prefix filter for mountpoints)
  - mutually exclusive identifier controls:
    - `(-U -L)-t` with enum tags: `LABEL UUID PARTLABEL PARTUUID`
    - `(-U -t)-L` (labels)
    - `(-L -t)-U` (UUIDs)
  - `:*:_path_files -/` for path-style trailing arguments.

## Dependencies
- Zsh completion primitives: `_arguments`, `_path_files`.

## Integration Role
Provides typed, conflict-aware option completion for `genfstab` during Arch installation setup, reducing invalid flag combinations and speeding command construction.

## Risks / Edge Cases
- Completes only documented short/long options in this script; any future CLI options require manual update.
- Path completion does not validate mountpoint semantics; it only suggests filesystem paths.

## Study Notes
- The mutually exclusive groups in `_arguments` are the key behavior (`(-A -B)` syntax), enforcing option compatibility at completion time.
- This file is intentionally minimal and declarative, with no custom helper functions.
