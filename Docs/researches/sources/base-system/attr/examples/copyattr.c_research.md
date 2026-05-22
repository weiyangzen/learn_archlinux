# Research: `sources/base-system/attr/examples/copyattr.c`

## Purpose
Example C utility showing how to copy extended attributes (xattrs) between two files using `libattr`, with optional filtering and error-context hooks.

## Important Symbols / Config
- Includes:
- Project config: `config.h`.
- Standard libs: `sys/stat.h`, `stdlib.h`, `stdio.h`, `string.h`, `errno.h`, `stdarg.h`, `locale.h`.
- Optional libattr headers gated by configure macros:
- `HAVE_ATTR_ERROR_CONTEXT_H` -> `<attr/error_context.h>`
- `HAVE_ATTR_LIBATTR_H` -> `<attr/libattr.h>`
- Localization placeholder macro: `#define _(msg) (msg)` (no real i18n wired in this example).
- Error handling hooks:
- `error(struct error_context *ctx, const char *fmt, ...)`
- `quote(struct error_context *ctx, const char *pathname)`
- `quote_free(struct error_context *ctx, const char *name)`
- Context object:
- `struct error_context ctx = { error, quote, quote_free };`
- Attribute filter:
- `is_user_attr(...)` returns true only for names prefixed with `"user."`.
- Main flow:
- Validates `argc == 3` (`from`, `to`).
- Sets locale (`LC_MESSAGES`, `LC_CTYPE`).
- If `HAVE_ATTR_COPY_FILE` is available, calls:
- `attr_copy_file(argv[1], argv[2], is_user_attr, &ctx);`
- Otherwise prints unsupported message and fails.

## Dependencies
- Build-time configure results (feature macros in `config.h`).
- `libattr` API availability, especially `attr_copy_file`.
- Runtime file system xattr support on source/target paths.

## Integration Role
Demonstrates recommended `libattr` usage pattern for file-manager-style copy operations while intentionally excluding ACL copy semantics. It serves as reference code for integrators rather than a core library component.

## Risks / Caveats
- Explicitly does not copy ACLs; permissions behavior may diverge from full metadata copy expectations.
- `quote()` duplicates `pathname` twice and leaks one allocation (`pathname = strdup(pathname)` result is overwritten/not freed).
- `quote()` replaces bytes with high bit set by `?`; this is simplistic and may mangle multibyte encodings.
- Error output uses global `errno` at print time; if modified before logging, message accuracy could degrade.
- Behavior depends on compile-time macros; in reduced builds, feature path is disabled.

## Study Notes
- The example comments document why ACLs are excluded and direct callers to `libacl` (`perm_copy_file`) for ACL transfer.
- `is_user_attr` demonstrates policy control point for attribute namespaces.
- Good file for understanding attr library extension points (`filter` + `error_context`) and compatibility guards.
