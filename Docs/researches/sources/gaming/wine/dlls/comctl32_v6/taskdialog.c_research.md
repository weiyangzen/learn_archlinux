# Research: sources/gaming/wine/dlls/comctl32_v6/taskdialog.c

Source group: `group-018541-1841ff90aad6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/comctl32_v6/static.c`

- **Purpose**
  - Implements Wine’s `WC_STATICW` control behavior (text, icon, bitmap, metafile, owner-draw, etched/rect variants) in `comctl32_v6`.
  - Handles paint dispatch by `SS_TYPEMASK`, style-sensitive sizing, and `STM_*` image APIs.

- **Important symbols / configuration**
  - `struct static_extra_info`: per-window extra state (`hfont`, image union, `image_has_alpha`).
  - `staticPaintFunc[]`: function table mapping `SS_*` types to paint handlers.
  - `STATIC_WindowProc()`: core message handler for create/paint/font/input/image messages.
  - Image setters/getters: `STATIC_SetIcon`, `STATIC_SetBitmap`, `STATIC_SetEnhMetaFile`, `STATIC_GetImage`.
  - Alpha path: `create_alpha_bitmap()` creates premultiplied 32-bit DIB for `GdiAlphaBlend`.
  - Registration: `STATIC_Register()` sets `cbWndExtra = sizeof(struct static_extra_info *)`.

- **Dependencies**
  - Win32/GDI/User APIs (`DrawTextW`, `DrawIconEx`, `StretchBlt`, `GdiAlphaBlend`, `WM_CTLCOLORSTATIC`, etc.).
  - Internal comctl32 helpers: `Alloc/ReAlloc/Free`, `set_control_clipping`, `COMCTL32_RefreshSysColors`, `COMCTL32_ThemeChanged`, `comctl32_color`.

- **Integration role**
  - Serves as foundational static control implementation used by higher-level controls/dialog content.
  - Provides compatibility behavior notes with Windows quirks (`SS_SIMPLE`, `SS_RIGHTJUST` not effectively implemented).

- **Risks / caveats**
  - `WM_NCDESTROY` cleanup appears style-gated (`SS_ICON` path frees `extra`), so non-icon usage of `static_extra_info` may be leak-prone.
  - Some documented behaviors intentionally partial (`SS_RIGHTJUST`, animated cursors TODO).
  - Ownership of returned image handles follows Windows conventions; caller expectations can be subtle.

- **Study notes**
  - Start at `STATIC_WindowProc()` and trace `WM_PAINT`, `STM_SETIMAGE`, `WM_SETFONT`.
  - Compare text rendering differences for `SS_SIMPLE + SS_NOPREFIX` (`ExtTextOutW`) vs general `DrawTextW`.


### `sources/gaming/wine/dlls/comctl32_v6/syslink.c`

- **Purpose**
  - Implements `WC_LINK` (SysLink) control: parses `<a ...>...</a>`, lays out text/link runs, handles keyboard/mouse activation, sends `NM_CLICK/NM_RETURN`, and exposes partial accessibility (`IAccessible`/`IOleWindow`).

- **Important symbols / configuration**
  - `SYSLINK_INFO`: full control state (items list, fonts/colors, focus/mouse state, accessibility pointer).
  - Document model:
    - `DOC_ITEM` (`slText` / `slLink`) with text and per-line `DOC_TEXTBLOCK` geometry.
    - `SYSLINK_ParseText()` builds items from limited anchor syntax (`id=`, `href=`).
  - Layout/render:
    - `SYSLINK_Render()` computes wrapped blocks via `GetTextExtentExPointW`.
    - `SYSLINK_Draw()` paints text/links, focus rectangles, visited color.
  - Interaction:
    - `SYSLINK_HitTest`, `SYSLINK_LinkAtPt`, `SYSLINK_LButtonDown/Up`, `SYSKEY_SelectNextPrevLink`, `SYSLINK_OnEnter`.
  - Accessibility:
    - `Accessible_*` methods with many `E_NOTIMPL`; implemented basics include name/role/state/location/default action.

- **Dependencies**
  - Win32 messaging/GDI/font metrics; comctl32 colors and reflection helpers.
  - Wine list macros (`LIST_FOR_EACH_ENTRY*`) for document tree.
  - OLE accessibility interfaces (`oleacc.h`, `IAccessible`, `LresultFromObject`).

- **Integration role**
  - Enables hyperlink-capable text surfaces used by dialogs and controls (notably TaskDialog when hyperlinks are enabled).
  - Parent integration is notification-driven (`WM_NOTIFY` + `NMLINK` payload).

- **Risks / caveats**
  - Accessibility coverage is incomplete (many methods `E_NOTIMPL`), limiting assistive-tech parity.
  - Parser is intentionally narrow; malformed/nested/HTML-like edge cases may degrade to plain text behavior.
  - `SYSLINK_Draw()` deletes brush from `WM_CTLCOLORSTATIC`; parent-owned brush lifetimes can be sensitive.

- **Study notes**
  - Read flow: `WM_SETTEXT -> SYSLINK_SetText -> ParseText -> Render -> Paint`.
  - For behavior debugging, inspect link state bits (`LIS_ENABLED/FOCUSED/VISITED`) and block rectangles.


### `sources/gaming/wine/dlls/comctl32_v6/taskdialog.c`

- **Purpose**
  - Implements Task Dialog APIs: `TaskDialogIndirect()` and `TaskDialog()`, including dynamic control creation, layout, message-driven updates (`TDM_*`), callbacks (`TDN_*`), icons, command links, radio buttons, verification, expando, and timer notifications.

- **Important symbols / configuration**
  - `struct taskdialog_info`: runtime model of all controls, fonts, metrics, selected states, expansion, cancel policy.
  - Dialog template creation: `create_taskdialog_template()` builds minimal runtime `DLGTEMPLATE`.
  - Construction pipeline: `taskdialog_init()` calls `taskdialog_add_*()` helpers then `taskdialog_layout()`.
  - Layout engine: `taskdialog_layout()` computes width/height, positions sections, wraps/aligns buttons across lines.
  - Runtime updates in `taskdialog_proc()`:
    - `TDM_CLICK_BUTTON`, `TDM_ENABLE_BUTTON`, progress-bar commands, `TDM_SET_ELEMENT_TEXT`, radio/verification updates, icon updates, page navigation.
  - Exported entry points:
    - `TaskDialogIndirect()`
    - `TaskDialog()` wrapper populating `TASKDIALOGCONFIG`.

- **Dependencies**
  - Core Win32 dialog/window APIs (`DialogBoxIndirectParamW`, `CreateWindowW`, `SendMessageW`, `SetWindowPos`).
  - `commctrl` classes/messages (`WC_LINK`, `PROGRESS_CLASSW`, button styles, `PBM_*`, `BCM_*`).
  - Internal helpers/resources: `Alloc/Free`, `COMCTL32_hModule`, `IDS_*` strings.

- **Integration role**
  - Provides application-facing Task Dialog compatibility in Wine’s `comctl32_v6`.
  - Integrates with SysLink (`WC_LINK`) for hyperlink-enabled content/footer/expanded text.
  - Callback contract (`pfCallback`) is central for host-driven behavior.

- **Risks / caveats**
  - Large dynamic layout path has many state combinations; regressions likely around resize/navigation/expando/footer interactions.
  - `TDM_NAVIGATE_PAGE` reinitializes control tree; state persistence is selective and callback ordering matters.
  - Timer behavior (`TDF_CALLBACK_TIMER`) depends on callback return `S_FALSE` semantics for tick reset.

- **Study notes**
  - Best entry for runtime behavior: `taskdialog_proc()` switch on `TDM_*` and window messages.
  - For sizing issues, trace `taskdialog_get_dialog_width()` + `taskdialog_layout()` + `taskdialog_get_*_size()` helpers.

