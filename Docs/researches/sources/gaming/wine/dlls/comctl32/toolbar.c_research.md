# Research: sources/gaming/wine/dlls/comctl32/toolbar.c

Source group: `group-018529-fdd82a74c2bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/comctl32/toolbar.c`

### Purpose
Implements Wine’s `ToolbarWindow32` control behavior for `comctl32`, including:
- Win32 toolbar message handling (`TB_*`, `CCM_*`, `WM_*`) via `ToolbarWindowProc`.
- Button/image/text state management.
- Layout, wrapping, autosize, drawing, hot-tracking, drag/drop customization, tooltips, and save/restore.

### Important Symbols / Configuration
- Core state:
  - `TOOLBAR_INFO`: full control state (styles, sizes, rows, imagelists, buttons, strings, tooltip/theme handles, hot/pressed/drag indices, etc.).
  - `TBUTTON_INFO`: per-button runtime state + geometry.
  - `TBITMAP_INFO`, `IMLENTRY`: bitmap source metadata and imagelist registry by ID.
- Key layout/render pipeline:
  - `TOOLBAR_CalcToolbar` → `TOOLBAR_WrapToolbar` / `TOOLBAR_LayoutToolbar` → `TOOLBAR_Refresh` → `TOOLBAR_DrawButton`.
- Message dispatch:
  - `ToolbarWindowProc` is the central router for nearly all toolbar behaviors.
- Compile/config switches:
  - `__WINE_COMCTL32_VERSION == 6` gates theming (`hTheme`, themed drawing, transparent erase behavior).
  - Extended style mask `TBSTYLE_EX_ALL` used to detect unknown ex styles.
- Default sizing constants:
  - `DEFPAD_CX/CY`, `DEFLISTGAP`, `SEPARATOR_WIDTH`, `DDARROW_WIDTH`, etc.

### Dependencies
- Win32/User/GDI/Comctl APIs: `CreateWindowExW`, `DrawEdge`, `ImageList_*`, tooltip messages (`TTM_*`), registry (`Reg*`), notifications (`WM_NOTIFY`), mouse tracking (`_TrackMouseEvent`), theming (`DrawThemeBackground`).
- Internal Wine/comctl32 helpers:
  - alloc/string helpers (`Alloc`, `Free`, `ReAlloc`, `Str_SetPtr*`),
  - globals (`comctl32_color`, `COMCTL32_hModule`, pattern brushes),
  - misc helpers (`COMCTL32_SetVersion`, `COMCTL32_RefreshSysColors`, etc.).

### Integration Role
- Registers toolbar window class in `TOOLBAR_Register`.
- Serves as the control implementation layer between application messages and parent notifications:
  - Sends many `TBN_*`, `NM_*`, tooltip notifications.
  - Forwards certain messages to parent (`WM_COMMAND`, owner-draw related, etc.).
- Coordinates with pager/tooltip/combobox-ex ecosystems (`PGN_*`, `TTN_*`, `CBEN_ENDEDIT*`).

### Risks / Notable Gaps
- Explicit TODOs and partial support are documented in-file (e.g., `TBSTYLE_REGISTERDROP`, several messages/notifications, wrapping/separator behavior refinements).
- Multiple `FIXME`/stub paths remain (`TB_SETBOUNDINGSIZE`, unknown message handler `TB_UNKWN464`, some replace bitmap cases, unsupported negative bitmap size behavior).
- Potential correctness hazards in edge paths:
  - Mixed ownership of `iString` (index vs pointer) is subtle and easy to regress.
  - Some functions compute `btnPtr = &buttons[nIndex]` before validating `nIndex` bounds (unsafe pattern).
  - `TOOLBAR_SetIndent` assigns `nIndent` before the “changed?” check, making recalculation branch effectively dead.
- Heavy behavior dependence on undocumented/native quirks (intentionally mirrored), increasing maintenance complexity.

### Study Notes
- Best entry points for understanding behavior:
  1. `ToolbarWindowProc` (message map),
  2. `TOOLBAR_INFO` / `TBUTTON_INFO` data model,
  3. layout (`TOOLBAR_CalcToolbar`, `TOOLBAR_WrapToolbar`, `TOOLBAR_LayoutToolbar`),
  4. paint/custom draw (`TOOLBAR_Refresh`, `TOOLBAR_DrawButton`),
  5. interaction (`TOOLBAR_LButtonDown/Up`, `TOOLBAR_MouseMove`, hot-item logic),
  6. customization dialog block (`TOOLBAR_CustomizeDialogProc` + drag-list handlers),
  7. persistence (`TOOLBAR_SaveRestore*`).
- The comments are valuable: they capture native-vs-MSDN differences and geometry rules (especially list vs non-list sizing).

