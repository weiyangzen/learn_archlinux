# Research: sources/base-system/bash/include/intprops-internal.h

## Purpose
Implements robust integer property and overflow-detection machinery (mostly gnulib-derived), supporting checked arithmetic across compilers and C standards.

## Important Symbols / Config
- Include guard: `_GL_INTPROPS_INTERNAL_H`.
- Core type/property macros: `_GL_TYPE_SIGNED`, `_GL_EXPR_SIGNED`, `_GL_TYPE_WIDTH`, `_GL_INT_MINIMUM`, `_GL_INT_MAXIMUM`.
- Builtin feature probes:
  - `_GL_HAS_BUILTIN_ADD_OVERFLOW`
  - `_GL_HAS_BUILTIN_MUL_OVERFLOW`
  - `_GL_HAS_BUILTIN_OVERFLOW_P`
- Checked op wrappers:
  - `_GL_INT_ADD_WRAPV`, `_GL_INT_SUBTRACT_WRAPV`, `_GL_INT_MULTIPLY_WRAPV`
- Generic fallback engine:
  - `_GL_INT_OP_WRAPV`, `_GL_INT_OP_CALC`, `_GL_INT_OP_WRAPV_VIA_UNSIGNED`
- Range overflow predicates:
  - `_GL_INT_ADD_RANGE_OVERFLOW`, `_GL_INT_SUBTRACT_RANGE_OVERFLOW`, `_GL_INT_MULTIPLY_RANGE_OVERFLOW`
- Compiler workarounds for EDG, GCC bugs, Clang bugs, OpenVMS limits compatibility.

## Dependencies
- Includes `<limits.h>`.
- Optionally includes `<stdckdint.h>` for C23 integration in specific conditions.
- Relies on compile-time macros like `__GNUC__`, `__clang__`, `__has_builtin`, `__STDC_VERSION__`.

## Integration Role
Foundational arithmetic-safety substrate used directly and via `stdckdint.in.h` macros to avoid undefined behavior from signed overflow.

## Risks
- Assumes two’s-complement signed integers without padding bits.
- Highly macro-driven logic can be difficult to audit and debug when expanded.
- Behavior quality depends on correctness of compiler feature detection.

## Study Notes
- The file prioritizes correctness across hostile/legacy toolchains, not readability.
- Contains deliberate bug-specific branches (e.g., GCC 91450, overflow builtins reliability windows).
