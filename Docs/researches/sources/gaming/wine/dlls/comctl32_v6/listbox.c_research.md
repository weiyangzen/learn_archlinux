# Research: sources/gaming/wine/dlls/comctl32_v6/listbox.c

Source group: `group-018540-a59f4f40d67b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/comctl32_v6/edit.c`
- **Purpose:** Implements Wine’s `WC_EDITW` edit control behavior (single-line + multiline), including text storage, selection/caret movement, painting, scrolling, undo, clipboard, IME, word-break, margins, and Win32 message handling (`EM_*`, `WM_*`).
- **Important symbols/configuration:** `EDITSTATE` (core runtime state), `LINEDEF`/`LINE_END` (multiline layout model), `EF_*` internal flags, `BUFLIMIT_INITIAL`, `GROWLENGTH`, `HSCROLL_FRACTION`; registration via `EDIT_Register()` and dispatch in `EDIT_WindowProc`.
- **Dependencies:** Heavy use of `user32`/`gdi32` APIs, `usp10` (Uniscribe: `ScriptStringAnalyse`, `ScriptBreak`, CP↔X mapping), `imm32` (`Imm*` composition APIs), theme helpers (`COMCTL32_OpenThemeForWindow`, `COMCTL32_ThemeChanged`), and parent notifications (`EN_*`, `WM_COMMAND`).
- **Integration role:** Core text-entry widget implementation for comctl32 v6; also cooperates with combo/listbox flows (`ID_CB_LISTBOX`, `ES_COMBO`, dialog/default-button behavior, accessibility events via `NotifyWinEvent`).
- **Risks/hotspots:**  
  - Line-wrap/index math is complex (CRLF/soft/hard/rich endings, `EF_AFTER_WRAP`) and prone to off-by-one regressions.  
  - Buffer ownership transitions (`EM_GETHANDLE`/`EM_SETHANDLE`, `hloc32W` vs `hlocapp`) are fragile.  
  - Lock/unlock lifecycle (`EDIT_LockBuffer`/`EDIT_UnlockBuffer`) relies on strict pairing and window lifetime checks.  
  - Multiple partially implemented items remain in TODO (`EDITBALLOONTIP`, `EM_SHOW/HideBALLOONTIP`, etc.).
- **Study notes:** Start from `EDIT_WindowProc` routes, then follow mutation path `EDIT_EM_ReplaceSel` → line rebuild (`EDIT_BuildLineDefs_ML`) → invalidate/scroll/caret updates; separately trace rendering (`EDIT_WM_Paint` + Uniscribe cache invalidation).

### `sources/gaming/wine/dlls/comctl32_v6/listbox.c`
- **Purpose:** Implements Wine’s listbox and combolistbox window procedures: item storage, sorting/search, owner-draw plumbing, selection models, keyboard/mouse navigation, scrolling, painting, and combo-drop integration.
- **Important symbols/configuration:** `LB_DESCR` (instance state), `LB_ITEMDATA` (item payload), storage helpers (`resize_storage`, `insert_item_data`, `remove_item_data`), selection helpers (`LISTBOX_SetSelection`, `LISTBOX_MoveCaret`), painting (`LISTBOX_PaintItem`/`LISTBOX_Paint`), and class registration (`LISTBOX_Register`, `COMBOLBOX_Register`).
- **Dependencies:** `user32`/`gdi32` controls API, owner callbacks (`WM_DRAWITEM`, `WM_MEASUREITEM`, `WM_COMPAREITEM`, `WM_DELETEITEM`), theme APIs (`COMCTL32_OpenThemeForWindow`), shell-ish directory population (`FindFirstFileW`, `GetDriveTypeW`), and combo hooks (`HEADCOMBO`, `COMBO_FlipListbox`).
- **Integration role:** Provides both standalone `WC_LISTBOXW` and dropdown `ComboLBox` behavior, including notifications (`LBN_*`) and shared combo state handling (`CBF_*` via `HEADCOMBO`).
- **Risks/hotspots:**  
  - Global static `LISTBOX_Timer` is process-wide state, so concurrent listbox auto-scroll behavior can interfere across instances.  
  - Many style-dependent branches (`LBS_NODATA`, owner-draw fixed/variable, multicolumn, extended/multi-select) increase regression surface.  
  - Item storage semantics differ sharply for `LBS_NODATA` vs normal mode, making memory/selection bugs easy if invariants drift.
- **Study notes:** Read by message families in `LISTBOX_WindowProc`; validate state invariants around `top_item`, `focus_item`, `selected_item`, and `anchor_item` after insert/delete/scroll paths.

### `sources/gaming/wine/dlls/comctl32_v6/rsrc.rc`
- **Purpose:** Resource script for comctl32 v6 that embeds the assembly manifest.
- **Important symbols/configuration:** `WINE_MANIFEST RT_MANIFEST comctl32.manifest`.
- **Dependencies:** `winresrc.h` and external `comctl32.manifest` (build-time resource inclusion).
- **Integration role:** Ensures manifest metadata is packaged into the DLL/resource output.
- **Risks/hotspots:** Minimal logic risk; primary risk is manifest mismatch or missing file at build/package time.
- **Study notes:** Treat as resource wiring, not runtime logic.

