# Research: sources/graphics/mesa/src/gallium/targets/wgl/gallium_wgl.def.in

Source group: `group-021347-c6a55fa8ca33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/targets/wgl/gallium_wgl.def.in`
- **Purpose:** Windows module-definition template for the Gallium WGL DLL export table.
- **Important symbols/configuration:**
  - Exports `Drv*` WGL ICD entry points with `@N` stdcall decoration (32-bit ABI detail).
  - Exports `stw_*` helper/control APIs and `_mesa_glapi_*` dispatch/proc lookup symbols (cdecl, no suffix).
- **Dependencies:** Requires matching symbol names from linked objects/libraries (`libwgl`, GLAPI/STW layers) and correct `.def` generation in build.
- **Integration role:** Defines the DLL ABI surface visible to `OPENGL32.DLL`/consumers; this is the contract boundary for driver loading and context/pixelformat operations.
- **Risks:**
  - ABI breakage if exported names/calling conventions diverge from implementation.
  - Arch/calling-convention mismatch can cause unresolved entry points or runtime crashes.
  - Exporting internal-ish symbols (`stw_*`) increases compatibility surface to maintain.
- **Study notes:** Compare this list with actual symbol providers and with generated `gallium_wgl.def` output for 32/64-bit differences.

### `sources/graphics/mesa/src/gallium/targets/wgl/meson.build`
- **Purpose:** Build recipe for the Gallium WGL shared library.
- **Important symbols/configuration:**
  - `custom_target('gallium_wgl.def', ...)` generates final module-def file from `.def.in`.
  - `gallium_wgl_name = get_option('gallium-wgl-dll-name')` controls output DLL name.
  - `shared_library(..., vs_module_defs: wgl_def, name_prefix: '', install: true)` builds/install DLL with explicit exports.
  - `link_whole : [libwgl]` plus `link_with` core Mesa/Gallium libs.
  - Driver dependencies include `driver_swrast`, `driver_d3d12`, `driver_zink`, `winsys_d3d12_wgl`.
- **Dependencies:** Meson options/macros, generated DEF tooling (`gen_vs_module_defs_normal_command`), and optional driver/winsys targets.
- **Integration role:** Assembles one Windows-facing OpenGL DLL artifact and ties together STW, GLAPI, Gallium core, and selected backends.
- **Risks:**
  - Feature toggle mismatches between exported API and linked driver set can fail build or runtime behavior.
  - `link_whole` may pull large/static content and increase coupling.
- **Study notes:** Inspect project options controlling `GALLIUM_*` feature macros and verify they align with symbols expected by `wgl.c` and `.def.in`.

### `sources/graphics/mesa/src/gallium/targets/wgl/wgl.c`
- **Purpose:** WGL target bootstrap/runtime glue for Gallium on Windows; chooses backend screen, presents buffers, and handles DLL lifecycle.
- **Important symbols/configuration:**
  - Driver-selection state: `use_llvmpipe`, `use_d3d12`, `use_zink`, `created_driver_name`.
  - `wgl_screen_create_by_name(...)`: maps driver string to backend screen constructors (`llvmpipe`, `d3d12`, `zink`, `softpipe`) under compile-time `#ifdef`s.
  - `wgl_screen_create(...)`: builds software winsys (`gdi_create_sw_winsys`), reads `LIBGL_ALWAYS_SOFTWARE` and `GALLIUM_DRIVER`, then tries ordered fallback drivers.
  - `wgl_present(...)`: backend-specific present path (GDI display for llvmpipe/softpipe, `d3d12_wgl_present`, or `flush_frontbuffer` for zink).
  - `wgl_get_adapter_luid(...)` guarded by `WINVER >= 0xA00`, using STW callback if available.
  - `stw_winsys` vtable wiring (`screen_create`, `present`, framebuffer hook, name hook).
  - `DllMain(...)`: process/thread attach/detach init/cleanup via `stw_init`, `stw_init_thread`, `stw_cleanup_thread`, `stw_cleanup`; process-termination path sets `stw_dev = NULL` to avoid unsafe teardown ordering.
- **Dependencies:** Windows API (`windows.h`), STW device/winsys layer, GDI software winsys, Gallium `pipe_screen/context`, and optional backend public headers.
- **Integration role:** Runtime bridge between Windows WGL entry flow and Mesa/Gallium backend creation/presentation; central point for backend policy and lifecycle safety.
- **Risks:**
  - If `GALLIUM_DRIVER` is set and invalid, code intentionally stops fallback after first attempt.
  - `wgl_present` includes explicit assumption that no interposing layer wraps resources/screens; comment notes fragility.
  - Global backend flags are process-global; multi-context/multi-adapter behavior relies on current design assumptions.
  - Cleanup during process termination is intentionally partial; resource leaks are accepted to avoid unsafe ordering.
- **Study notes:** Follow callers in STW/`libwgl` for how `stw_winsys` hooks are consumed, and validate how exported `Drv*` entry points reach this initialization/present path.

