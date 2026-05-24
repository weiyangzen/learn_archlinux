# Research: sources/graphics/mesa/include/KHR/khrplatform.h

Source group: `group-020648-e5c449554c18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/include/KHR/khrplatform.h`

**Purpose**
- Central Khronos portability header that standardizes primitive types, boolean enum values, and API calling-convention macros used by EGL/OpenGL ES/Vulkan-adjacent Khronos C headers.
- Shields downstream API headers from platform/compiler ABI differences (Windows import/`__stdcall`, Android visibility, ARMCC attributes, LP64 vs LLP64 pointer sizing).

**Important symbols / configuration**
- Include guard: `__khrplatform_h_`.
- Linkage/call ABI macros:
  - `KHRONOS_APICALL` (e.g., `__declspec(dllimport)` on `_WIN32`, visibility attribute on `__ANDROID__`, empty for static/default).
  - `KHRONOS_APIENTRY` (`__stdcall` on Win32 desktop).
  - `KHRONOS_APIATTRIBUTES` (`__softfp` on `__ARMCC_2__`).
- Capability macros:
  - `KHRONOS_SUPPORT_INT64` and `KHRONOS_SUPPORT_FLOAT` set per platform branch.
- Integer/time/type aliases:
  - `khronos_int{8,16,32,64}_t`, `khronos_uint{8,16,32,64}_t`.
  - `khronos_intptr_t` / `khronos_uintptr_t`, `khronos_ssize_t` / `khronos_usize_t`.
  - `khronos_float_t` (guarded by float support).
  - `khronos_utime_nanoseconds_t`, `khronos_stime_nanoseconds_t` (guarded by int64 support).
- Enum/boolean:
  - `KHRONOS_MAX_ENUM` default `0x7FFFFFFF`.
  - `khronos_boolean_enum_t` with `KHRONOS_FALSE`, `KHRONOS_TRUE`, and force-size sentinel.

**Dependencies**
- Primarily `<stdint.h>`; uses `<inttypes.h>` on VMS/SGI branch.
- Driven by preprocessor environment macros (`_WIN32`, `_WIN64`, `__ANDROID__`, `__STDC_VERSION__`, `__SIZEOF_LONG__`, `__SIZEOF_POINTER__`, etc.).
- No Mesa-local includes; this is externally maintained Khronos registry infrastructure.

**Integration role**
- Acts as a foundational include for Khronos client API headers (`#include <KHR/khrplatform.h>`).
- Ensures binary compatibility and consistent public type surface across toolchains/platforms; indirectly impacts all ABI-exposed Khronos function declarations and typedefs in the tree.

**Risks / edge cases**
- ABI sensitivity: changing pointer-related typedef backing types can alter C++ name mangling; header explicitly mitigates this with conditional `KHRONOS_USE_INTPTR_T`.
- Platform macro mis-detection can cause wrong calling convention or import/export annotation, leading to link/runtime breakage.
- Older/legacy compiler branches remain; low-usage paths may be under-tested.
- Boolean enum note matters: code should treat nonzero as true, not compare strictly to `KHRONOS_TRUE`.

**Study notes**
- The CHERI-oriented pointer-size comment is key: this file balances modern correctness (`intptr_t`) against ABI stability.
- `KHRONOS_BOOLEAN_ENUM_FORCE_SIZE` pattern is a common Khronos technique to force 32-bit enum storage in C APIs.
- Header comment records upstream provenance and semantic-change commit, useful when auditing divergence from Khronos upstream.

