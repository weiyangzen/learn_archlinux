# Research: sources/desktop/gtk/gdk/win32/gdkwin32surface.h

Source group: `group-010485-83036a20bd6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/win32/gdkwin32misc.c`
- **Purpose:** Win32 backend “misc” glue for GDK display state: HWND/HANDLE lookup table, input-locale/IME notification plumbing, keymap serial/cache helpers, and platform-derived GTK settings.
- **Important symbols/configuration:** `GdkWin32InputLocaleItems`, COM sink `GdkWin32ALPNSink`, `gdk_win32_display_lang_notification_init/exit()`, handle-table helpers, `_get_system_font_name()`, `gdk_win32_display_get_setting()`.
- **Dependencies:** GLib/GObject (`GHashTable`, `GValue`, object lifecycle), Win32 APIs (`SystemParametersInfo*`, `GetDeviceCaps`, registry, caret/double-click metrics), TSF COM (`ITfThreadMgr`, `ITfSource`, `ITfActiveLanguageProfileNotifySink`), Pango Win32 font conversion.
- **Integration role:** Central source of Windows-native defaults exposed as GTK settings (`gtk-font-name`, `gtk-xft-*`, motion/accessibility flags, IM module selection), and display-global mappings from native handles to GDK objects.
- **Risks:** COM lifetime/threading complexity (`CoInitializeEx`/`CoUninitialize` pairing), possible null-deref assumptions (e.g., `notification_sink` usage paths), and fragile ownership around sink release/free paths.
- **Study notes:** Trace callers of `gdk_win32_display_get_setting()` and initialization order of `input_locale_items`; verify how/when `gdk_win32_display_lang_notification_init()` is guaranteed before `gtk-im-module` queries.

## `sources/desktop/gtk/gdk/win32/gdkwin32misc.h`
- **Purpose:** Public/internal Win32 misc declarations for surface-handle interop and legacy APIs.
- **Important symbols/configuration:** `GDK_SURFACE_HWND` macro (internal direct cast vs external getter), deprecated `gdk_win32_surface_is_win32`, `gdk_win32_surface_get_impl_hwnd`, `gdk_win32_handle_table_lookup`, current APIs `gdk_win32_surface_get_handle`, `gdk_win32_surface_lookup_for_display`.
- **Dependencies:** `gdk/gdk.h`, `windows.h`, `commctrl.h`; include restricted to `gdkwin32.h`/GTK build.
- **Integration role:** Header boundary between backend internals and consumers needing HWND interop.
- **Risks:** Deprecated entry points still present can keep legacy coupling alive.
- **Study notes:** Prefer newer handle APIs; check remaining in-tree usage of deprecated declarations.

## `sources/desktop/gtk/gdk/win32/gdkwin32monitor.h`
- **Purpose:** Type/API declaration for Win32 monitor specialization.
- **Important symbols/configuration:** `GDK_TYPE_WIN32_MONITOR`, cast/check macros, `gdk_win32_monitor_get_type()`, `gdk_win32_monitor_get_workarea()`, `G_DEFINE_AUTOPTR_CLEANUP_FUNC`.
- **Dependencies:** `gdk/gdkmonitor.h`, GObject type system.
- **Integration role:** Exposes monitor-specific functionality (notably workarea retrieval) while keeping non-GTK consumers type-compatible via typedef aliasing.
- **Risks:** Dual typedef behavior (`GTK_COMPILATION` vs external) can obscure concrete type expectations.
- **Study notes:** Pair with implementation (`gdkmonitor-win32.c`) to see how workarea is derived from Win32 monitor APIs.

## `sources/desktop/gtk/gdk/win32/gdkwin32surface.h`
- **Purpose:** Type/API declaration for Win32 surface specialization.
- **Important symbols/configuration:** `GDK_TYPE_WIN32_SURFACE` and related cast/check macros, `gdk_win32_surface_get_type()`, `gdk_win32_surface_set_urgency_hint()`, autoptr cleanup.
- **Dependencies:** `gdk/gdk.h`, GObject.
- **Integration role:** Public ABI surface for Win32-specific surface operations while preserving abstraction through `GdkSurface`.
- **Risks:** ABI-visible macros/types can lock implementation details over time.
- **Study notes:** Follow `set_urgency_hint` implementation in `gdksurface-win32.c` for exact Win32 behavior mapping.

## `sources/desktop/gtk/gdk/win32/meson.build`
- **Purpose:** Build manifest for the Win32 GDK backend.
- **Important symbols/configuration:** `gdk_win32_public_sources`, `gdk_win32_sources`, public headers install list, conditional `have_egl` source inclusion, `d3d12_dep`, `gdk_win32_deps`, static target `libgdk_win32` with `GTK_COMPILATION`, `INSIDE_GDK_WIN32`.
- **Dependencies:** Win32 system libs (`hid`, `opengl32`, `shcore`, `d3d11`, `d3d12`, `dcomp`, `dxgi`, `dxguid`), `DirectX-Headers >= 1.611`, `pangowin32_dep`.
- **Integration role:** Defines which backend units are public vs private and wires graphics/input stack variants (WGL/EGL/D3D12).
- **Risks:** Platform/SDK version sensitivity; optional EGL path and DirectX header version can affect portability/build reproducibility.
- **Study notes:** Cross-check compile-time feature flags with runtime fallback paths in corresponding `.c` files.

## `sources/desktop/gtk/gdk/win32/pktdef.h`
- **Purpose:** Macro-driven generator for Wintab packet struct layouts based on compile-time packet masks.
- **Important symbols/configuration:** `PACKETNAME`, `PACKETDATA`, `PACKETMODE`, prefix/infix macros (`__PFX`, `__IFX`), generated typedef `PACKET`/`<NAME>PACKET`, extension hooks (`PKEXT_*`, `FKEYS`, `TILT`).
- **Dependencies:** Requires prior inclusion of `wintab.h` for `WTPKT`, `ORIENTATION`, `ROTATION`, `TILT`, etc.
- **Integration role:** Lets backend code tailor packet structs to requested tablet data fields without manual struct duplication.
- **Risks:** Heavy preprocessor metaprogramming is include-order sensitive and hard to debug; macro namespace pollution if cleanup assumptions break.
- **Study notes:** Validate each include site’s `PACKET*` macro definitions before inclusion to avoid silent binary-layout mismatches.

## `sources/desktop/gtk/gdk/win32/winpointer.h`
- **Purpose:** Compatibility declarations for Windows Pointer Input APIs when SDK headers lack them.
- **Important symbols/configuration:** WM pointer message constants, `POINTER_FLAG_*`, helper macros (`GET_POINTERID_WPARAM`, `IS_POINTER_*`), pointer/touch/pen/device structs and enums, guard `#ifndef POINTER_FLAG_NONE`.
- **Dependencies:** `windows.h`, `tchar.h`; assumes common Windows integral types.
- **Integration role:** Enables compiling pointer/touch/pen support across older toolchains/SDKs without requiring newest platform headers.
- **Risks:** Divergence from official SDK definitions, potential macro/type collisions when partial platform support exists.
- **Study notes:** Compare usage with `gdkdevice-winpointer.c`/`gdkinput-winpointer.c` to confirm required subset and ABI assumptions.

## `sources/desktop/gtk/gdk/win32/wintab.h`
- **Purpose:** Bundled Wintab API header (messages, data structures, constants, and function prototypes) for tablet/stylus integration.
- **Important symbols/configuration:** `WT_*` message IDs, `PK_*` packet bits, `LOGCONTEXTA/W`, info categories (`WTI_*`), extension tags (`WTX_*`), large function surface (`WTInfo`, `WTOpen`, `WTPacket`, manager/hook APIs).
- **Dependencies:** Win32 types/macros; paired with `pktdef.h` for packet struct generation.
- **Integration role:** Provides compile-time API contract for the backend’s Wintab path (likely `gdkdevice-wintab.c` and related units).
- **Risks:** Legacy API complexity, extensive macro namespace, and ANSI/Unicode dual-entry definitions can introduce subtle build/runtime mismatches.
- **Study notes:** Identify whether functions are linked directly or loaded dynamically in backend code; ordinals suggest dynamic-resolution scenarios.

## `sources/desktop/gtk/gdk/win32/xcursors.h`
- **Purpose:** Static cursor catalog mapping X cursor names to either Win32 builtin cursor IDs (`IDC_*`) or embedded bitmap payloads.
- **Important symbols/configuration:** `cursors[]` entries include `name`, `builtin`, `type`, `width/height`, hotspot (`hotx/hoty`), and raw `data`; NULL-terminated sentinel row.
- **Dependencies:** Requires C types like `wchar_t`, `guchar`, and consumer code that interprets the encoded `data` format.
- **Integration role:** Backend resource table for cursor creation/fallback when translating GTK/X cursor names on Windows.
- **Risks:** Large static blob is hard to audit; data-format or hotspot mistakes manifest as incorrect cursor rendering/hit points.
- **Study notes:** Locate loader/parser in Win32 cursor implementation to understand `type` semantics and pixel encoding format.

