# Research: sources/gaming/wine/dlls/winemac.drv/macdrv_cocoa.h

Source group: `group-019748-0f9a2ae938c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winemac.drv/keyboard.c`
- **Purpose:** Translates macOS keyboard/input-source events into Win32 keyboard semantics (VKs, scan codes, HKLs, dead keys, IME flow, hotkeys).
- **Important symbols/config:**
  - `default_map[128]`: baseline Mac keycode -> Win VK/scan mapping, with `fixed` entries.
  - `macdrv_compute_keyboard_layout()`: dynamic remapping pipeline using `UCKeyTranslate` and collators.
  - Layout registry: `struct layout`, `layout_list`, `layout_list_mutex`, `macdrv_layout_list_needs_update`.
  - IME/layout APIs: `macdrv_ActivateKeyboardLayout`, `macdrv_GetKeyboardLayoutList`, `macdrv_ImeToAsciiEx`, `macdrv_ToUnicodeEx`, `macdrv_MapVirtualKeyEx`, `macdrv_VkKeyScanEx`.
  - `is_ime_hkl()`: IME HKL detection from LANGID/high bits.
- **Dependencies:** Carbon/Text Input (`UCKeyTranslate`, `UCCreateCollator`, `TISInputSourceRef`), Wine user/syscalls (`NtUser*`, `NtInitializeNlsFiles`), thread-local `macdrv_thread_data`.
- **Integration role:** Core keyboard backend for `winemac.drv`; consumes Cocoa-side events (`KEY_PRESS`, `KEY_RELEASE`, `KEYBOARD_CHANGED`, `HOTKEY_PRESS`) and emits hardware-like input into Wine’s USER input pipeline.
- **Risks/edge cases:**
  - Very heuristic symbol mapping (`symbol_vkeys`) can mis-assign on rare layouts.
  - `next_layout_id` monotonic `WORD` can eventually wrap in pathological long-lived sessions.
  - Dead-key/state behavior depends on accurate modifier synthesis (`last_modifiers` + `lpKeyState`).
  - Provided snippet includes one suspicious initializer (`{ '{', VK_OEM_4,  },`) that would be invalid C as-is.
- **Study notes:** Trace from `macdrv_keyboard_changed()` -> `macdrv_compute_keyboard_layout()` -> `macdrv_key_event()`/`macdrv_ToUnicodeEx()` to understand layout-dependent behavior and IME interaction.

## `sources/gaming/wine/dlls/winemac.drv/macdrv.h`
- **Purpose:** Main internal header for Mac USER/GDI driver integration points in Wine.
- **Important symbols/config:**
  - Global config toggles (`allow_vsync`, `allow_set_gamma`, `allow_software_rendering`, callbacks).
  - `struct macdrv_thread_data`: per-thread event queue + keyboard mapping/state.
  - Window/cursor/input/display/OpenGL function declarations exported across driver units.
  - Utility inlines: rect conversions, message helpers, registry/string helpers.
- **Dependencies:** Pulls in Wine NTUSER/GDI headers, `unixlib`, debug framework, and Cocoa bridge header.
- **Integration role:** Contract surface between subsystems (`keyboard.c`, `mouse.c`, `opengl.c`, window management, clipboard, IME).
- **Risks/edge cases:** Large cross-module API surface increases coupling; correctness depends on consistent use of thread-local state and message helper semantics.
- **Study notes:** Use this file as the map of subsystem boundaries and lifecycle entry points (`macdrv_init_thread_data`, event handlers, rendering init).

## `sources/gaming/wine/dlls/winemac.drv/macdrv_cocoa.h`
- **Purpose:** Pure-C bridge API between Wine C code and Objective-C Cocoa implementation.
- **Important symbols/config:**
  - Opaque Cocoa handles (`macdrv_window`, `macdrv_view`, `macdrv_event_queue`, etc.).
  - Global runtime options (alt/cmd remaps, retina flags, clipping behavior, app nap, GL surface mode).
  - Event/query enums and payload unions (`macdrv_event`, `macdrv_query`).
  - Cocoa-facing service APIs (window lifecycle, cursor, display enumeration, keyboard input-source control, clipboard, OpenGL/Metal support, IME hooks).
- **Dependencies:** ApplicationServices/Carbon/CoreFoundation/CGL; pthread; shared resource IDs.
- **Integration role:** ABI boundary that decouples Wine-side logic from ObjC implementation details.
- **Risks/edge cases:**
  - Enum/value contracts must stay perfectly synchronized with Cocoa side.
  - `retina_on` conversions assume 2x scaling model in helpers.
  - Event mask width tied to `macdrv_event_mask` bit width.
- **Study notes:** Start here to understand what the Cocoa layer guarantees and what data Wine-side handlers can rely on.

## `sources/gaming/wine/dlls/winemac.drv/macdrv_main.c`
- **Purpose:** Driver initialization, option loading from Wine registry, per-thread setup/teardown, unixlib entry wiring.
- **Important symbols/config:**
  - Global option defaults (`topmost_float_inactive`, `allow_vsync`, modifier remaps, `retina_enabled`, etc.).
  - Registry helpers: `open_hkcu_key`, `reg_create_key`, `query_reg_value`, `get_config_key`.
  - Init path: `macdrv_init()` -> `init_win_context()` -> `setup_options()` -> `load_strings()` -> `macdrv_start_cocoa_app()` -> `init_user_driver()`.
  - Thread lifecycle: `macdrv_init_thread_data()`, `macdrv_ThreadDetach()`.
  - `macdrv_SystemParametersInfo()` partial handling for screensaver active/inhibit.
- **Dependencies:** Wine server calls, NT token/registry APIs, CoreFoundation, IOKit power management, AuthSession.
- **Integration role:** Bootstraps mac driver runtime and exposes unix call entry table used by Wine.
- **Risks/edge cases:**
  - Failures often hard-terminate process (`NtTerminateProcess`) during critical init paths.
  - Bool option parsing only inspects first char (`y/t/1`), permissive but coarse.
  - Registry/path assumptions can fail silently into defaults.
- **Study notes:** For runtime behavior differences across apps, inspect `setup_options()` and app-specific `HKCU\Software\Wine\AppDefaults\<exe>\Mac Driver`.

## `sources/gaming/wine/dlls/winemac.drv/macdrv_res.h`
- **Purpose:** Resource/string ID constants for Mac driver menu localization.
- **Important symbols/config:** `STRING_MENU_*` IDs for Wine app menu and window menu items.
- **Dependencies:** Included by bridge/header code that loads localized strings.
- **Integration role:** Stable numeric contract between resource blobs and `load_strings()` dictionary construction.
- **Risks/edge cases:** ID drift between resource producer and consumer breaks menu text lookup.
- **Study notes:** Minimal file; only meaningful with corresponding compiled resource data.

## `sources/gaming/wine/dlls/winemac.drv/mouse.c`
- **Purpose:** Maps Cocoa mouse/cursor events and Windows cursor objects to Wine input and macOS cursor primitives.
- **Important symbols/config:**
  - Input path: `macdrv_mouse_button`, `macdrv_mouse_moved`, `macdrv_mouse_scroll`, `macdrv_release_capture`.
  - Injection helper: `send_mouse_input()` -> `NtUserSendHardwareInput`.
  - Cursor pipeline: `macdrv_SetCursor`, `copy_system_cursor_name`, `create_color_cursor`, `create_monochrome_cursor`, cursor cache.
  - Capture/clipping/position APIs: `macdrv_SetCapture`, `macdrv_ClipCursor`, `macdrv_GetCursorPos`, `macdrv_SetCursorPos`.
- **Dependencies:** Wine USER/GDI syscalls, CoreFoundation/CoreGraphics image APIs, Cocoa cursor API bridge, server `update_window_zorder` request.
- **Integration role:** End-to-end pointer input/cursor representation adapter for winemac USER driver.
- **Risks/edge cases:**
  - Monochrome “invert” pixels are approximated as black (known fidelity mismatch vs Windows).
  - Cursor cache keyed by cursor handle identity; stale/reuse behavior depends on handle lifecycle discipline.
  - Snippet shows suspicious logic in `copy_system_cursor_name()` registry branch (`if (!(key = open_hkcu_key(...)))` then uses `key`), worth verifying in canonical source.
- **Study notes:** For cursor rendering bugs, inspect frame generation (`create_cursor_frame`) and animated cursor timing (`NtUserGetCursorFrameInfo`).

## `sources/gaming/wine/dlls/winemac.drv/opengl.c`
- **Purpose:** Implements Wine WGL driver on macOS CGL/OpenGL, including pixel format enumeration/sorting, context lifecycle, drawable/pbuffer handling, extension wiring, renderer queries.
- **Important symbols/config:**
  - Core structs: `macdrv_context`, `gl_drawable`, `pixel_format`, `renderer_properties`, `gl_info`.
  - Init path: `macdrv_OpenGLInit()` + `init_gl_info()` + `macdrv_init_pixel_formats()`.
  - Driver vtable exports: `macdrv_driver_funcs`, `macdrv_surface_funcs`, `macdrv_pbuffer_funcs`.
  - Compatibility hooks: wrapped `glGetString`, `glReadPixels`, `glCopyPixels`, `glCopyColorTable` for separate read/draw handling and legacy extension exposure.
  - Config-sensitive behavior: `allow_vsync`, `allow_software_rendering`, `gl_surface_mode`.
- **Dependencies:** OpenGL/CGL/GLU frameworks, `dlfcn`, Wine OpenGL driver ABI (`wine/opengl_driver.h`), thread-local current context via TEB `glReserved2`.
- **Integration role:** Backend used by `opengl32` in Wine on macOS; translates WGL expectations to CGL capabilities and quirks.
- **Risks/edge cases:**
  - Heavy combinatorial pixel-format probing can be expensive and hardware/driver-sensitive.
  - Relies on deprecated macOS OpenGL stack; profile/version support constrained.
  - Global mutable state (`pixel_formats`, `gl_info`) is process-wide and not obviously synchronized.
  - Renderer/version parsing depends on vendor string formats and fallbacks.
- **Study notes:** To debug app-specific WGL issues, inspect three layers in order: pixel format choice/sort, context creation attribute validation, make-current/read-draw routing hooks.

