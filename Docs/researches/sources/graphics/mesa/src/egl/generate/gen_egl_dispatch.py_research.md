# Research: sources/graphics/mesa/src/egl/generate/gen_egl_dispatch.py

Source group: `group-020893-23ec61918c5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/egl/generate/egl.xml`
- **Purpose:** Primary EGL registry input (Khronos-style XML) defining EGL types, enums/bitmasks, commands, core feature versions (`EGL_VERSION_1_0` … `1_5`), and extension-to-symbol mappings.
- **Important symbols/config:**  
  `types` (ABI typedefs/opaque handles), `commands` (API signatures), `feature` blocks (core version promotion), `extensions` blocks (opt-in capability sets), `alias` and `protect` attributes, and large reserved enum ranges by vendor.
- **Dependencies:** External platform headers (`KHR/khrplatform.h`, `EGL/eglplatform.h`), platform structs (`wl_*`, `AHardwareBuffer`), plus internal generator consumers that parse Khronos registry schema.
- **Integration role:** Canonical symbol source for code generation; `gen_egl_dispatch.py` pulls function metadata from XML via `genCommon.getFunctions(...)` and maps names to dispatch behavior from `eglFunctionList.py`.
- **Risks:**  
  Name/signature drift vs supplemental XMLs (`egl_other.xml`) can silently break generation or ABI expectations; many aliases/overlapping values are intentional but make manual editing error-prone; extension gating relies on accurate macro/feature mapping.
- **Study notes:** Treat as authoritative API catalog; when adding/patching dispatch entries, verify command exists here (or in supplemental XML), and confirm extension membership and alias behavior.

## `sources/graphics/mesa/src/egl/generate/eglFunctionList.py`
- **Purpose:** Declarative dispatch policy table for EGL entrypoints used by `gen_egl_dispatch.py`.
- **Important symbols/config:**  
  `_eglFunc(...)` helper sets defaults for `static`, `public`, `inheader`, `prefix`, `extension`, `retval`; `method` controls vendor lookup strategy (`none`, `display`, `device`, `current`, `custom`); `EGL_FUNCTIONS` is the ordered source list.
- **Dependencies:** Function names must match parsed XML commands (`egl.xml` + `egl_other.xml`); generator expects exact method semantics and argument types.
- **Integration role:** Bridges “what functions exist” (XML) and “how to dispatch each” (method/visibility metadata). Also decides which functions get generated stubs vs `NULL` dispatch slots.
- **Risks:**  
  Table drift from XML names causes lookup failures; wrong `method` breaks runtime routing; default visibility/static behavior can unintentionally hide/export symbols; many core functions marked `"none"` imply implementation must exist elsewhere.
- **Study notes:** This file is the quickest control point for enabling/disabling generated stubs, choosing dispatch owner (display/device/current), and adding extension entrypoints.

## `sources/graphics/mesa/src/egl/generate/egl_other.xml`
- **Purpose:** Supplemental registry for extension commands/types missing from the main `egl.xml`.
- **Important symbols/config:** Adds Wayland-related commands, `eglGetSyncValuesCHROMIUM`, `eglGetMscRateANGLE`, and `EGL_MESA_gl_interop` command signatures plus interop struct forward declarations.
- **Dependencies:** Relies on EGL base types from main registry and external struct types (Wayland, Mesa interop headers).
- **Integration role:** Passed alongside `egl.xml` to generator so `EGL_FUNCTIONS` entries not present in main registry can still resolve and generate.
- **Risks:**  
  Duplicate command names across XML files must stay signature-compatible; mismatches (even subtle typedef differences) can create generated prototype inconsistencies.
- **Study notes:** Check this file first when a function exists in `EGL_FUNCTIONS` but cannot be found in Khronos `egl.xml`.

## `sources/graphics/mesa/src/egl/generate/gen_egl_dispatch.py`
- **Purpose:** Generates EGL dispatch header/source from XML function signatures + dispatch policy metadata.
- **Important symbols/config:**  
  CLI: `target` (`header|source`), `xml_files`, `--bind-wl-display`; key functions: `fixupEglFunc`, `generateHeader`, `generateSource`, `generateDispatchFunc`, `getDefaultReturnValue`; generated tables: `__EGL_DISPATCH_FUNC_NAMES` and `__EGL_DISPATCH_FUNCS`.
- **Dependencies:** `eglFunctionList`, `genCommon` (from Mesa `glapi/new`), parsed function model fields (`name`, `rt`, `decArgs`, `callArgs`, `args`, `hasReturn`), and runtime lookup helpers (`__eglDispatchFetchByDisplay/Device/Current`).
- **Integration role:** Produces compile-time stubs and dispatch index ABI used by libEGL/glvnd-style vendor routing.
- **Risks:**  
  Default return inference may be wrong for new/unknown return typedefs (`0` fallback); `display/device` dispatch requires exact argument type match or generation aborts; conditional exclusion of Wayland functions (`"Wayland"` substring filter) is brittle to naming changes.
- **Study notes:** Deterministic name sorting stabilizes generated indices; when adding new APIs, update both XML inputs and `EGL_FUNCTIONS`, then verify generated prototypes, guard macros, and dispatch method correctness.

