# Research: sources/graphics/mesa/src/mesa/glapi/glapi/libgl_public.c

Source group: `group-021597-f8d31a3b8702`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/glapi.h`

- **Purpose**: Public-facing GLAPI interface for Mesa’s dispatch system. Defines how `gl*` calls reach per-thread dispatch tables and current-context pointers, with platform-specific access paths.
- **Important symbols/configuration**:
  - `_GLAPI_EXPORT`: export/visibility macro (`__attribute__((visibility("default")))` on GCC, empty on Windows/other).
  - TLS globals: `_mesa_glapi_tls_Dispatch` and `_mesa_glapi_tls_Context` (`__THREAD_INITIAL_EXEC`).
  - Access macros:
    - `GET_DISPATCH()`
    - `GET_CURRENT_CONTEXT(C)`
    - Windows + non-shared GLAPI path uses function calls (`_mesa_glapi_get_dispatch/_context`) instead of direct TLS.
  - Core API:
    - Set/get context and dispatch table.
    - Dispatch table size query.
    - Proc lookup by name and offset (`_mesa_glapi_get_proc_address`, `_mesa_glapi_get_proc_offset`, `_glapi_get_proc_name`).
  - Optional platform hooks (`GLX_USE_APPLEGL` / `GLX_USE_WINDOWSGL`):
    - `_glapi_create_table_from_handle`
    - `_glapi_table_patch`
  - `_glapi_new_nop_table`: creates no-op dispatch table.
- **Dependencies**:
  - `util/macros.h`, `util/u_thread.h`, `util/detect_os.h`.
  - Forward dependency on `struct _glapi_table`; `struct gl_context` only via casting in macros.
- **Integration role**: Central ABI boundary for GL entrypoint dispatch; used by generated/public entry code and context-management code across Mesa and potentially non-Mesa GL loaders.
- **Risks**:
  - TLS vs function fallback behavior differs by platform/build flags; subtle bugs if assumptions about `GET_DISPATCH()` cost/semantics are wrong.
  - Casting `void *` context to `struct gl_context *` at macro sites can hide type misuse.
  - Proc-name/offset mapping correctness is critical for extension dispatch stability.
- **Study notes**:
  - Trace who defines and initializes TLS symbols.
  - Verify when `MAPI_MODE_SHARED_GLAPI` is set and how that changes call paths.
  - Follow generated dispatch table layout to understand offset contracts.

---

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/libgl_public.c`

- **Purpose**: Builds public GL entrypoints for libGL API bridge, selecting architecture-specific TLS assembly stubs when available, otherwise C-generated entries.
- **Important symbols/configuration**:
  - Includes `glapi/glapi_priv.h` first (private/internal setup).
  - Branch on `_GLAPI_ENTRY_ARCH_TLS_H`:
    - If defined: include arch TLS header, define `MAPI_TMP_STUB_ASM_GCC_NO_HIDDEN`.
    - Else: define `MAPI_TMP_DEFINES` and `MAPI_TMP_PUBLIC_ENTRIES_NO_HIDDEN` for C path.
  - Includes `glapi_mapi_tmp.h`, which likely expands macros into concrete entrypoint definitions.
- **Dependencies**:
  - `glapi_priv.h`
  - Optional arch header referenced by `_GLAPI_ENTRY_ARCH_TLS_H`
  - Generated/template header `glapi_mapi_tmp.h`
- **Integration role**: Thin compile-time switchboard connecting build-time architecture decisions to actual exported GL function entry implementations.
- **Risks**:
  - Macro contract with `glapi_mapi_tmp.h` is implicit; mismatched macro combinations can silently generate wrong symbol behavior.
  - Hidden/visibility semantics (`NO_HIDDEN`) can affect ABI/export expectations.
  - Arch TLS include path correctness is build-system critical.
- **Study notes**:
  - Inspect `glapi_mapi_tmp.h` to map macro sets to emitted entrypoints.
  - Confirm which platforms currently define `_GLAPI_ENTRY_ARCH_TLS_H` and why.

---

### FILE: `sources/graphics/mesa/src/mesa/glapi/glapi/meson.build`

- **Purpose**: Meson build recipe for `glapi_bridge` static library that packages public GLAPI bridge sources, generated files, and architecture TLS entry headers.
- **Important symbols/configuration**:
  - `subdir('gen')`: pulls in generated artifacts used later.
  - `bridge_glapi_files` includes:
    - `libgl_public.c`
    - `../entry_x86-64_tls.h`, `../entry_x86_tls.h`, `../entry_ppc64le_tls.h`
    - `glapi_mapi_tmp_h` (generated/template product variable).
  - Conditional additions for DRI on Apple/Windows:
    - `glapi_gentable_c`, `main_dispatch_h`
  - Compile args:
    - Base: `gcc_lto_quirk`
    - Windows platform: `-D_GDI32_`
  - `libglapi_bridge = static_library(...)`:
    - `build_by_default : false`
    - includes Mesa-wide include dirs and deps (`dep_thread`, `idep_mesautil`).
- **Dependencies**:
  - Meson vars from outer scope: `with_dri`, `with_dri_platform`, `with_platform_windows`, include dir vars, `c_msvc_compat_args`, generated-file vars.
- **Integration role**: Defines the bridge artifact consumed by larger Mesa/libGL build graph; controls when platform-specific dispatch-table helpers are compiled in.
- **Risks**:
  - Conditional file inclusion can create platform-specific symbol gaps if assumptions drift.
  - `build_by_default : false` means downstream target wiring must explicitly pull this library.
  - Cross-compiler arg composition (`c_args : [c_msvc_compat_args, bridge_glapi_args]`) depends on correct list structure/expansion.
- **Study notes**:
  - Track where `libglapi_bridge` is linked to ensure it is actually built in intended configurations.
  - Confirm generated vars (`glapi_mapi_tmp_h`, `glapi_gentable_c`) definitions in `gen/` for reproducibility and dependency ordering.

