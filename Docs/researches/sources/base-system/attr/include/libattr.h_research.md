# Research: sources/base-system/attr/include/libattr.h

## Purpose
Declares higher-level libattr copy/action APIs for propagating extended attributes between files/fds with configurable permission/error policy.

## Important Symbols / Config
- Forward declaration: `struct error_context`.
- Copy APIs (`EXPORT`):
  - `attr_copy_file(src_path, dst_path, check, ctx)`
  - `attr_copy_fd(src_path, src_fd, dst_path, dst_fd, check, ctx)`
- Policy/check callbacks:
  - `int (*check)(const char *, struct error_context *)` for per-attribute decisions.
- Backward compatibility function:
  - `attr_copy_check_permissions(...)` kept explicitly for older callers.
- Action constants:
  - `ATTR_ACTION_SKIP`
  - `ATTR_ACTION_PERMISSIONS`
- Policy helper:
  - `attr_copy_action(...)`.

## Dependencies
- Relies on `EXPORT` symbol visibility convention from build system.
- Coupled with `error_context.h` semantic model (forward declared here).
- Depends conceptually on lower-level xattr interfaces (directly or through wrapper implementation in source files).

## Integration Role
Acts as a convenience/coordination API above raw get/set/remove/list calls, enabling file tree copy tools and archival workflows to centralize attribute filtering and permission handling.

## Risks
- Callback-driven permission logic can produce inconsistent behavior across callers if policies differ.
- ABI stability pressure: old compatibility entrypoints must remain even if internal policy evolves.
- Path + fd mixed signatures require careful caller consistency to avoid diagnostics that refer to wrong object names.

## Study Notes
- Header is intentionally minimal; behavior is mostly defined by implementation and callback contract.
- Presence of `ATTR_ACTION_*` suggests standardized action outcomes expected by copy pipeline internals.
