# Research: sources/gaming/wine/dlls/user.exe16/user.exe16.spec

Source group: `group-019540-07b329c75037`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/user.exe16/user.c`

- **Purpose:** Main Win16 `USER` thunk/compat implementation in Wine. It bridges 16-bit APIs and data layouts to 32-bit USER/GDI behavior, plus legacy compatibility logic (menus, clipboard, icons/cursors, formatting, drag/drop, SPI, etc.).
- **Important symbols/config:** `USER_HeapSel`, `gdi_inst`, handle conversion macros (`HANDLE_16/32`, `HGDIOBJ_16/32`), icon cache (`icon_cache`, `cache_entry`), clipboard shadow list (`clipboard_formats`), `ICON_HOTSPOT`, `DllEntryPoint`, `LoadImage16`, `DestroyIcon32`, `SystemParametersInfo16`, `wvsprintf16`, `FormatMessage16`.
- **Dependencies:** Heavy use of Win32 USER/GDI APIs, WOW thunk callbacks (`WOWCallback16Ex`, `MapSL`), NTUSER hooks (`NtUserSetIconParam`, `NtUserGetIconParam`), 16-bit memory APIs (`GlobalAlloc16`, `LocalAlloc16`), and shared internals from `user_private.h`.
- **Integration role:** Provides many ordinals declared in `user.exe16.spec`; supplies shared icon conversion helpers (`get_icon_16/get_icon_32`) consumed by other modules; participates in module unload cleanup (`SignalProc16` calling `free_module_classes` / icon cleanup).
- **Risks:** Many intentional stubs/FIXMEs (driver APIs, old resource handlers, hooks); no obvious locking around global icon/clipboard lists; Win16/Win32 ownership edge cases for shared vs non-shared icons; `FormatMessage16` assumes x86 `va_list` layout; potential null-deref sites (e.g., `CopyIcon16/CopyCursor16` if icon lock fails).
- **Study notes:** Treat this as subsystem clusters: geometry/DC wrappers, menu/resource parsing, icon lifecycle, clipboard conversion, text/format shims. The correctness-critical parts are pointer/handle thunking and ownership/refcount semantics.

## `sources/gaming/wine/dlls/user.exe16/user.exe16.spec`

- **Purpose:** Export/ordinal contract for `user.exe16`; defines Win16 ABI surface, calling conventions, and mapping to C entrypoints.
- **Important symbols/config:** Ordinal-to-function mapping (`pascal`, `varargs`, `-register`, `-ret16`), many version notes/comments (`W1.1`, `W2.0`, `BEAR*`), explicit stubs, and Wine-internal/Win32 arch export (`@ stdcall -arch=win32 CreateIcon16(...)`).
- **Dependencies:** Must stay aligned with implementations spread across `user.c`, `window.c`, and related files; depends on correct argument types/calling convention for thunk safety.
- **Integration role:** Single source of truth for loader-visible exports and legacy ordinal behavior; gates what old binaries can call and how stack/register marshalling occurs.
- **Risks:** High ABI fragility if prototypes drift; large stub surface can break app compatibility; noted ordinal conflicts/comments (e.g., 533/534/821) are historical sharp edges.
- **Study notes:** Use this file as navigation index first when tracing a Win16 API path; verify spec signature before debugging implementation behavior.

## `sources/gaming/wine/dlls/user.exe16/user_private.h`

- **Purpose:** Private shared header for `user.exe16` internals and WOW bridge contracts.
- **Important symbols/config:** `wow_handlers16` / `wow_handlers32` (must match `user32` layouts), `WIN_Handle32()` conversion helper, winproc thunk prototypes (`WINPROC_*`), `DIALOGINFO` layout contract, raw resource read macros (`GET_BYTE/WORD/DWORD`), `SYSTEM_TIMER_FLAG`.
- **Dependencies:** Includes both Win32 and Win16 type headers (`windef`, `ntuser`, `wine/windef16.h`) and exports cross-file globals (`USER_HeapSel`, `USER16_AlertableWait`, icon conversion helpers).
- **Integration role:** Defines ABI between this DLL’s modules and user32-side WOW handlers; centralizes thunk helper declarations used across `user.c` and `window.c`.
- **Risks:** Structure/layout drift versus `user32` would cause subtle corruption or callback crashes; inline handle conversion assumes handler table initialized.
- **Study notes:** This file is the compatibility contract layer; when behavior is odd, validate struct compatibility assumptions here first.

## `sources/gaming/wine/dlls/user.exe16/window.c`

- **Purpose:** Win16 window-management thunk layer: maps window/class/menu/caret/scroll/message-box style APIs to Win32 with conversion and compatibility quirks.
- **Important symbols/config:** `hwndSysModal`, `class_list` (`class_entry`), `free_module_classes`, `wnd_enum_callback`, `full_insert_after_hwnd`, `CreateWindowEx16`, `RegisterClassEx16`, `Get/SetWindowLong16`, `Get/SetClassLong16`.
- **Dependencies:** Uses WOW/user-private hooks (`WIN_Handle32`, `WINPROC_AllocProc16`, `wow_handlers32.get_dialog_info`), NTUSER property enumeration (`NtUserBuildPropList`), and USER/GDI Win32 API surface.
- **Integration role:** Implements many ordinals listed in the spec (core window lifecycle and class/proc thunking). Cooperates with `user.c` for module cleanup (`SignalProc16` -> `free_module_classes`) and icon conversions (`get_icon_16/get_icon_32`).
- **Risks:** `MapLS`-based pointer leaks are explicitly present (`GetClassLong16`/`GetClassInfoEx16` menu-name paths); `MapWindowPoints16` lacks heap-allocation null-check for `count > 8`; class list/global state has no explicit synchronization.
- **Study notes:** Most logic is straightforward wrappers, but the fragile parts are wndproc thunk conversion and class/window extra-bytes compatibility hacks (`GetWindowLong16` offset handling).

