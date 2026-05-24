# Research: sources/base-system/usbutils/ccan/container_of/container_of.h

Source group: `group-009214-4e33e7cf9abc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/usbutils/ccan/container_of/container_of.h`

### Purpose
Provides CCAN-style macros to recover an enclosing struct pointer from a pointer to one of its members (`container_of` pattern), plus related offset helpers and null-safe variant. This is low-level infrastructure for intrusive data structures and callback contexts.

### Important symbols / configuration
- `container_of(member_ptr, containing_type, member)`
  - Core macro: subtracts `container_off(containing_type, member)` from `member_ptr`.
  - Adds compile-time type validation via `check_types_match(*(member_ptr), ((containing_type *)0)->member)`.
- `container_of_or_null_(void *member_ptr, size_t offset)`
  - Inline helper that returns `NULL` when input is `NULL`; otherwise subtracts offset.
- `container_of_or_null(member_ptr, containing_type, member)`
  - Null-safe wrapper around `container_of_or_null_`, still includes type check expression.
- `container_off(containing_type, member)`
  - Alias to `offsetof(containing_type, member)`.
- `container_of_var(member_ptr, container_var, member)`
  - Deduces container type from a variable when `HAVE_TYPEOF` is enabled.
  - Fallback path uses `container_off_var`.
- `container_off_var(var, member)`
  - Offset from a variable’s inferred type (`typeof`) or pointer arithmetic fallback.
- Build/config switch:
  - `HAVE_TYPEOF` (from `../config.h`) controls GNU `typeof` usage vs portable fallback.

### Dependencies
- Standard: `<stddef.h>` for `size_t`/`offsetof`.
- Internal headers:
  - `../config.h` for feature macros (`HAVE_TYPEOF`).
  - `../check_type/check_type.h` for `check_types_match` compile-time type checking.

### Integration role
This header is a foundational utility likely reused across usbutils’ embedded CCAN components. It standardizes safe-ish container/member pointer conversions and avoids duplicated pointer-arithmetic idioms across modules.

### Risks / edge cases
- Undefined behavior if `member_ptr` is not actually pointing to `member` inside a valid `containing_type` object.
- `container_of` (non-null variant) does not guard against `NULL`; passing `NULL` yields invalid pointer arithmetic.
- Type checking is compile-time only and depends on `check_types_match` semantics; runtime misuse still possible.
- GNU-extension behavior differs when `HAVE_TYPEOF` is off (less strict/fewer inferred checks in fallback macros).
- Pointer arithmetic assumptions rely on standard object layout rules and correct member names.

### Study notes
- Compare semantics with Linux kernel `container_of`; this version includes explicit `container_of_or_null`.
- Understand why `+ check_types_match(...)` is appended: enforces type compatibility while preserving resulting pointer value.
- Review fallback branches (`!HAVE_TYPEOF`) for portability tradeoffs and weaker type inference.
- When auditing call sites, verify null-handling expectations and that member pointers originate from actual container instances.

