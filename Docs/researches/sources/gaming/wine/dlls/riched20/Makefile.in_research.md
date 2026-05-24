# Research: sources/gaming/wine/dlls/riched20/Makefile.in

Source group: `group-019374-e68c2fac3677`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/gaming/wine/dlls/riched20/Makefile.in](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/riched20/Makefile.in)
- Purpose: Build definition for `riched20.dll` in Wine’s RichEdit implementation.
- Important symbols/configuration: `MODULE`, `IMPORTLIB`, Win32 `IMPORTS` (`uuid`, `ole32`, `oleaut32`, `imm32`, `user32`, `gdi32`), fixed image base via `EXTRADLLFLAGS`, product version `5,30,23,1215`.
- Dependencies: Links against COM/OLE, IME, USER/GDI subsystems.
- Integration role: Declares all source units composing rich edit behavior (caret, clipboard, editor core, layout, undo, tables, stream in/out, OLE).
- Risks: Static image base can conflict in unusual loader scenarios; source-list coupling means missing/renamed files break the module build.
- Study notes: The source list is a good roadmap for subsystem boundaries (`caret.c`, `editor.c`, `clipboard.c`, `table.c`, `wrap.c`, etc.).

## [sources/gaming/wine/dlls/riched20/caret.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/riched20/caret.c)
- Purpose: Cursor movement, selection semantics, caret visibility/positioning, text insertion/deletion, and mouse/keyboard selection behavior.
- Important symbols/configuration: `ME_SetCursorToStart/End`, `ME_GetSelection*`, `set_selection_cursors`, `ME_MoveCursorChars/Words`, `ME_InternalDeleteText`, `ME_InsertTextFromCursor`, `ME_ArrowKey`; heavy use of `MERF_*` and `MEPF_*` flags; `bEmulateVersion10` compatibility branches.
- Dependencies: Row/run/paragraph helpers, table helpers (`table_protect_partial_deletion`, row/cell traversal), undo stack (`add_undo_*`), text host caret APIs (`ITextHost_Tx*`), style subsystem.
- Integration role: Implements most low-level editing mutations and navigation primitives that `editor.c` dispatches from Win32 messages.
- Risks: High complexity around offset normalization and table boundaries; deletion/insertion updates many cursors and can regress on edge cases (end-paragraph runs, final EOP handling, mixed table/plain text transitions).
- Study notes: Start with selection invariants (`pCursors[0..3]`), then trace mutation paths (`ME_InternalDeleteText`, newline insertion), then navigation (`ME_ArrowKey`, word movement).

## [sources/gaming/wine/dlls/riched20/clipboard.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/riched20/clipboard.c)
- Purpose: In-process `IDataObject` and `IEnumFORMATETC` implementations for RichEdit copy/clipboard export.
- Important symbols/configuration: `DataObjectImpl`, `EnumFormatImpl`, `ME_GetDataObject`, lazy registration of `"Rich Text Format"` (`cfRTF`), formats `CF_UNICODETEXT` and optional RTF.
- Dependencies: OLE COM contracts (`IDataObject`, `IEnumFORMATETC`), global memory APIs (`GlobalAlloc/Lock/ReAlloc/Free`), streaming path via `ME_StreamOutRange`.
- Integration role: Producer side for copy/cut; consumed by paste code in `editor.c` and external clipboard clients.
- Risks: Memory ownership is delicate; `GetData` returns shared handles with `pUnkForRelease`; append/realloc logic in `ME_AppendToHGLOBAL` warrants careful review for size checks and failure handling.
- Study notes: Follow lifecycle: selection -> `ME_GetDataObject` -> format table -> `GetData`; compare with paste handlers in `editor.c` for round-trip behavior.

## [sources/gaming/wine/dlls/riched20/context.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/riched20/context.c)
- Purpose: Initialize/destroy transient rendering/layout context (`ME_Context`).
- Important symbols/configuration: `ME_InitContext`, `ME_DestroyContext`; DPI capture from HDC, fallback to `96` DPI; computes `nAvailWidth` from twips or view rect.
- Dependencies: GDI `GetDeviceCaps`, style selection cleanup via `select_style`.
- Integration role: Shared setup for measurement and coordinate conversion across caret/layout/paint paths.
- Risks: Incorrect HDC or width conversion propagates to hit-testing and wrap metrics.
- Study notes: Small but foundational; confirms where per-operation DPI and wrap width enter calculations.

## [sources/gaming/wine/dlls/riched20/editor.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/riched20/editor.c)
- Purpose: Central RichEdit engine: message dispatch, stream in/out, RTF parsing hooks, clipboard paste/copy orchestration, keyboard/mouse handling, editor lifecycle.
- Important symbols/configuration: `ME_MakeEditor`, `ME_DestroyEditor`, `editor_handle_message`, `ME_StreamIn`, `ME_FindText`, `ME_GetTextW`, `ME_UpdateLinkAttribute`; extensive `bEmulateVersion10` branching; mode flags (`TM_*`), property bits (`TXTBIT_*`), event mask handling.
- Dependencies: Nearly all internal modules plus Win32/OLE/RTF parser/IME/text host interfaces.
- Integration role: Hub connecting Windows messages and COM host callbacks to internal document/run/para/table/caret subsystems.
- Risks: Very high branch complexity and compatibility shims (v1.0 vs v4.1) increase regression surface; table + RTF parsing interactions are especially fragile; undo/event ordering sensitivity can cause user-visible divergence.
- Study notes: Read in layers: lifecycle/setup -> input handlers -> streaming/RTF -> clipboard -> utility queries; keep a map of where `ME_CommitUndo`, repaint, and selection notifications occur.

## [sources/gaming/wine/dlls/riched20/editor.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/riched20/editor.h)
- Purpose: Internal API surface and helper macros binding riched20 subsystems.
- Important symbols/configuration: `RUN_IS_HIDDEN`, `InitFormatEtc`, `get_text`, `debugstr_run`; dense cross-module prototypes; `ITextHost`/`ITextServices` macro wrappers.
- Dependencies: Relies on structural types from `editstr.h`; exposes interfaces to style/list/string/run/para/paint/table/undo/clipboard/editor modules.
- Integration role: Contract layer that keeps compilation units loosely coupled while sharing internal operations.
- Risks: Macro-heavy wrappers can obscure type errors and side effects; broad header increases recompilation and coupling pressure.
- Study notes: Use this as the function index for tracing call graphs during deeper source research.

## [sources/gaming/wine/dlls/riched20/editstr.h](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/riched20/editstr.h)
- Purpose: Core data model and constants for document structure, formatting, cursoring, undo, and editor state.
- Important symbols/configuration: `ME_Run`, `ME_Paragraph`, `ME_Row`, `ME_Cell`, `ME_TextEditor`, `ME_Cursor`, `ME_DisplayItem`; run flags (`MERF_*`), paragraph flags (`MEPF_*`), selection/undo enums.
- Dependencies: Win32, RichEdit, OLE, text services, Uniscribe, Wine utility headers.
- Integration role: Defines the in-memory document graph and runtime state all `.c` units mutate/read.
- Risks: Many invariants are implicit (e.g., sentinel paragraphs, end-run semantics, table row markers); violating them can corrupt traversal, layout, or selection behavior.
- Study notes: Establish invariants first (list topology, offset meanings, cursor semantics) before inspecting mutation-heavy code.

## [sources/gaming/wine/dlls/riched20/list.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/riched20/list.c)
- Purpose: Primitive doubly-linked-list operations and display-item allocation/destruction/traversal helpers.
- Important symbols/configuration: `ME_InsertBefore`, `ME_Remove`, `ME_FindItemBack/Fwd`, `ME_MakeDI`, `ME_DestroyDisplayItem`, `ME_DumpDocument`; type-class matcher `ME_DITypesEqual`.
- Dependencies: `editor.h`, style release, OLE object cleanup (`ME_DeleteReObject`), Wine list helpers.
- Integration role: Low-level infrastructure for all document edits; every run/paragraph/row/cell operation depends on these primitives.
- Risks: Any pointer/link misuse can corrupt the entire document chain; destroy path must balance style refs and re-object lifecycle.
- Study notes: Validate assumptions about sentinel nodes (`diTextStart`/`diTextEnd`) and item type transitions when tracing complex edits.

