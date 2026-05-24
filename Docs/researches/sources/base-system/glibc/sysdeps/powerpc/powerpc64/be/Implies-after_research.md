# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/Implies-after

Source group: `group-002899-2375ba4f43e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/Implies`

- **Purpose**: Declares an implicit sysdeps relationship for the PowerPC64 big-endian (`be`) variant, pulling in the generic `powerpc/powerpc64` sysdeps layer.
- **Important symbols/configuration**: Contains only one path token: `powerpc/powerpc64`. In glibc sysdeps resolution, this acts as a selection hint rather than executable code.
- **Dependencies**: Depends on the existence of the referenced sysdeps directory (`powerpc/powerpc64`) and its own `Implies`/feature files.
- **Integration role**: Ensures the `be` sub-architecture inherits base PowerPC64 behavior before more specific overrides are applied.
- **Risks**: Very low direct risk, but wrong ordering or wrong implied path could silently select incorrect ABI or implementation files during build.
- **Study notes**: Useful to map together with neighboring `Implies*` files to understand final sysdeps precedence for `powerpc64/be`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/Implies-after`

- **Purpose**: Adds post-selection sysdeps requirements for floating-point ABI/type formats on PowerPC64 big-endian.
- **Important symbols/configuration**:
  - `ieee754/ldbl-128ibm`: selects IBM extended `long double` format (double-double style ABI).
  - `ieee754/ldbl-opt`: long-double option layer.
  - `ieee754/dbl-64`: 64-bit `double`.
  - `ieee754/flt-32`: 32-bit `float`.
- **Dependencies**: Requires those IEEE754 sysdeps directories and consistent compiler/ABI support for IBM long double format.
- **Integration role**: Locks floating-point type layout and math/ABI expectations after base arch selection, which is critical for libc symbol ABI compatibility.
- **Risks**: High ABI sensitivity; changing any of these entries can break binary compatibility, math behavior consistency, or cross-toolchain interoperability.
- **Study notes**: Correlate with PowerPC64 LE and non-`be` variants to see where `long double` format diverges (IBM 128 vs IEEE quad) and how glibc keeps ABI-specific builds separated.

