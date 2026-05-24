# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-96/include/bits/iscanonical.h

Source group: `group-002756-d9c9b02764eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/include/bits/iscanonical.h`

### Purpose
This header is a target-specific wrapper for the `ldbl-96` (80-bit extended precision `long double`) IEEE-754 configuration in glibc. It layers local declarations on top of the generic `bits/iscanonical.h` via `#include_next`.

### Important symbols / configuration
- `#include_next <bits/iscanonical.h>`
  - Pulls in the next header with the same name from the include search chain (typically the generic definition).
- `_ISOMAC`
  - Guard used in glibc to hide internal declarations when building strict exported headers.
- `libm_hidden_proto (__iscanonicall)`
  - Declares an internal hidden-visibility prototype for `__iscanonicall` (the `long double` canonicality check variant).

### Dependencies
- Depends on:
  - A prior `bits/iscanonical.h` in the include path.
  - glibc internal macro definitions for `libm_hidden_proto`.
  - Build-time definition behavior for `_ISOMAC`.

### Integration role
This file bridges generic canonical-check interfaces with `ldbl-96`-specific `long double` internals used by libm/glibc internals, while avoiding exposure in ISO/public header mode.

### Risks / pitfalls
- `#include_next` is include-order sensitive; incorrect include paths can break resolution.
- `_ISOMAC` gating mistakes can accidentally expose or hide internal ABI details.
- Architecture/`long double` format mismatches (`ldbl-96` vs other ABIs) can cause wrong symbol expectations.

### Study notes
- To understand behavior fully, inspect the included generic `bits/iscanonical.h` and where `__iscanonicall` is defined/used.
- Track how `libm_hidden_proto` maps to visibility attributes in this glibc tree to confirm ABI/internal linkage intent.

