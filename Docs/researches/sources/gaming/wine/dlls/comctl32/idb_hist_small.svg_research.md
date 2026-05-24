# Research: sources/gaming/wine/dlls/comctl32/idb_hist_small.svg

Source group: `group-018523-0d7c0316cfd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [`sources/gaming/wine/dlls/comctl32/datetime.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/comctl32/datetime.c)
- **Purpose:** Implements Wine’s Date/Time Picker control (`DATETIMEPICK_CLASSW`) including text field editing, dropdown month calendar, optional checkbox (`DTS_SHOWNONE`), and optional up/down spinner (`DTS_UPDOWN`).
- **Important symbols/config:** `DATETIME_INFO`; format token constants (`ONEDIGITDAY`, `FULLYEAR`, `DT_STRING`, etc.); `allowedformatchars`/`maxrepetition`; date bounds (`1752-09-14` to `9999-12-31`); message handlers for `DTM_*` and core `WM_*`.
- **Dependencies:** Month calendar APIs/messages (`MCM_*`, `MONTHCAL_*` helpers), up/down control notifications (`UDN_DELTAPOS`), locale APIs (`GetLocaleInfoW`), theming (`GetWindowTheme`/`DrawThemeBackground`), accessibility (`NotifyWinEvent`).
- **Integration role:** Acts as a composite control that forwards range/color/font requests to child monthcal, emits `DTN_*` notifications to parent, and translates keyboard/mouse edits into `SYSTEMTIME` changes.
- **Risks:** Known unimplemented features (file TODO); format parsing has fixed buffers/field arrays with explicit “crash ahead” warning on overflow; several style/layout `FIXME`s; subtle formatting edge cases (e.g., custom/locale token handling) are easy regression points.
- **Study notes:** Trace `DATETIME_WindowProc` first, then edit pipeline `WM_CHAR/WM_KEYDOWN -> DATETIME_ApplySelectedField -> DATETIME_SetSystemTime -> DTN_DATETIMECHANGE`; separately trace dropdown flow `WM_LBUTTONDOWN` on calendar button -> `MCN_SELECT`.

### [`sources/gaming/wine/dlls/comctl32/dpa.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/comctl32/dpa.c)
- **Purpose:** Implements Dynamic Pointer Array (DPA): growable array of `void*` with insert/delete/sort/search/stream serialization.
- **Important symbols/config:** `DPA` struct (`nItemCount`, `ptrs`, `hHeap`, `nGrow`, `nMaxCount`); `STREAMDATA`; exported APIs `DPA_Create*`, `DPA_SetPtr`, `DPA_InsertPtr`, `DPA_DeletePtr`, `DPA_Sort`, `DPA_Search`, `DPA_LoadStream`, `DPA_SaveStream`, `DPA_Merge`.
- **Dependencies:** Win32 heap APIs (`HeapAlloc/ReAlloc/Free`), COM `IStream`, caller callbacks (`PFNDPACOMPARE`, `PFNDPAMERGE`, `PFNDPASTREAM`).
- **Integration role:** Core utility container used by higher-level controls/shell-style code where pointer ownership is external and compare/merge behavior is caller-defined.
- **Risks:** Uses legacy pointer/code validators (`IsBadWritePtr`, `IsBadCodePtr`); some allocation paths are minimally defensive; shrink/realloc behaviors may leave state changed even when return indicates failure.
- **Study notes:** Understand semantics differences between linear and sorted `DPA_Search`, and union/intersect behavior in `DPA_Merge`; callback ownership policy is critical when integrating.

### [`sources/gaming/wine/dlls/comctl32/draglist.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/comctl32/draglist.c)
- **Purpose:** Adds drag-and-drop behavior to list boxes via subclassing (`MakeDragList`) and parent notifications.
- **Important symbols/config:** `DRAGLISTDATA`; registered message `uDragListMessage` (`DRAGLISTMSGSTRINGW`); timer constants (`DRAGLIST_TIMERID`, `DRAGLIST_SCROLLPERIOD`); APIs `DrawInsert`, `LBItemFromPt`.
- **Dependencies:** Subclass framework (`SetWindowSubclass`), listbox messages (`LB_GETITEMRECT`, `LB_SETTOPINDEX`), cursor/icon resources (`IDC_COPY`, `IDI_DRAGARROW`), parent callback contract via registered message (not `WM_NOTIFY`).
- **Integration role:** Provides Win32-compatible drag list UX (begin/drag/drop/cancel) while leaving item movement policy to parent handling of `DL_*` notifications.
- **Risks:** Global state (`dwLastScrollTime`, `hDragArrow`) is shared process-wide; allocation/subclass failure handling is thin; coordinate conversion checks are brittle.
- **Study notes:** Main state machine is in `DragList_SubclassWindowProc`; verify drag cancel and timer auto-scroll behavior before changing.

### [`sources/gaming/wine/dlls/comctl32/dsa.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/comctl32/dsa.c)
- **Purpose:** Implements Dynamic Structure Array (DSA): growable contiguous storage for fixed-size elements.
- **Important symbols/config:** `_DSA` (`nItemCount`, `pData`, `nMaxCount`, `nItemSize`, `nGrow`); APIs for create/destroy/get/set/insert/delete/enumerate/clone.
- **Dependencies:** `Alloc/ReAlloc/Free` helpers from comctl32, caller-provided element pointers/callbacks.
- **Integration role:** Low-level container for compact fixed-size records where contiguous memory and index-based access are needed.
- **Risks:** Integer overflow checks are inconsistent across paths; realloc-shrink edge cases can surface failure semantics oddities; data is moved with `memmove`, so external pointers to elements are invalidated on mutations.
- **Study notes:** Compare `DSA_SetItem` vs `DSA_InsertItem` growth semantics; integration code should avoid caching element pointers long-term.

### [`sources/gaming/wine/dlls/comctl32/flatsb.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/comctl32/flatsb.c)
- **Purpose:** Stub implementation of Flat Scroll Bar APIs; mostly defers to standard scrollbar APIs.
- **Important symbols/config:** `InitializeFlatSB`, `UninitializeFlatSB`, `FlatSB_*` property calls (currently nonfunctional), and pass-through wrappers (`FlatSB_SetScrollInfo`, etc.).
- **Dependencies:** Standard user32 scrollbar APIs (`EnableScrollBar`, `SetScrollPos`, `GetScrollInfo`, etc.).
- **Integration role:** Compatibility surface so callers linking against flat-scrollbar exports still work, albeit without true flat-style behavior.
- **Risks:** Explicitly incomplete (`TODO`); property getters/setters return failure; callers expecting real flat scrollbar state/styling may misbehave.
- **Study notes:** Treat as compatibility shim, not full control; any feature work here should start with state model + subclassing architecture.

### [`sources/gaming/wine/dlls/comctl32/header.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/comctl32/header.c)
- **Purpose:** Full header control implementation (`WC_HEADERW`) including painting, item management, ordering, resizing, dragging, hot tracking, custom draw, and ANSI/Unicode notification bridging.
- **Important symbols/config:** `HEADER_INFO`, `HEADER_ITEM`, order mapping arrays (`items` + `order`), callback masks (`HDI_TEXT`/`HDI_IMAGE` callback handling), divider constants, notify conversion (`HEADER_NotifyCodeWtoA`).
- **Dependencies:** Common controls theming, imagelists, custom draw (`NM_CUSTOMDRAW`), accessibility events (`NotifyWinEvent`), notification ecosystem (`HDN_*`, `HDM_*`, `WM_NOTIFYFORMAT`).
- **Integration role:** Central column-header primitive used by list/report views; responsible for geometry/order semantics and user interaction policy.
- **Risks:** Complex mutable state across drag/track/hot/callback flows; partial filter-feature support (`HDI_FILTER` marked unsupported); multiple realloc/memmove-heavy paths can regress ordering/index invariants.
- **Study notes:** Start with message map in `HEADER_WindowProc`, then study three critical pipelines: item CRUD/order (`HDM_INSERT/SET/DELETE/SETORDERARRAY`), mouse interaction (`WM_LBUTTON*`/`WM_MOUSEMOVE`), and callback item lifecycle (`HEADER_PrepareCallbackItems`/`HEADER_FreeCallbackItems`).

### [`sources/gaming/wine/dlls/comctl32/hotkey.c`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/comctl32/hotkey.c)
- **Purpose:** Implements Hotkey edit control (`HOTKEY_CLASSW`) handling modifier tracking, invalid-combination rules, display formatting, and caret/focus behavior.
- **Important symbols/config:** `HOTKEY_INFO`; `HotKey`, `CurrMod`, `InvComb`, `InvMod`; invalid-combo logic (`HOTKEY_IsCombInv`); messages `HKM_GETHOTKEY`, `HKM_SETHOTKEY`, `HKM_SETRULES`.
- **Dependencies:** Keyboard translation APIs (`MapVirtualKeyW`, `GetKeyNameTextW`), parent edit-coloring contract (`WM_CTLCOLOREDIT`), edit-like nonclient paint (`COMCTL32_NCPaint`).
- **Integration role:** Provides Win32-compatible UI for recording/displaying keyboard shortcuts and emits `EN_CHANGE` to parent on updates.
- **Risks:** Fixed-size `strNone[15]` comment indicates potential localization truncation concern; key handling mixes `WM_CHAR`/`WM_KEYDOWN` paths and depends on scan-code correctness.
- **Study notes:** Validate modifier-only transitions and invalid-rule substitution paths first; ensure consumers interpret returned `WORD` format (`LOBYTE` virtual key, `HIBYTE` modifiers).

### [`sources/gaming/wine/dlls/comctl32/idb_cmdlink.bmp`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/comctl32/idb_cmdlink.bmp)
- **Purpose:** Binary bitmap resource used by comctl32 command-link related UI assets.
- **Important symbols/config:** Raw BMP payload (appears 32bpp from header bytes); dimensions appear encoded in header (not human-maintainable in this form).
- **Dependencies:** Resource loading path in comctl32 (via resource IDs in build/resource scripts, not shown in this snippet).
- **Integration role:** Runtime visual asset; no logic, but tied to themed/non-themed rendering quality.
- **Risks:** Binary-only diffs are hard to review; easy to introduce accidental corruption without visual checks.
- **Study notes:** Prefer editing source art (if available) and regenerating BMP deterministically; verify consumer resource IDs when touching.

### [`sources/gaming/wine/dlls/comctl32/idb_hist_large.bmp`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/comctl32/idb_hist_large.bmp)
- **Purpose:** Large history/navigation icon strip bitmap resource.
- **Important symbols/config:** BMP with extended header and alpha-capable 32bpp layout; header indicates large sprite sheet dimensions.
- **Dependencies:** Loaded as UI resource by comctl32 components that need larger toolbar glyphs.
- **Integration role:** Pixel-level runtime asset paired with vector/source artwork for generation.
- **Risks:** Asset drift from SVG source; binary merge conflicts are opaque.
- **Study notes:** Keep BMP and corresponding SVG synchronized; verify final render on standard DPI and themed backgrounds.

### [`sources/gaming/wine/dlls/comctl32/idb_hist_large.svg`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/comctl32/idb_hist_large.svg)
- **Purpose:** Editable vector source for the large history icon strip.
- **Important symbols/config:** Inkscape-authored SVG with gradients, paths, and embedded base64 PNG sub-images; includes multiple icon groups plus folder-like glyph.
- **Dependencies:** Authoring tools (Inkscape) and build/tooling that rasterize/ship BMP counterparts.
- **Integration role:** Source-of-truth style asset for maintainable icon edits before raster export.
- **Risks:** Embedded raster fragments reduce pure-vector editability; manual edits can desync from shipped BMP.
- **Study notes:** If changing visuals, update this file first, regenerate BMP, and compare in-app rendering rather than only file diffs.

### [`sources/gaming/wine/dlls/comctl32/idb_hist_small.bmp`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/comctl32/idb_hist_small.bmp)
- **Purpose:** Small history/navigation icon strip bitmap resource.
- **Important symbols/config:** 32bpp BMP sprite strip (header implies compact dimensions suitable for small toolbar icons).
- **Dependencies:** Runtime resource consumers in comctl32 for small icon mode.
- **Integration role:** Pixel asset for classic/small UI presentations.
- **Risks:** Same binary-review and corruption risks as other BMP resources; mismatch with SVG source can produce inconsistent icon sets.
- **Study notes:** Treat as generated artifact when possible; validate icon alignment and alpha edges after regeneration.

### [`sources/gaming/wine/dlls/comctl32/idb_hist_small.svg`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/comctl32/idb_hist_small.svg)
- **Purpose:** Editable vector source for small history icon strip.
- **Important symbols/config:** Inkscape document (`bitmap:80-32`) with gradients, path-based folder glyph, and embedded base64 PNG icons laid out at 16x16 cells.
- **Dependencies:** Inkscape-compatible SVG tooling and raster export path.
- **Integration role:** Maintains the small-size visual design that maps to `idb_hist_small.bmp`.
- **Risks:** Contains editor-specific metadata and embedded images, which can create noisy diffs and portability quirks.
- **Study notes:** Keep cell grid/alignment consistent with sprite consumers; prefer scripted export to keep deterministic output.

