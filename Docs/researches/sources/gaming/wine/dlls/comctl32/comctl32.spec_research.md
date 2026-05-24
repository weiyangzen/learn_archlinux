# Research: sources/gaming/wine/dlls/comctl32/comctl32.spec

Source group: `group-018522-e99920c3605c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/comctl32/Makefile.in`
- **Purpose:** Build definition for `comctl32.dll` (Wine common controls, v5.81 compatibility surface).
- **Key config/symbols:** `EXTRADEFS=-D_COMCTL32_ -D__WINE_COMCTL32_VERSION=5`, `MODULE`, `IMPORTLIB`, `IMPORTS`, `DELAYIMPORTS`, version metadata fields, and full `SOURCES` list.
- **Dependencies:** Core Win32 DLL imports (`user32`, `gdi32`, `advapi32`, `imm32`, `kernelbase`, `oleaut32`) plus delayed `oleacc`/`winmm`.
- **Integration role:** Aggregates all control implementations/resources into one legacy-versioned comctl32 build; compile-time version macro drives conditional code paths across sources.
- **Risks:** Version macro mismatch can silently change behavior/API set; delayed import failures can hit runtime paths late; resource/source list drift breaks build or runtime resources.
- **Study notes:** Treat this as the authoritative module composition and version mode selector for this directory.

### `sources/gaming/wine/dlls/comctl32/animate.c`
- **Purpose:** Implements `SysAnimate32` control: open AVI (resource/file), decode frames, render, play/stop, and send `ACN_*` notifications.
- **Important symbols/config:** `ANIMATE_INFO`, `fnIC` codec function table (`msvfw32`), `ANIMATE_Open*`, `ANIMATE_Play/Stop`, `ANIMATE_GetAviInfo`, `ANIMATE_GetAviCodec`, `ANIMATE_WindowProc`, `ANIMATE_Register`.
- **Dependencies:** `mmio`/AVI parsing (`vfw.h`, `mmsystem.h`), GDI blitting, window messaging/timers/threads, `comctl32` alloc/free helpers and reflected-message filter.
- **Integration role:** One registered control class in comctl32 class table; interoperates with parent via `WM_COMMAND` notifications and `WM_CTLCOLORSTATIC`.
- **Risks:** AVI parser is strict/incomplete (explicit TODO for `'rec '` list); many unchecked `mmioRead`/size assumptions; threading/timer stop coordination is race-sensitive; codec/decompression failures degrade playback.
- **Study notes:** Transparency uses first-frame top-left pixel semantics; style flags (`ACS_TIMER`, `ACS_TRANSPARENT`, `ACS_CENTER`, `ACS_AUTOPLAY`) materially change runtime path.

### `sources/gaming/wine/dlls/comctl32/comboex.c`
- **Purpose:** Implements `ComboBoxEx32` as a composite control (inner combo + optional edit) with owner-draw/image/text callback behavior.
- **Important symbols/config:** `COMBOEX_INFO`, `CBE_ITEMDATA`, internal flags (`WCBE_*`), subclass procs (`COMBOEX_EditWndProc`, `COMBOEX_ComboWndProc`), item APIs (`CBEM_*`), draw path (`COMBOEX_DrawItem`), register entrypoint.
- **Dependencies:** `SetWindowSubclass`/`DefSubclassProc`, image lists, Unicode/ANSI conversion helpers, global `comctl32_color`, parent notification contract (`CBEN_*`, `WM_COMMAND`, `WM_NOTIFY`).
- **Integration role:** High-compat wrapper around standard combo behavior plus icon/indent/callback data model and edit lifecycle notifications.
- **Risks:** Complex focus/edit/dropdown state machine can regress easily; linked-list item bookkeeping is fragile if desynchronized with combo itemdata; mixed ANSI/Unicode notify conversion and callback pointers are error-prone.
- **Study notes:** Native-compat message ordering is intentionally replicated; many “internal protocol” assumptions are encoded in flags and magic IDs/subclass IDs.

### `sources/gaming/wine/dlls/comctl32/comctl32.h`
- **Purpose:** Internal shared header for comctl32: resource IDs, shared structs, globals, helper APIs, and control register prototypes.
- **Important symbols/config:** `COMCTL32_hModule`, `comctl32_color`, `COMCTL32_SysColor`, subclass stack types, memory helpers (`Alloc/ReAlloc/Free/GetSize`), helper APIs (`COMCTL32_*`, `Str_*`), control `*_Register()` declarations.
- **Dependencies:** Core Win32 headers; v6-gated theme headers (`uxtheme.h`, `vsstyle.h`, `vssym32.h`).
- **Integration role:** Cross-file ABI contract inside this module (IDs must match `.rc`, exports align with `.spec`, helpers used by controls).
- **Risks:** ID/prototype drift has wide blast radius; version-conditional declarations can cause subtle compile/runtime divergence between v5/v6 modes.
- **Study notes:** This is the quickest map for shared internals and which helpers are intended to be “internal but exported”.

### `sources/gaming/wine/dlls/comctl32/comctl32.rc`
- **Purpose:** Resource script for strings, dialogs, bitmaps, cursors, and icons used by comctl32 controls/dialog flows.
- **Important symbols/config:** String tables (`IDS_*`, `IDM_*`), dialogs (`IDD_PROPSHEET`, `IDD_WIZARD`, `IDD_TBCUSTOMIZE`), asset bindings (`IDB_*`, `IDC_*`, `IDI_*`) tied to `comctl32.h`.
- **Dependencies:** Resource IDs from header; binary asset files referenced via `@makedep`.
- **Integration role:** Supplies UI text/layout and stock visuals for controls/customization dialogs.
- **Risks:** ID mismatch with code/header breaks lookup; English/default language coverage only here; missing asset files break resource build.
- **Study notes:** `LANGUAGE` switches from English string/dialog section to neutral asset section, which matters for localization behavior.

### `sources/gaming/wine/dlls/comctl32/comctl32.spec`
- **Purpose:** Export definition/ABI map for `comctl32.dll`, including fixed ordinals (notably Win95-era compatibility), forwards, and stubs.
- **Important symbols/config:** Ordinal exports (`2`, `3`, `4`, …), noname/private forwards to `kernelbase`/`user32`/`gdi32`, named API exports, explicit stubs.
- **Dependencies:** Must stay aligned with implementation files and forwarded external DLL symbols.
- **Integration role:** Loader-visible contract; determines what apps can import and by what ordinal/name.
- **Risks:** Any ordinal drift is high-severity compatibility break; stubbed entries can surface as runtime functional gaps.
- **Study notes:** Comment explicitly anchors this list to comctl32 v5.81 behavior expectations.

### `sources/gaming/wine/dlls/comctl32/commctrl.c`
- **Purpose:** Core comctl32 runtime: DLL init/teardown, class registration, classic helper APIs, subclassing framework, MRU APIs, text conversion, theme/color utilities.
- **Important symbols/config:** `DllMain`, `classes[]`, `RegisterClassNameW`, subclass stack (`SetWindowSubclass`/`DefSubclassProc`/`RemoveWindowSubclass`), `COMCTL32_forward_notify_to_ansi_window`, memory APIs (`Alloc/ReAlloc/Free`), MRU structs/functions, `COMCTL32_RefreshSysColors`.
- **Dependencies:** Broad Win32 surface (`user32`, `gdi32`, `winreg`, optional theme APIs), plus internal header contracts.
- **Integration role:** Backbone used by many control implementations; centralizes compatibility shims and shared behaviors.
- **Risks:** Large multi-responsibility file with many edge-case paths; several stubs/semi-stubs remain (`MirrorIcon`, `DelMRUString`, partial `DrawShadowText`); subclassing interop bug is documented when external/manual subclassing mixes in.
- **Study notes:** Version macro (`__WINE_COMCTL32_VERSION`) changes class registration/theming behavior; ANSI-notify conversion helper is critical for mixed-encoding parent/child interop.

