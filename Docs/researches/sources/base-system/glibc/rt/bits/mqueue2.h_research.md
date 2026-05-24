# Research: sources/base-system/glibc/rt/bits/mqueue2.h

Source group: `group-002573-266b8891c723`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/rt/bits/mqueue2.h`

### Purpose
Internal glibc fortify header that adds argument-shape validation around `mq_open` (POSIX message queue open). It enforces valid call forms and catches misuse at compile time where possible.

### Important Symbols / Configuration
- Include guard contract:
  - Requires `_FCNTL_H`; hard-errors if included directly (must come via `<mqueue.h>`).
- Public/alias declarations:
  - `mq_open(const char *__name, int __oflag, ...)`
  - `__mq_open_2(const char *__name, int __oflag)` (2-arg internal path)
  - `__mq_open_alias(...)` via `__REDIRECT_NTH` to actual `mq_open`
- Fortify diagnostics (GCC vararg-pack path):
  - `__mq_open_wrong_number_of_args`: only 2 or 4 args allowed.
  - `__mq_open_missing_mode_and_attr`: if `O_CREAT` is set, require mode+attr (4 args total).
- Conditional implementations:
  - `#ifdef __va_arg_pack_len`: GCC-style fortify wrapper with `__builtin_constant_p(__oflag)` checks.
  - `#elif __fortify_use_clang`: clang overload-based fortify using `__attribute_overloadable__`, with explicit unavailable/error overloads.

### Dependencies
- Types/macros from surrounding headers: `mqd_t`, `mode_t`, `struct mq_attr`, `O_CREAT`.
- Glibc fortify infrastructure: `__fortify_function`, `__NTH`, `__THROW`, `__nonnull`, clang fortify helper macros, `__errordecl`.
- Compiler feature support:
  - GCC vararg-pack builtins (`__va_arg_pack_len`, `__va_arg_pack`).
  - Clang overload/error attributes in fortify mode.

### Integration Role
- Sits in glibc header layer as a safety shim between user code and libc symbol resolution.
- Preserves runtime ABI behavior (calls alias/internal entry points) while adding compile-time API correctness checks.
- Part of broader `_FORTIFY_SOURCE`-style hardening to reduce silent misuse of variadic libc APIs.

### Risks / Edge Cases
- Compile-time checks depend on constant folding of `__oflag`; non-constant flags reduce enforcement precision.
- Behavior differs by compiler path (GCC vararg logic vs clang overload machinery), so diagnostics may not be identical.
- As an internal `bits/` header, direct inclusion or out-of-order includes trigger hard failure.

### Study Notes
- Key rule encoded: `mq_open` must be called with either:
  - 2 args: `name, oflag`
  - 4 args: `name, oflag, mode, attr` (required when `oflag & O_CREAT`)
- Good follow-up for understanding: compare with neighboring glibc fortify headers for similar variadic checks and compiler-conditional patterns.

