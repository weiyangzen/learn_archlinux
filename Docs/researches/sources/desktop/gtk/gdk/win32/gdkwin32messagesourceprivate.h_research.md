# Research: sources/desktop/gtk/gdk/win32/gdkwin32messagesourceprivate.h

Source group: `group-010484-ba7c2a6eef1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gdk/win32/gdkkeys-win32.c`
- **Purpose:** Win32 `GdkKeymap` implementation; maps Windows VK/modifier/keyboard-layout state to GDK keyvals and reverse lookups.
- **Important symbols/config:**
  - `GdkWin32Keymap` object with `layout_handles`, `layout_infos`, `active_layout`, `current_serial`, and runtime-selected `gdkwin32_keymap_impl`.
  - `update_keymap()` refreshes cached layouts from `GetKeyboardLayoutList()` and loads per-layout DLL metadata/tables.
  - Mapping logic: `vk_and_mod_bits_to_gdk_keysym()`, `gdk_keysym_to_key_entry_index()`, `gdk_win32_keymap_translate_keyboard_state()`.
  - Static mapping tables via `DEFINE_SPECIAL` and `DEFINE_DEAD`.
- **Dependencies:** Win32 keyboard APIs (`GetKeyboardLayout*`, `GetKeyboardState`, `MapVirtualKey`, registry APIs), GLib containers, GDK key APIs, backend-private display serial (`gdk_win32_display_get_keymap_serial`).
- **Integration role:** Core backend adapter for key events, accelerator translation, layout names, active layout index, lock states, and bidi layout detection.
- **Risks:**
  - Complex registry/DLL loading paths may fail for uncommon layouts; warning paths exist.
  - Layout change/cache coherency depends on serial updates from display code.
  - Dead-key and modifier consumption behavior is subtle; regressions likely in non-US layouts.
- **Study notes:** Trace interactions with `gdkkeys-win32-impl*.c` (function-pointer backend), and verify how display increments keymap serial on input-locale change.

## FILE: `sources/desktop/gtk/gdk/win32/gdkkeys-win32.h`
- **Purpose:** Internal data structures/constants for Win32 keyboard layout parsing and VK↔character mapping.
- **Important symbols/config:**
  - `GdkWin32KeymapLayoutInfo` (layout handle/name, DLL, parsed tables, lookup tables, level/modbit mappings).
  - Keyboard constants: `KBDSHIFT`, `KBDCTRL`, `KBDALT`, `CAPLOK`, `WCH_NONE`, etc.
  - `GdkWin32KeymapImpl` function table enabling runtime switch between normal and WOW64-specific parsers.
- **Dependencies:** Windows types (`HKL`, `HINSTANCE`, `WCHAR`), GLib (`GArray`, `GHashTable`).
- **Integration role:** Shared contract between high-level keymap code and low-level layout-table parser implementations.
- **Risks:** ABI/packing correctness and bitfield semantics are critical; wrong interpretation breaks all key translation.
- **Study notes:** Review corresponding implementation files to confirm exact parsing differences for WOW64 pointer layouts.

## FILE: `sources/desktop/gtk/gdk/win32/gdkmain-win32.c`
- **Purpose:** Win32 backend utility layer for COM/OLE init, HRESULT handling, Win32 debug stringification, and diagnostics.
- **Important symbols/config:**
  - `gdk_win32_ensure_com()`, `gdk_win32_ensure_ole()` with one-time init guards.
  - `_gdk_win32_api_failed`, `gdk_win32_check_hresult`.
  - Large set of `*_to_string()` helpers for states/styles/messages/clipboard formats.
  - `_gdk_win32_print_dc()` introspects GDI DC state.
- **Dependencies:** COM/OLE APIs, Win32 message/constants, GLib logging/error APIs.
- **Integration role:** Common instrumentation/error-reporting used across backend modules; also thread apartment setup foundation.
- **Risks:** COM apartment mismatch (`RPC_E_CHANGED_MODE`) can disable functionality if host app pre-initializes differently.
- **Study notes:** Track callers of `gdk_win32_ensure_com/ole` to understand required init order relative to DnD/input subsystems.

## FILE: `sources/desktop/gtk/gdk/win32/gdkmonitor-win32.c`
- **Purpose:** Enumerates and populates Win32 monitor objects with geometry/workarea/refresh/model/manufacturer/physical size.
- **Important symbols/config:**
  - `get_monitor_devices()` via SetupAPI/DevProp to build physical monitor candidates.
  - `populate_monitor_devices_from_display_config()` uses dynamically loaded DisplayConfig APIs for path matching and refresh.
  - `enum_monitor()` merges logical monitor enumeration (`EnumDisplayMonitors`) with device data and applies scaling.
  - MinGW ABI workaround for `DISPLAYCONFIG_*` enum size mismatch.
- **Dependencies:** SetupAPI, cfgmgr32, DisplayConfig APIs (loaded from `user32.dll`), EDID registry reads, GDK monitor APIs.
- **Integration role:** Primary monitor list builder used by Win32 display backend.
- **Risks:**
  - Matching logic relies on normalized device path strings; mismatches can drop monitors.
  - Dynamic API availability varies (Vista fallback path).
  - EDID parsing is minimal and assumes expected byte layout.
- **Study notes:** Validate behavior on multi-GPU, headless VM, and mixed-DPI setups; inspect add/remove diffing in display-level monitor reconciliation.

## FILE: `sources/desktop/gtk/gdk/win32/gdkmonitor-win32.h`
- **Purpose:** Private Win32 monitor type definition extending `GdkMonitor`.
- **Important symbols/config:** `GdkWin32Monitor` fields (`work_rect`, `instance_path`, `hmonitor`, flags `madeup/add/remove`), `_gdk_win32_monitor_compare()`.
- **Dependencies:** Win32 `HMONITOR`, GDK monitor private headers.
- **Integration role:** Shared state container between monitor enumeration and surface placement/fullscreen logic.
- **Risks:** Flag lifecycle (`remove/add/madeup`) must stay consistent with monitor list diff logic.
- **Study notes:** Check all writers/readers of `work_rect` and `instance_path` for scale/unit consistency.

## FILE: `sources/desktop/gtk/gdk/win32/gdkprivate-win32.h`
- **Purpose:** Central private header for Win32 backend internals, utilities, macros, and cross-module prototypes.
- **Important symbols/config:**
  - Error/logging macros (`WIN32_API_FAILED`, `API_CALL`, `GDI_CALL`, `hr_warn`).
  - COM helper `gdk_win32_com_clear`.
  - Internal APIs for cursors, keymap, surface operations, modal stack, display init/serial/lang notifications.
- **Dependencies:** Many backend-private headers and Win32 types.
- **Integration role:** Glue contract enabling internal module coupling across display/surface/input/dnd/keymap/rendering.
- **Risks:** Macro-heavy error handling can hide control-flow assumptions; incorrect use affects diagnostic quality and failure semantics.
- **Study notes:** Map high-frequency macros (`API_CALL`, `hr_warn`) to ensure callers handle recoverable vs fatal failure consistently.

## FILE: `sources/desktop/gtk/gdk/win32/gdksurface-win32.c`
- **Purpose:** Main Win32 `GdkSurface` implementation (toplevel/popup/drag-surface lifecycle, style/state sync, geometry/move/resize/fullscreen, input grabs, DComp hookup).
- **Important symbols/config:**
  - `GdkWin32Surface` class lifecycle: constructed/dispose/finalize/destroy/destroy_notify.
  - HWND class registration and creation (`RegisterGdkClass`, `CreateWindowExW`), handle table registration.
  - State operations: show/hide/focus/minimize/maximize/fullscreen/unfullscreen, `_gdk_win32_surface_update_style_bits`.
  - Interactive move/resize context (`GdkW32DragMoveResizeContext`) and drag logic.
  - Popup/toplevel/drag-surface subclass interface implementations.
  - DComp integration: `gdk_win32_surface_set_dcomp_content`.
- **Dependencies:** Core Win32 window APIs, DWM, DirectComposition, GDK toplevel/popup internals, monitor workarea APIs, seat/grab/input modules.
- **Integration role:** Backend centerpiece translating GDK surface abstractions into HWND behavior and platform event/state semantics.
- **Risks:**
  - High complexity around scaling and rect conversions (client vs window, app vs device pixels).
  - State races around destroy/show/configure paths and modal/transient ownership.
  - Platform quirks (focus stealing prevention, style update side effects, layered/topmost toggling).
- **Study notes:** Follow WM message handler (`_gdk_win32_surface_procedure`, elsewhere) together with this file to fully understand state transitions.

## FILE: `sources/desktop/gtk/gdk/win32/gdksurface-win32.h`
- **Purpose:** Private declarations/types for Win32 surface backend and subclasses.
- **Important symbols/config:**
  - `GdkWMDecoration`, `GdkW32WindowDragOp`, `GdkW32DragMoveResizeContext`.
  - `GdkWin32Surface` struct fields for HWND handle, icons, cursor, hints, transient graph, shadow, scaling, layout tracking, DComp, DirectManipulation, logout inhibition.
  - APIs: `_gdk_win32_surface_update_style_bits`, move/resize wrappers, drag-surface creation, DComp content setter.
- **Dependencies:** GDK private surface/cursor headers, Win32, DComp, DirectManipulation, optional EGL.
- **Integration role:** Shared internal schema used by surface implementation and other backend modules.
- **Risks:** Field semantics are interdependent; accidental misuse of bitfields/state flags can break window behavior.
- **Study notes:** Correlate each field with owner functions in `gdksurface-win32.c` and Win32 message procedure handlers.

## FILE: `sources/desktop/gtk/gdk/win32/gdkvulkancontext-win32.c`
- **Purpose:** Win32 Vulkan draw-context backend using a child HWND + DirectComposition content path.
- **Important symbols/config:**
  - `GdkWin32VulkanContext` stores rendering HWND.
  - Registers dedicated class (`GdkWin32Vulkan`), creates `VkWin32SurfaceKHR`.
  - `surface_attach`: requires DComp device, creates cloaked popup child window, attaches parent draw context, sets DComp content from HWND.
  - `surface_detach`/`surface_resized` manage HWND lifecycle and buffer-size sync.
- **Dependencies:** Vulkan Win32 surface extension, Win32 windowing, DWM cloaking, DirectComposition, parent draw-context class behavior.
- **Integration role:** Platform-specific Vulkan presentation bridge for GDK Win32 rendering pipeline.
- **Risks:** Hard dependency on DirectComposition (`not available` error); HWND lifecycle leaks possible if attach/detach error paths regress.
- **Study notes:** Compare with Win32 GL/D3D paths to understand renderer selection and fallback behavior.

## FILE: `sources/desktop/gtk/gdk/win32/gdkvulkancontext-win32.h`
- **Purpose:** Type declaration/macros for Win32 Vulkan context, gated by `GDK_RENDERING_VULKAN`.
- **Important symbols/config:** `VK_USE_PLATFORM_WIN32_KHR`, `GDK_TYPE_WIN32_VULKAN_CONTEXT`, `gdk_win32_vulkan_context_get_type()`.
- **Dependencies:** `gdkvulkancontextprivate.h`, Vulkan platform macro.
- **Integration role:** Build-time/public-internal interface surface for creating/typing Win32 Vulkan contexts.
- **Risks:** Conditional compilation can create feature skew across builds.
- **Study notes:** Verify Meson/config header toggles and extension availability checks at runtime.

## FILE: `sources/desktop/gtk/gdk/win32/gdkwin32.h`
- **Purpose:** Umbrella Win32 backend public include.
- **Important symbols/config:** Includes display, DnD, surface, monitor, misc, GL, D3D12 texture APIs under `__GDKWIN32_H_INSIDE__`.
- **Dependencies:** Win32-specific public headers.
- **Integration role:** Entry point for consumers needing Win32 GDK API surface.
- **Risks:** Header-order and include-guard discipline matter for API visibility constraints.
- **Study notes:** Good map of publicly exposed Win32 backend modules.

## FILE: `sources/desktop/gtk/gdk/win32/gdkwin32cursorprivate.h`
- **Purpose:** Private cursor wrapper around native `HCURSOR` with ref/destroy management via `GdkWin32Display`.
- **Important symbols/config:** `GdkWin32HCursor` type, constructor/getter, display cache ref/unref APIs.
- **Dependencies:** GObject, Win32 cursor handles, Win32 display internals.
- **Integration role:** Ensures cursor resources are shared and lifetime-managed across surfaces/devices.
- **Risks:** Handle ownership (`destroyable`) bugs can cause leaks or double-destroy.
- **Study notes:** Inspect implementation for caching key, thread assumptions, and scale-aware cursor variants.

## FILE: `sources/desktop/gtk/gdk/win32/gdkwin32display.h`
- **Purpose:** Win32 display public API declarations.
- **Important symbols/config:**
  - Type macros for `GdkWin32Display`.
  - Cursor theme setter, Win32 message filter install/remove APIs.
  - Primary monitor getter, EGL display getter.
- **Dependencies:** GDK core, Win32 types (`MSG`).
- **Integration role:** Public extension points for Win32-specific display behavior and message interception.
- **Risks:** Message filter callbacks can interfere with event processing if misused.
- **Study notes:** Identify how filters are sequenced and whether they run before/after GDK translation in implementation.

## FILE: `sources/desktop/gtk/gdk/win32/gdkwin32dnd-private.h`
- **Purpose:** Private structures/state for Win32 drag-and-drop implementation.
- **Important symbols/config:**
  - `GdkWin32DragUtilityData` (copyable state blob).
  - `GdkWin32Drag` extends `GdkDrag` with protocol, grab surface/seat, destination HWND, drag surface/cursor, action/status flags, HiDPI drag offsets, thread items.
  - Internal helpers: `_gdk_win32_dnd_thread_main`, `gdk_win32_find_drag_for_dest_surface`.
- **Dependencies:** GDK drag private APIs, Win32 DnD state enums/types.
- **Integration role:** Backend state machine backing OLE2/DropFiles drag operations.
- **Risks:** Cross-thread DnD state and HWND tracking are fragile; stale `dest_hwnd` or scale cache can misroute drops.
- **Study notes:** Read corresponding `.c` for state transitions and thread synchronization model.

## FILE: `sources/desktop/gtk/gdk/win32/gdkwin32dnd.h`
- **Purpose:** Public type declarations/macros for Win32 drag object.
- **Important symbols/config:** `GdkWin32Drag` GType and autoptr cleanup.
- **Dependencies:** GDK core.
- **Integration role:** Enables type checks/casts for Win32 drag instances from API consumers.
- **Risks:** Minimal by itself; mainly ABI contract surface.
- **Study notes:** Pair with private header/implementation for behavioral understanding.

## FILE: `sources/desktop/gtk/gdk/win32/gdkwin32glcontext.h`
- **Purpose:** Public Win32 GL context type declarations and WGL version query API.
- **Important symbols/config:** `GDK_TYPE_WIN32_GL_CONTEXT`, `gdk_win32_display_get_wgl_version()`.
- **Dependencies:** GDK core.
- **Integration role:** Public Win32 OpenGL backend interface.
- **Risks:** Runtime driver capability variability; API only declares, implementation determines fallback behavior.
- **Study notes:** Check GL context implementation for pixel format/context creation constraints.

## FILE: `sources/desktop/gtk/gdk/win32/gdkwin32keys.h`
- **Purpose:** Public type declarations for Win32 keymap and dead-key match enum.
- **Important symbols/config:** `GdkWin32KeymapMatch` enum, `GdkWin32Keymap` type macros, `gdk_win32_keymap_get_type`.
- **Dependencies:** GDK keymap private/public headers.
- **Integration role:** Exposes Win32 keymap type identity to backend-aware code.
- **Risks:** Enum semantics must align with composition/dead-key logic in implementation.
- **Study notes:** Confirm where `GdkWin32KeymapMatch` is consumed in higher-level input modules.

## FILE: `sources/desktop/gtk/gdk/win32/gdkwin32messagesource.c`
- **Purpose:** GLib `GSource` integrating Win32 message queue pumping into GDK main loop.
- **Important symbols/config:**
  - Custom source funcs: `prepare/check/dispatch/finalize`.
  - Dispatch loop uses `PeekMessage` + `TranslateMessage` + `DispatchMessage`.
  - Uses `G_WIN32_MSG_HANDLE` poll FD (or `/dev/windows` under Cygwin).
- **Dependencies:** GLib main loop, Win32 message APIs.
- **Integration role:** Core event pump for Win32 backend.
- **Risks:**
  - `finalize` references `self` without declaration in shown code, suggesting a probable compile issue or snippet inconsistency.
  - Event starvation/fairness depends on queue-drain strategy and source priority.
- **Study notes:** Verify compile unit around `finalize`; test recursion and nested loops due `g_source_set_can_recurse(TRUE)`.

## FILE: `sources/desktop/gtk/gdk/win32/gdkwin32messagesourceprivate.h`
- **Purpose:** Private declarations for Win32 message source creation/attachment.
- **Important symbols/config:** `gdk_win32_message_source_new()`, `gdk_win32_message_source_add()`.
- **Dependencies:** GLib `GSource`/`GMainContext`.
- **Integration role:** Small internal API used during backend initialization.
- **Risks:** Low; mostly declaration surface.
- **Study notes:** Track call sites to confirm only one source is attached per display/main context.

