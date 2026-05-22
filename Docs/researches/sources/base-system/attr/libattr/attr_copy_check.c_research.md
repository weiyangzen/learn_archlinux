# Research: sources/base-system/attr/libattr/attr_copy_check.c

## Purpose
Defines the default attribute-filter callback used by xattr copy helpers.

## Important symbols/config
- `attr_copy_check_permissions(const char *name, struct error_context *ctx)`:
  - returns `attr_copy_action(name, ctx) == 0`.
  - In effect: copy attribute unless policy action is non-zero (e.g., `skip`/`permissions`).

## Dependencies
- `attr/libattr.h` for action constants/prototypes.
- `error_context.h` for callback signature compatibility.
- `config.h` include for build feature consistency.

## Integration role
This is the default policy function injected when callers of `attr_copy_file`/`attr_copy_fd` pass `NULL` for `check`. It connects low-level copy loops to administrator configuration in `xattr.conf`.

## Risks
- Behavior fully depends on `attr_copy_action` semantics; any changes there propagate globally.
- Naming can mislead: function name suggests permission-only handling, but actual logic is generic action filter.

## Study notes
- Very small but important seam for testing: replacing callback allows custom policy injection without editing copy logic.
