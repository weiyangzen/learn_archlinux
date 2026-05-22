# Research: sources/base-system/bash/lib/intl/plural-exp.h

## Purpose
Declares AST model and parser/evaluator interfaces for gettext plural expressions.

## Important Symbols / Config
- `enum expression_operator`: unary/binary/ternary plural expression ops.
- `struct expression`: node with `nargs`, op, and union (`num` or child pointers).
- `struct parse_args`: parser input/output carrier.
- Context-sensitive naming macros (`_LIBC`, `IN_LIBINTL`, tools build) for ABI separation.
- `HAVE_STRUCT_INITIALIZER` compile-time capability test.

## Dependencies
- None beyond C runtime; consumed by parser/evaluator implementation units.

## Integration Role
Common contract between parser, evaluator, and extraction code in intl/plural handling.

## Risks
- ABI sensitivity: structure and symbol naming must stay aligned across libc/libintl/gettext-tools build modes.

## Study Notes
- Header comments explicitly justify symbol renaming to support incompatible internal changes across build contexts.
