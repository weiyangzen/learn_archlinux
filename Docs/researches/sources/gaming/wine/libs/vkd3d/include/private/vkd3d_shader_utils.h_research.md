# Research: sources/gaming/wine/libs/vkd3d/include/private/vkd3d_shader_utils.h

Source group: `group-020257-425cd6a4464a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/vkd3d/include/private/vkd3d_blob.h`
- **Purpose**: Private declaration for creating a D3D-style blob object (`ID3D10Blob`) from raw memory.
- **Important symbols/config**:
  - `HRESULT vkd3d_blob_create(void *buffer, SIZE_T size, ID3D10Blob **blob);`
- **Dependencies**:
  - `windows.h`, `d3dcommon.h` for `HRESULT`, `SIZE_T`, `ID3D10Blob`.
- **Integration role**:
  - Bridge utility for shader/compiler-style APIs that exchange binary payloads via COM blob interfaces.
- **Risks**:
  - Ownership/lifetime contract is not visible here (copy vs wrap semantics must be confirmed in implementation).
- **Study notes**:
  - Inspect implementation to confirm memory ownership, thread-safety, and returned error codes on null/zero-size inputs.

### `sources/gaming/wine/libs/vkd3d/include/private/vkd3d_common.h`
- **Purpose**: Core private utility header: platform abstraction, logging/debug framework, low-level math/bit helpers, atomics, sync primitives, and dynamic loading wrappers.
- **Important symbols/config**:
  - Debug env wiring: `VKD3D_DEBUG_ENV`, `VKD3D_DEBUG_ENV_NAME`.
  - Logging macros/channels: `TRACE/WARN/FIXME/ERR/MESSAGE`, `VKD3D_DECLARE_DEBUG_CHANNEL`, `VKD3D_DEFAULT_DEBUG_CHANNEL`.
  - Shader container tags: `TAG_DXBC`, `TAG_DXIL`, `TAG_SHDR`, etc.
  - Utility inlines: `align`, `vkd3d_log2i`, `vkd3d_ctz`, `vkd3d_f32_from_f16`, range/overflow checks.
  - Atomics: `vkd3d_atomic_*`.
  - Mutex/cond wrappers: `vkd3d_mutex_*`, `vkd3d_cond_*`.
  - DSO wrappers: `vkd3d_dlopen/dlsym/dlclose/dlerror`.
- **Dependencies**:
  - Build config via `config.h`; platform headers (`windows.h`, optional `pthread.h`, `dlfcn.h`, compiler intrinsics).
  - `vkd3d_types.h` for VKD3D-specific types/callbacks.
- **Integration role**:
  - Foundational header included widely by private code; normalizes behavior across Windows/POSIX and compiler variants.
- **Risks**:
  - Some helpers have preconditions (`vkd3d_log2i` undefined for `0`).
  - Macro-heavy logging can hide control flow and side effects.
  - Fallback atomic paths rely on CAS loops and correctness of platform feature macros.
  - Debug channel name length capped (`name[15]`) with static assert.
- **Study notes**:
  - Treat as “contract hub”: verify compile-time feature macros in `config.h`.
  - Map which modules define custom debug channels and how env flags are parsed.
  - Audit call sites of `vkd3d_unreachable()` and manual overflow helpers for safety assumptions.

### `sources/gaming/wine/libs/vkd3d/include/private/vkd3d_memory.h`
- **Purpose**: Memory allocation wrappers with VKD3D-style error logging and small duplication helpers.
- **Important symbols/config**:
  - `vkd3d_malloc/realloc/calloc/free`, `vkd3d_strdup`, `vkd3d_memdup`.
  - `bool vkd3d_array_reserve(...)` declaration for growable arrays.
- **Dependencies**:
  - C stdlib/string, plus `vkd3d_common.h` for `ERR`/assert helpers.
- **Integration role**:
  - Centralizes allocation behavior and diagnostics for private code paths.
- **Risks**:
  - Wrappers log OOM but still return `NULL`; callers must always check.
  - `vkd3d_realloc` overwrites `ptr` on failure path in this inline style at call site if misused.
- **Study notes**:
  - Confirm consistent null-check discipline in callers.
  - Review `vkd3d_array_reserve` implementation for overflow handling and growth policy.

### `sources/gaming/wine/libs/vkd3d/include/private/vkd3d_shader_utils.h`
- **Purpose**: Private inline helpers for shader blob classification and reading shader code from files.
- **Important symbols/config**:
  - `vkd3d_shader_parse_dxbc_source_type(...)`: inspects DXBC sections, classifies as TPF (`SHDR/SHEX`) or DXIL (`DXIL`), defaults to DXIL if both exist.
  - `vkd3d_shader_code_from_file(...)`: reads entire `FILE*` into `vkd3d_shader_code`.
  - Local `S_ISREG` compatibility macro for Windows builds lacking it.
- **Dependencies**:
  - `vkd3d_shader.h` APIs/types, `sys/stat.h`, C stdio/alloc routines.
  - Tag constants from common headers (`TAG_SHDR`, `TAG_SHEX`, `TAG_DXIL`).
- **Integration role**:
  - Utility layer used by tools/tests or conversion paths that ingest DXBC/DXIL binaries.
- **Risks**:
  - Uses plain `malloc/realloc/free` (not `vkd3d_memory` wrappers), so logging semantics differ.
  - File-size probing uses `fstat` and then dynamic growth; large/untrusted inputs can stress memory.
  - Returns generic `VKD3D_ERROR` on several I/O failures; limited diagnostics unless `messages` is used upstream.
- **Study notes**:
  - Check ownership expectations of `shader->code` and required free routine at call sites.
  - Verify handling of empty files and mixed-section DXBC behavior in consumers.

### `sources/gaming/wine/libs/vkd3d/include/private/vkd3d_utf8.h`
- **Purpose**: Declaration for converting/copying wide strings to UTF-8.
- **Important symbols/config**:
  - `char *vkd3d_strdup_w_utf8(const WCHAR *wstr, size_t wchar_size);`
- **Dependencies**:
  - `vkd3d_common.h` (for `WCHAR` and shared utilities/macros).
- **Integration role**:
  - Encoding boundary helper for Windows wide-char data entering UTF-8-oriented logging/paths/messages.
- **Risks**:
  - Conversion behavior for invalid surrogate sequences not visible here.
  - Caller ownership/freeing contract should be confirmed in implementation.
- **Study notes**:
  - Review implementation for null handling, length semantics (`wchar_size` units), and error signaling.

### `sources/gaming/wine/libs/vkd3d/include/private/vkd3d_version.h`
- **Purpose**: Embeds version/VCS suffix for this build flavor.
- **Important symbols/config**:
  - `#define VKD3D_VCS_ID " (Wine bundled)"`
- **Dependencies**:
  - None in this file.
- **Integration role**:
  - Appended in version strings or diagnostics to identify that this is Wine-bundled VKD3D.
- **Risks**:
  - Hardcoded suffix can diverge from actual source provenance if packaging process changes.
- **Study notes**:
  - Trace where `VKD3D_VCS_ID` is concatenated to user-visible version output.

