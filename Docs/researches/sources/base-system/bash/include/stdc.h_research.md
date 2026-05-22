# Research: sources/base-system/bash/include/stdc.h

## Purpose
Compatibility macro layer to let source compile across ANSI C, pre-ANSI C, GNU extensions, and mixed compiler environments.

## Important Symbols / Config
- Include guard: `_STDC_H_`.
- Prototype wrapper: `PARAMS(protos)` (either full prototype or empty `()`).
- Stringize wrapper: `CPP_STRING(x)` (real `#x` when available).
- Legacy keyword fallbacks for non-`__STDC__` modes:
  - `inline`, `signed`, `volatile`, `restrict`
- `__attribute__` fallback to empty for very old GCC.
- `INLINE` macro prefers `inline` under GCC.

## Dependencies
- Compiler predefined macros (`__STDC__`, `__GNUC__`, `__cplusplus`).
- Configure macro `HAVE_STRINGIZE`.

## Integration Role
Shared foundational compatibility include for many Bash headers/sources.

## Risks
- Legacy macro remapping can interact poorly with modern diagnostics/static analysis.
- Behavior depends strongly on compiler mode flags.

## Study Notes
- Historical artifact still relevant because Bash keeps broad portability targets.
