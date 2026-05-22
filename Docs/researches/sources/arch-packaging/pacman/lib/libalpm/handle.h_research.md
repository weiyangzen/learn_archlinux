# handle.h Research

## Purpose
Defines internal `alpm_handle_t` layout and callback dispatch helper macros.

## Important Symbols And Config
- Dispatch macros: `EVENT`, `QUESTION`, `PROGRESS`.
- Struct includes db pointers, callback function/context pairs, path and policy lists, signature/download/sandbox flags, errno and lock fd.
- Declares `_alpm_handle_new/free/lock/unlock` and `_alpm_set_directory_option`.

## Dependencies
- Includes system types/regex/unistd and internal headers (`alpm_list.h`, `alpm.h`, `trans.h`, optional curl).

## Integration Role
- Core internal contract shared across nearly all libalpm modules.

## Risks
- High-coupling struct: field changes must be ref- High-coupling struct: field changes must be ref- High-coupling  wrong event payload types at compile-time-silent call sites.

## Study Notes
- Contains note that `usesyslog` may conceptually belong in frontend layer.
