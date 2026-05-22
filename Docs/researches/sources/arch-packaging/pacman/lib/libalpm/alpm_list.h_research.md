# Research: sources/arch-packaging/pacman/lib/libalpm/alpm_list.h

## Purpose
Public declaration set for the standalone `alpm_list_t` API.

## Important Symbols / Config
- `alpm_list_t` node structure with `data/prev/next`.
- Deallocator and comparator callbacks: `alpm_list_fn_free`, `alpm_list_fn_cmp`.
- Utility macro: `FREELIST`.
- Full function family: append/add/sort/remove/copy/find/diff/to_array helpers.

## Dependencies
- Depends only on `<stdlib.h>` by design.

## Integration Role
- Shared list contract between libalpm internals and frontends, reducing container reimplementation.

## Risks
- API exposes raw pointers and generic `void *`; type safety is caller-enforced.
- `FREELIST` assumes `free` is valid for inner data unless custom free is used elsewhere.

## Study Notes
- Header comments explicitly state standalone intent; this constraint informs portable use and maintenance.
