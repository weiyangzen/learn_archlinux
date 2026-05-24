# Research: sources/desktop/gtk/gdk/win32/gdkglcontext-win32-wgl-private.c

Source group: `group-010483-c0aba883ccb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gdk/win32/gdkevents-win32.c`
- Purpose: Core Win32 message translation layer for GDK on Windows; converts `MSG` stream into `GdkEvent`s, manages event queue source, grabs, crossing/focus, paint/resize, IME, pointer/touch/tablet, and modal-loop interop.
- Important symbols/configuration: `gdk_event_translate()`, `_gdk_win32_surface_procedure()`, `_gdk_events_init()`, `_gdk_win32_append_event()`, `synthesize_crossing_events()`, `handle_dpi_changed()`, `handle_wm_paint()`, `handle_wm_sysmenu()`, modal flags (`GDK_WIN32_MODAL_OP_*`), Win32 message constants (`WM_*`, `WT_*`, `DM_POINTERHITTEST`), `SYNAPSIS_ICON_WINDOW_CLASS` workaround, `GDK_ANY_BUTTON_MASK`.
- Dependencies: GDK internals (`gdkeventsprivate.h`, device/grab/state APIs), Win32 APIs (window proc, IME, TrackMouseEvent, monitor/DPI, capture, system menu), Cairo regions, tablet backends (`wintab`, `winpointer`, DirectManipulation), DnD internals.
- Integration role: Central integration point between OS event pump and GTK/GDK higher layers; all Win32 input/window-state semantics are normalized here before dispatch via `_gdk_event_emit()`.
- Risks: Extremely stateful and order-dependent logic (grabs, implicit capture release, crossing synthesis). Mixed input stacks (`WM_MOUSE*`, `WM_POINTER*`, Wintab) can regress easily. Temporary style mutation for `WM_SYSMENU` can diverge from app expectations. DPI/resize inhibit flags are subtle and easy to break.
- Study notes: Trace flows by message family (keyboard, pointer, window state) rather than top-to-bottom. Focus on `mouse_surface` bookkeeping and grab handling. Verify assumptions around scale conversion (`surface_scale`) and message coordinate spaces (client vs screen).

### `sources/desktop/gtk/gdk/win32/gdkglcontext-win32-egl.c`
- Purpose: Minimal EGL-backed Win32 GL context subtype registration.
- Important symbols/configuration: `GdkWin32GLContextEGL`, `gdk_win32_gl_context_egl_class_init()`, `context_class->backend_type = GDK_GL_EGL`, no-op `empty_frame`.
- Dependencies: Win32 GL context base class, EGL headers via epoxy.
- Integration role: Enables EGL backend type wiring into GDK’s GL context polymorphism; most behavior inherited from shared Win32 GL context base.
- Risks: Thin implementation means behavior depends heavily on parent class; backend-specific edge cases likely elsewhere.
- Study notes: Treat as type registration glue; real EGL lifecycle likely outside this file.

### `sources/desktop/gtk/gdk/win32/gdkglcontext-win32-wgl-private.c`
- Purpose: Thread-safe-ish wrappers around core `wgl*` functions using system `opengl32.dll` symbols directly (without epoxy’s generated entrypoints in this TU).
- Important symbols/configuration: `DONT_INCLUDE_LIBEPOXY`, `gdk_win32_private_wglDeleteContext()`, `gdk_win32_private_wglGetCurrentContext()`, `gdk_win32_private_wglMakeCurrent()`, `epoxy_handle_external_wglMakeCurrent()`.
- Dependencies: Win32 OpenGL (`GL/gl.h`, `wgl*`), epoxy external-state hook.
- Integration role: Used by higher WGL context code for operations where using epoxy-dispatched calls is undesirable (notably disposal/current-context transitions across threads).
- Risks: Global current-context operations are process/thread sensitive; misuse can desync epoxy’s context tracking if hook calls are omitted.
- Study notes: This split file exists specifically to avoid including system GL headers with epoxy WGL headers together.

### `sources/desktop/gtk/gdk/win32/gdkglcontext-win32-wgl.c`
- Purpose: Full WGL backend implementation for `GdkGLContext` on Win32, including pixel format selection, context creation (core/compat/legacy), swap strategy, frame end behavior.
- Important symbols/configuration: `GdkWin32GLContextWGL` fields (`wgl_context`, `double_buffered`, `swap_method`, `ptr_glAddSwapHintRectWIN`), `choose_pixel_format_arb_attribs()`, `choose_pixel_format_opengl32()`, `create_wgl_context*()`, `gdk_win32_gl_context_wgl_realize()`, `gdk_win32_display_init_wgl()`, NVIDIA quirk `disallow_swap_exchange`.
- Dependencies: Win32 WGL API, epoxy WGL/GL extensions, GDK GL version negotiation, profiler marks, Cairo region damage tracking.
- Integration role: Primary OpenGL path on Win32 when WGL backend is selected; provides context realization/make-current/swap and damage heuristics to reduce redraw cost.
- Risks: Pixel format is one-time-per-HDC and easy to fail if prior format set; legacy/core sharing constraints are strict; vendor-specific quirks (swap exchange) influence correctness/perf. HDC acquisition (`GetDC`) patterns can leak/misbehave if ownership assumptions change.
- Study notes: Understand init sequence: dummy context -> extension detection -> global pixel format choice -> real context. Damage/swap logic (`SWAP_COPY` vs `SWAP_EXCHANGE`) is key for rendering artifacts.

### `sources/desktop/gtk/gdk/win32/gdkglcontext-win32.c`
- Purpose: Abstract Win32 GL context base, handling helper window class and per-surface attach/detach/resize plumbing via hidden child window plus DirectComposition surface content binding.
- Important symbols/configuration: `gdk_win32_gl_context_get_class()` (`CS_OWNDC` class), `gdk_win32_gl_context_surface_attach()`, `surface_detach()`, `surface_resized()`, DComp requirement check.
- Dependencies: Win32 windowing (`CreateWindowExW`, `DwmSetWindowAttribute`), DirectComposition device APIs, GDK Win32 surface glue.
- Integration role: Shared substrate for WGL/EGL subclasses; supplies render target host HWND lifecycle and ties GL output into the surface composition tree.
- Risks: Hard dependency on DirectComposition availability; hidden render window creation failures block GL entirely. `CS_OWNDC` and pixel-format semantics interact with WGL constraints.
- Study notes: This file is not backend-specific context creation; it is backend-agnostic window/composition host management.

### `sources/desktop/gtk/gdk/win32/gdkglcontext-win32.h`
- Purpose: Private Win32 GL context declarations for GDK internals.
- Important symbols/configuration: `GdkWin32GLContext` struct (`HWND handle`), abstract/base type macros, WGL/EGL type macros, init/get-type APIs, private WGL wrapper prototypes, `DONT_INCLUDE_LIBEPOXY` split-mode include path.
- Dependencies: epoxy GL/WGL/EGL (normal mode) or system GL headers (private wrapper mode), GDK private headers.
- Integration role: Contract surface between base class, WGL/EGL implementations, and wrapper TU.
- Risks: Dual include mode is fragile if compile units mix assumptions; header ordering matters (`windows.h` before epoxy in Win32 mode).
- Study notes: Pay attention to `DONT_INCLUDE_LIBEPOXY` branch; it explains why private WGL wrapper file compiles differently.

### `sources/desktop/gtk/gdk/win32/gdkhdataoutputstream-win32.c`
- Purpose: `GOutputStream` implementation backed by Win32 global memory handle (or fixed in-handle buffer path) for clipboard/drag-drop data export.
- Important symbols/configuration: `GdkWin32HDataOutputStreamPrivate` (`HANDLE`, staging buffer, format pair, transmute flag state), `write_stream()`, `close()`, async wrappers via `GTask`, `gdk_win32_hdata_output_stream_get_handle()`.
- Dependencies: Win32 global memory APIs (`GlobalAlloc/ReAlloc/Lock/Unlock/Free`), GIO stream API, Win32 clipdrop format transmutation helpers.
- Integration role: Serialization bridge for GTK content provider output into native clipboard/drop payload handles.
- Risks: Memory ownership is delicate (handle intentionally not freed when closed because ownership transfers). `GlobalReAlloc`/`g_try_realloc` split can fail independently. Fixed-buffer mode rejects growth and can truncate workflows if caller assumptions are wrong.
- Study notes: The `closed` state is the ownership barrier; `get_handle()` returns non-NULL only after close. Transmutation path rewrites payload and handle size late.

### `sources/desktop/gtk/gdk/win32/gdkhdataoutputstream-win32.h`
- Purpose: Public/private header for the Win32 HDATA output stream type and constructors/accessors.
- Important symbols/configuration: type macros, `gdk_win32_hdata_output_stream_new()`, `gdk_win32_hdata_output_stream_get_handle()`, callback typedef.
- Dependencies: GIO, Win32 clipdrop format types.
- Integration role: Exposes stream abstraction to clipboard/drop producer paths.
- Risks: API consumers must respect close-before-handle contract and `is_hdata` distinction.
- Study notes: Minimal API surface; behavior details live in `.c`.

### `sources/desktop/gtk/gdk/win32/gdkinput-dmanipulation.c`
- Purpose: DirectManipulation-based touchpad gesture integration (pan and pinch) mapped into GDK scroll/touchpad events.
- Important symbols/configuration: COM handler `DManipEventHandler` implementing `IDirectManipulationViewportEventHandler`, gesture modes `GESTURE_PAN/ZOOM`, `create_viewport()`, `gdk_dmanipulation_initialize*()`, `gdk_dmanipulation_maybe_add_contact()`, `DM_POINTERHITTEST` path.
- Dependencies: Win32 DirectManipulation COM interfaces, GDK event constructors, Win32 pointer typing (`GetPointerType`), display/surface Win32 internals.
- Integration role: Secondary gesture pipeline complementing WinPointer; receives viewport transforms and emits high-level GTK gesture events.
- Risks: COM lifetime/threading pitfalls (`Release` may run off-thread), transform-state reset correctness, dependency on DM availability and contact registration timing.
- Study notes: Gesture state machine is in `OnContentUpdated` + `OnViewportStatusChanged`; end-of-gesture cleanup and viewport reset are critical to avoid stale transforms.

### `sources/desktop/gtk/gdk/win32/gdkinput-dmanipulation.h`
- Purpose: Internal declarations for DirectManipulation initialization, per-surface lifecycle, and contact hookup.
- Important symbols/configuration: `gdk_dmanipulation_initialize()`, `gdk_win32_display_close_dmanip_manager()`, `gdk_dmanipulation_initialize_surface()`, `gdk_dmanipulation_finalize_surface()`, `gdk_dmanipulation_maybe_add_contact()`.
- Dependencies: `GdkWin32Display`, `GdkSurface`, `MSG`.
- Integration role: Interface used from event translation and display/surface setup/teardown.
- Risks: Call ordering matters (display manager must exist before per-surface setup).
- Study notes: Thin API; all substantial logic in `.c`.

### `sources/desktop/gtk/gdk/win32/gdkinput-winpointer.c`
- Purpose: WinPointer backend for pen/touch device discovery and event translation into GDK events, including device tool metadata and history-based event synthesis.
- Important symbols/configuration: dynamic User32 proc table (`GdkDeviceManagerWin32WinpointerFuncs`), device list management, `gdk_winpointer_input_events()`, `gdk_winpointer_get_message_info()`, ignore-list for canceled/low-confidence touch interactions, per-surface init disabling Windows gesture feedback.
- Dependencies: User32 pointer APIs (`GetPointer*`, `RegisterPointerDeviceNotifications`), HID/raw input APIs for vendor/product strings, GDK device/tool/seat internals.
- Integration role: Modern Windows input path for pen and touch, consumed by `gdkevents-win32.c` `WM_POINTER*` handling.
- Risks: Heavy reliance on dynamically loaded APIs and structure contracts; message filtering/ignore interaction logic can drop legitimate events if conditions are wrong. Device enumeration hotplug path must keep seat/tool structures consistent.
- Study notes: Separate concerns: device discovery, per-message decoding, event creation. History APIs are used to emit multiple samples per message for smoother input.

### `sources/desktop/gtk/gdk/win32/gdkinput-winpointer.h`
- Purpose: Internal API for WinPointer backend lifecycle and event helpers.
- Important symbols/configuration: init/finalize display+surface functions, `crossing_cb_t`, `gdk_winpointer_should_forward_message()`, `gdk_winpointer_input_events()`, `gdk_winpointer_get_message_info()`, `gdk_winpointer_interaction_ended()`.
- Dependencies: WinPointer ABI types (`winpointer.h`), Win32 `MSG`, GDK Win32 types.
- Integration role: Contract used mainly by `gdkevents-win32.c` to delegate pointer event processing.
- Risks: Caller must correctly gate by backend mode and forwarding checks to avoid duplicate core mouse/pointer event streams.
- Study notes: `crossing_cb_t` is key hook for synchronizing pointer-enter/leave synthesis with WinPointer data.

### `sources/desktop/gtk/gdk/win32/gdkkeys-win32-impl-wow64.c`
- Purpose: Builds alternate keyboard-layout parser implementation for 32-bit binaries running on 64-bit Windows kernels (WOW64 host pointer-size mismatch case).
- Important symbols/configuration: `_WIN64` guard, `GDK_WIN32_COMPILE_FOR_WOW64 1`, includes shared `gdkkeys-win32-impl.c`.
- Dependencies: Shared implementation file and build system dual-compilation strategy.
- Integration role: Supplies host-pointer-width-correct keymap reader variant selected at runtime.
- Risks: If runtime path selection is wrong, pointer interpretation of keyboard layout tables breaks badly.
- Study notes: This file is intentionally tiny; complexity is in the included implementation.

### `sources/desktop/gtk/gdk/win32/gdkkeys-win32-impl.c`
- Purpose: Parses Windows keyboard layout DLL tables (`KBDTABLES`) to support accurate keymap translation and reverse lookup in GDK, including modifiers, levels, dead keys, and host/app bitness differences.
- Important symbols/configuration: `DEFINE_KBD_LONG_POINTER` abstraction, `KLP*` pointer unions, `keystate_to_modbits()`, `modbits_to_level()`, `vk_to_char_fuzzy()`, `init_vk_lookup_table()`, `load_layout_dll()`, exported impl table `gdkwin32_keymap_impl` / `_wow64`.
- Dependencies: Windows keyboard driver table ABI assumptions, GDK keymap internal structs (`GdkWin32KeymapLayoutInfo`, lookup arrays/hash tables), dynamic DLL loading (`KbdLayerDescriptor`).
- Integration role: Low-level engine for mapping VK/scancode/modifier state to Unicode/keyvals and reverse character-to-key combinations, feeding higher key event translation.
- Risks: Relies on undocumented/de-facto layout table formats; brittle across unusual layouts. Modifier heuristics intentionally skip some Ctrl mappings, so edge layouts may still diverge. WOW64 pointer-width handling is subtle and critical.
- Study notes: Best read in three passes: pointer model (`KLP*`), forward mapping (`vk_to_char_fuzzy`), reverse/index table construction (`init_vk_lookup_table`).

