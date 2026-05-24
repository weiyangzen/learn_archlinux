# Research: sources/gaming/wine/dlls/user32/sysparams.c

Source group: `group-019545-1471a17c6c02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/gaming/wine/dlls/user32/msgbox.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/user32/msgbox.c)
- Purpose: Implements `MessageBox*`/`MessageBoxIndirect*` APIs, dialog proc, runtime layout, button/icon selection, and modal behavior.
- Important symbols/config: `MSGBOX_OnInit`, `MSGBOX_DlgProc`, `MSGBOX_EnumProc`, `ThreadWindows`, `MB_*` style handling (`MB_TYPEMASK`, `MB_ICONMASK`, `MB_DEFMASK`, `MB_TASKMODAL`, `MB_SYSTEMMODAL`), `MSGBOX_IDICON`, `MSGBOX_IDTEXT`.
- Dependencies: heavy `NtUser*` calls (window pos/focus/context help/enable), `DialogBoxIndirectParamW`, resource lookup via `FindResourceExW(...,"MSGBOX")`, `LoadStringW`, `LoadIconW`, monitor APIs for centering.
- Integration role: Central UI compatibility layer for Win32 message boxes; bridges ANSI/Unicode and resource-ID/string-pointer inputs, and uses dialog template from `user32.rc`.
- Risks: `MessageBoxTimeout*` is explicitly unsupported (FIXME), Help button action only partially implemented, allocation/realloc paths are lightly checked, sizing/layout behavior can diverge subtly from Windows.
- Study notes: Compare button pruning/order/default-focus logic against native behavior; verify task-modal disable/restore lifecycle; correlate template controls with runtime deletion/repositioning.

### [sources/gaming/wine/dlls/user32/nonclient.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/user32/nonclient.c)
- Purpose: Non-client helpers for caption drawing and selected system-command handling.
- Important symbols/config: `DrawCaption`, `DrawCaptionTempA`, `NC_HandleSysCommand`, `SC_ABOUTWINE`, `USER_NonClientButtonDraw`.
- Dependencies: `NtUserDrawCaptionTemp`, `NtUserMessageCall`, `WinExec`, dynamic `shell32!ShellAboutA`, `ntdll!wine_get_version`, `DrawFrameControl`.
- Integration role: Hooks into default window proc path for `WM_SYSCOMMAND` and non-client button rendering.
- Risks: legacy `WinExec("taskman.exe")` path, partial command coverage, About Wine path depends on runtime symbol availability.
- Study notes: Verify which `SC_*` commands are expected to be intercepted here vs win32u/defproc; check button-type coverage beyond MDI set.

### [sources/gaming/wine/dlls/user32/property.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/user32/property.c)
- Purpose: Implements window property APIs (`GetProp/SetProp/RemoveProp`, `EnumProps*`).
- Important symbols/config: `get_properties`, `ATOM_BUFFER_SIZE`, `EnumPropsA/W_relay`, `EnumPropsExA/W`.
- Dependencies: `NtUserGetProp/SetProp/RemoveProp/BuildPropList`, atom APIs (`GlobalGetAtomNameA/W`), ACP conversion for A variants.
- Integration role: Thin user32 wrapper translating string/atom naming and callback signatures to/from kernel-side property storage.
- Risks: fixed 256-char atom buffer (long names truncated/failed conversion), returns `-1` on enum setup failure (Win32-compat subtlety).
- Study notes: Track behavior when callbacks return 0 (early stop) and when atom-name lookup fails for entries.

### [sources/gaming/wine/dlls/user32/resource.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/user32/resource.c)
- Purpose: USER resource helpers: accelerator load/create/copy, `LoadStringA/W`, `GetGuiResources`.
- Important symbols/config: `PE_ACCEL` (resource layout), `LoadAcceleratorsW/A`, `CreateAcceleratorTableA`, `CopyAcceleratorTableA`, `LoadStringW/A`.
- Dependencies: resource APIs (`FindResourceW`, `LoadResource`, `SizeofResource`, `LockResource`), `NtUserCreateAcceleratorTable`, NLS conversion helpers.
- Integration role: Converts compiled resources into runtime user objects and bridges A/W string/resource semantics.
- Risks: `GetGuiResources` is stub (`ERROR_CALL_NOT_IMPLEMENTED`), `LoadStringA` returns `-1` when `buflen==0` (quirky compatibility behavior), A-path lossy conversion for non-ACP chars.
- Study notes: `LoadStringW` supports pointer-return mode when `buflen==0` (buffer treated as `LPWSTR*`), important for compatibility.

### [sources/gaming/wine/dlls/user32/resources.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/user32/resources.h)
- Purpose: Shared resource/control/string ID definitions for user32 resources and code.
- Important symbols/config: `MSGBOX_IDICON`, `MSGBOX_IDTEXT`, `IDS_ERROR`, `IDS_STRING_*`, `MDI_IDC_LISTBOX`, `IDS_MDI_MOREWINDOWS`.
- Dependencies: Win32 headers (`winuser.h`, `dlgs.h` etc.) and IDs consumed by `msgbox.c`/resource scripts.
- Integration role: Contract between C logic and `user32.rc` template/string resources.
- Risks: ID drift between header and `.rc` breaks runtime lookup/layout assumptions.
- Study notes: Treat as ABI-like internal map; keep synchronized with dialog templates and string table.

### [sources/gaming/wine/dlls/user32/scroll.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/user32/scroll.c)
- Purpose: Scrollbar drawing and message dispatch glue, plus exported scroll info/pos/range APIs.
- Important symbols/config: `SCROLL_DrawArrows`, `SCROLL_DrawInterior`, `USER_ScrollBarDraw`, `USER_ScrollBarProc`, `GetScrollInfo/Pos/Range`, `SetScrollPos/Range`.
- Dependencies: `NtUserScrollBarWndProc`/`NtUserMessageCall`, GDI primitives (`PatBlt`, `DrawEdge`, `DrawFrameControl`), system color helpers.
- Integration role: Couples user-visible painting/state cues with win32u-managed scrollbar behavior and standard API wrappers.
- Risks: hardcoded raster ops and visual quirks for compatibility, limited explicit error handling in wrapper APIs, behavior differences for `SB_CTL` forwarding via `SendMessageW`.
- Study notes: Focus on capture/hit-test interactions (`tracking_info`) and sizegrip/sizebox special styles.

### [sources/gaming/wine/dlls/user32/static.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/user32/static.c)
- Purpose: Full static-control window proc and paint pipeline for text, icon, bitmap, metafile, owner-draw, etched/frame variants.
- Important symbols/config: `StaticWndProc_common`, `staticPaintFunc[]`, `STATIC_SetIcon/Bitmap/EnhMetaFile`, `STATIC_GetImage`, `STATIC_TryPaintFcn`, private data offsets `HFONT_GWL_OFFSET`/`HICON_GWL_OFFSET`.
- Dependencies: `NtUserSet/GetPrivateData`, `NtUserSetWindowFNID`, paint helpers (`set_control_clipping`, `DrawTextW`, `NtUserDrawIconEx`), parent `WM_CTLCOLORSTATIC` contract.
- Integration role: Implements control behavior expected by many dialog/UI components, including style-driven auto-sizing and notification messages (`STN_*`).
- Risks: some behavior intentionally incomplete (`SS_RIGHTJUST`, icon destruction FIXME), frequent immediate repaint calls can be expensive, object ownership semantics depend on caller (possible leaks/misuse).
- Study notes: Message handling split (default proc for many paths), ANSI resource-name decoding quirks in `WM_NCCREATE`, and `SS_NOPREFIX`/`SS_SIMPLE` text behavior are compatibility-sensitive.

### [sources/gaming/wine/dlls/user32/sysparams.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/user32/sysparams.c)
- Purpose: Large system-parameter/display/DPI/monitor API layer with A/W marshaling and process/thread DPI-context management.
- Important symbols/config: `SYSPARAMS_Init`, `SystemParametersInfoA/W/ForDpi`, `get_ntuser_dpi_context`, `is_valid_dpi_awareness_context`, `set_thread_dpi_awareness_context`, `GetDpiForSystem`, display settings and monitor APIs.
- Dependencies: broad `NtUser*` surface, activation context and IFEO queries, registry/PEB-based startup settings, GDI/NLS conversion, critical section guarded shared display DC.
- Integration role: Main user32 façade for environment/system metrics and DPI behavior; synchronizes with win32u expectations (explicit “keep in sync” notes).
- Risks: several stubs (`EnableNonClientDpiScaling`, DPI hosting behavior, display config setters), strict DPI-context validation may expose app-compat edge cases, split ownership of wallpaper update path.
- Study notes: DPI logic is central and cross-layer; verify parity with win32u structures/macros and legacy `dpiAware` manifest handling.

### [sources/gaming/wine/dlls/user32/text.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/user32/text.c)
- Purpose: Implements text layout/render APIs (`DrawText*`, `GrayString*`, `TabbedTextOut*`, `GetTabbedTextExtent*`) with complex wrapping/ellipsis/prefix behavior.
- Important symbols/config: `TEXT_Ellipsify`, `TEXT_PathEllipsify`, `TEXT_WordBreak` (uses Uniscribe `ScriptBreak`), `TEXT_NextLineW`, `TEXT_DrawUnderscore`, `DrawTextExW/A`.
- Dependencies: GDI text measurement/draw APIs, Uniscribe (`usp10.h`), A/W conversion via codepage from DC, helper brushes/pens.
- Integration role: Core text compatibility engine used widely by controls/dialog painting, including DT_* semantics and modified-string behavior.
- Risks: high algorithmic complexity and many flag interactions (word-break + ellipsis + tabs + prefixes), fixed line buffer (`MAX_BUFFER`), manual prefix reanalysis can diverge in corner cases.
- Study notes: Prioritize tests around `DT_MODIFYSTRING`, `DT_PATH_ELLIPSIS`, bidi/RTL flags, and newline handling (`CR/LF` normalization logic).

### [sources/gaming/wine/dlls/user32/uitools.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/user32/uitools.c)
- Purpose: UI drawing utility layer: `DrawEdge`, `DrawFrameControl`, `DrawState`, rectangle geometry APIs, fill/frame/focus helpers.
- Important symbols/config: edge color lookup tables (`LT*`/`RB*`), `set_control_clipping`, `UITOOLS95_DrawRectEdge/DiagEdge`, `UITOOLS95_DrawFrame*`, `UITOOLS_DrawState`.
- Dependencies: GDI pens/brushes/ROP operations, syscolor helpers (`SYSCOLOR_GetPen`, `GetSysColorBrush`, `SYSCOLOR_Get55AABrush`), text/icon draw paths.
- Integration role: Shared rendering backend for classic Win32 controls and non-client visuals; also provides standard RECT API exports.
- Risks: intentionally Win95-style emulation quirks, many bitflag combinations with fragile visual correctness, some stubs (`DrawAnimatedRects`).
- Study notes: Keep compatibility intent in mind; tables are effectively visual rules engine and easiest place to regress behavior.

### [sources/gaming/wine/dlls/user32/user32.rc](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/user32/user32.rc)
- Purpose: Compiled USER32 resources: menus, string table, dialog templates (`MSGBOX`, `MDI_MOREWINDOWS`), stock bitmaps/cursors/icons.
- Important symbols/config: `SYSMENU` includes `&About Wine` command ID `61761` (ties to `SC_ABOUTWINE`), `MSGBOX` dialog control set/IDs, `IDS_STRING_*`.
- Dependencies: `resources.h` IDs; consumed by runtime code (`msgbox.c`, non-client/system menu handlers, stock resource loaders).
- Integration role: Data backbone for localized UI labels and template-driven controls; also declares many OEM-style built-in resources.
- Risks: Resource ID/string/template mismatches can break runtime logic silently; language blocks (`LANG_ENGLISH`, `LANG_NEUTRAL`) affect lookup fallbacks.
- Study notes: `MSGBOX` template intentionally overprovisions buttons; runtime code prunes/repositions based on style, so both sides must stay aligned.

