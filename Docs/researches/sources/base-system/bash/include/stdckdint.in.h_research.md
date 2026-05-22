# Research: sources/base-system/bash/include/stdckdint.in.h

## Purpose
Provides C23-like checked integer arithmetic macros (`ckd_add/sub/mul`) backed by Bash/gnulib internal overflow logic.

## Important Symbols / Config
- Include guard: `_GL_STDCKDINT_H`.
- Includes `intprops-internal.h`.
- Macros:
  - `ckd_add(r, a, b)`
  - `ckd_sub(r, a, b)`
  - `ckd_mul(r, a, b)`
- Return contract: boolean overflow indicator; low-order result bits stored in `*r`.

## Dependencies
- Requires `bool` and the `_GL_INT_*_WRAPV` macros from `intprops-internal.h`.

## Integration Role
Thin compatibility facade so code can use checked arithmetic style independent of native C23 library availability.

## Risks
- Macro arguments should be side-effect-free; repeated evaluation concerns apply.
- Semantics depend on lower-layer portability assumptions in `intprops-internal.h`.

## Study Notes
- This file is intentionally minimal because all complexity is delegated.
