# Research: sources/base-system/acl/examples/copyperm.c

## Purpose
Thin wrapper example around higher-level ACL/attr library routine `perm_copy_file()` to copy permission metadata from one file to another.

## Important Symbols/Config
- Custom error callback `error(struct error_context *ctx, const char *fmt, ...)` formats message and appends `strerror(errno)`.
- Global `struct error_context ctx = { error };` passed into copy function.
- Main operation: `ret = perm_copy_file(argv[1], argv[2], &ctx);`.
- Locale initialization for message handling:
  - `setlocale(LC_MESSAGES, "")`
  - `setlocale(LC_CTYPE, "")`

## Dependencies
- Headers from attr/acl internal interfaces:
  - `attr/error_context.h`
  - `attr/libattr.h`
  - `acl/libacl.h`
- Standard C libs: stdio, stdarg, errno, locale.

## Integration Role
Shows integration at library-abstraction level rather than raw `acl_get_file`/`acl_set_file` APIs, demonstrating how project-provided helpers encapsulate ACL and extended-attribute permission copying.

## Risks
- Behavior depends on internals of `perm_copy_file`; this file itself provides limited visibility into what metadata subset is copied.
- Error reporter ignores `ctx` payload and assumes `errno` remains meaningful at call time.
- Requires internal headers; may not build as a standalone external example without project include structure.

## Study Notes
- Useful contrast with `copy-acl.c`: low-level ACL manipulation vs library-level convenience API.
