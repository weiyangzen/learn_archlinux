# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/bits/long-double.h

Source group: `group-002759-c1ad7b3e8c85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-opt/bits/long-double.h`

- **Purpose**
  - Defines compile-time policy macros for `long double` math availability in the `ldbl-opt` sysdeps path.
  - Controls whether dedicated `long double` math interfaces are exposed, or effectively disabled based on ABI/type mode.

- **Important symbols / configuration**
  - `__LONG_DOUBLE_MATH_OPTIONAL 1`  
    - Marks `long double` math support as optional in this configuration.
  - `__NO_LONG_DOUBLE_MATH 1` (conditionally set when `!__LONG_DOUBLE_128__`)  
    - Disables `long double` math when the build is not in `long double == 128-bit` mode.
  - `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI 0`  
    - Explicitly states this variant does **not** redirect `long double` interfaces to a `_Float128` ABI.

- **Dependencies / conditionals**
  - Depends on preprocessor environment:
    - `__NO_LONG_DOUBLE_MATH` (guarded redefinition behavior).
    - `__LONG_DOUBLE_128__` (compiler/target mode indicator).
  - No runtime dependencies; purely compile-time feature gating.

- **Integration role**
  - Acts as a low-level ABI/config switch used by glibc headers and math symbol-selection logic in `sysdeps/ieee754/ldbl-opt`.
  - Helps ensure the exposed math API matches the target’s `long double` representation and selected ABI strategy.

- **Risks / edge cases**
  - Mis-set `__LONG_DOUBLE_128__` can produce incorrect API exposure (missing or wrong `long double` math entry points).
  - Inconsistent macro state across translation units may cause build/link mismatches.
  - The hardcoded `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI 0` means code assuming redirection behavior must not rely on this path.

- **Study notes**
  - Compare with other glibc `bits/long-double.h` variants (non-`ldbl-opt`, arch-specific) to understand alternative ABI policies.
  - Trace where `__NO_LONG_DOUBLE_MATH` is consumed in math headers to map exact symbol/overload effects.


