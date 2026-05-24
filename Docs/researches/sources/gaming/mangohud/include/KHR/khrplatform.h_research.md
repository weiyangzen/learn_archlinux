# Research: sources/gaming/mangohud/include/KHR/khrplatform.h

Source group: `group-017896-96cbab52aa99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/mangohud/include/KHR/khrplatform.h`

**Purpose**
- Canonical Khronos platform abstraction header for ABI-stable primitive types and calling-convention macros used by Khronos client API headers.
- Defines cross-platform integer/pointer/time/boolean types so EGL/OpenGL-family headers can compile consistently across toolchains/OSes.
- Carries upstream provenance notes (EGL-Registry, last semantic change commit) and permissive Khronos license.

**Important symbols / configuration**
- Export/call macros:
  - `KHRONOS_APICALL` (dllimport/visibility/static-link behavior)
  - `KHRONOS_APIENTRY` (`__stdcall` on Win32 non-static)
  - `KHRONOS_APIATTRIBUTES` (`__softfp` on old ARMCC)
- Feature flags:
  - `KHRONOS_SUPPORT_INT64`
  - `KHRONOS_SUPPORT_FLOAT`
- Core typedef families:
  - Fixed-width ints: `khronos_int{8,16,32,64}_t`, unsigned variants
  - Pointer/size-sensitive: `khronos_intptr_t`, `khronos_uintptr_t`, `khronos_ssize_t`, `khronos_usize_t`
  - Optional: `khronos_float_t`, nanosecond time typedefs
  - Enum boolean: `khronos_boolean_enum_t` with `KHRONOS_FALSE/TRUE`
- ABI padding constant: `KHRONOS_MAX_ENUM` (`0x7FFFFFFF`).

**Dependencies**
- Standard headers selected by platform:
  - Primarily `<stdint.h>`
  - `<inttypes.h>` on some legacy branches.
- No project-local includes; purely foundational type/config header.

**Integration role**
- Intended include path: `#include <KHR/khrplatform.h>`.
- Serves as a low-level dependency for vendored Khronos API headers in MangoHud’s include tree, ensuring generated/consumed API signatures match platform ABI expectations.
- Centralizes platform/compiler conditionals so higher-level API headers stay mostly platform-neutral.

**Risks / maintenance concerns**
- Vendored snapshot may lag upstream Khronos updates; platform/compiler edge cases can drift over time.
- ABI break risk if `KHRONOS_STATIC`, `_WIN32`, or calling convention macros are inconsistent across translation units.
- Legacy platform branches and LLP64/LP64 handling are correct by intent but fragile if downstream overrides typedef assumptions.
- Modifying this file locally can create subtle binary incompatibilities with external Khronos-dependent libraries.

**Study notes**
- Treat as third-party ABI contract, not app logic.
- When debugging symbol/calling issues on Windows/Android, inspect `KHRONOS_APICALL`/`KHRONOS_APIENTRY` expansion first.
- For type-size bugs, verify active preprocessor branch (`_WIN64`, C standard macros, compiler defines) and resulting typedef widths.

