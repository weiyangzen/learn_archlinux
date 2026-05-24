# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/include/bits/iscanonical.h

Source group: `group-002751-1f1f783cc719`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/include/bits/iscanonical.h`

### Purpose
Architecture/ABI-specific wrapper header for canonical floating-point checks in the `ldbl-128ibm` sysdeps path. It extends the generic `bits/iscanonical.h` behavior with a conditional internal declaration for long-double handling.

### Important Symbols and Configuration
- `#include_next <bits/iscanonical.h>`
  - Pulls in the next header in include search order, preserving base definitions while allowing this sysdeps override layer.
- `_ISOMAC`
  - If defined, internal glibc declarations are suppressed (typical for strict ISO namespace exposure).
- `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI == 0`
  - Gate for whether `long double` is *not* redirected to `_Float128` ABI. Only in this case does this header declare a hidden long-double canonical-check symbol.
- `libm_hidden_proto (__iscanonicall)`
  - Internal hidden prototype for `__iscanonicall`, indicating libm-private symbol visibility/control.

### Dependencies
- Depends on upstream `bits/iscanonical.h` for baseline interfaces.
- Depends on glibc internal macro environment:
  - `_ISOMAC`
  - `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI`
  - `libm_hidden_proto` (from glibc internal headers/macros).

### Integration Role
This file is a thin sysdeps specialization point: it keeps generic canonical-check definitions and conditionally adds internal long-double symbol plumbing for the IBM 128-bit long-double ABI variant. It helps ensure the right internal entry points are available for math/runtime builds under the correct ABI mode.

### Risks / Gotchas
- ABI-guard sensitivity: incorrect `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI` configuration could expose or omit `__iscanonicall` unexpectedly.
- Include-order dependence: `#include_next` relies on correct header search layering; misconfigured include paths can silently alter behavior.
- Internal/external namespace split: misuse of `_ISOMAC` can leak or hide internals incorrectly.

### Study Notes
- Trace where `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI` is defined for target configurations.
- Compare sibling sysdeps `bits/iscanonical.h` variants to understand ABI branching strategy.
- Follow `libm_hidden_proto` expansion to confirm symbol visibility and linkage implications in libm builds.

