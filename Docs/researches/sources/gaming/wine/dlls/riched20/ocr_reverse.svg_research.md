# Research: sources/gaming/wine/dlls/riched20/ocr_reverse.svg

Source group: `group-019375-cf6576f8b4cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/riched20/ocr_reverse.cur`
- **Purpose**: Binary Windows cursor resource (`.cur`) for an “OCR reverse” cursor asset used by `riched20`.
- **Important symbols/config**: Header bytes indicate CUR format (`00 00 02 00`) with multiple images (`06 00` entries), consistent with multi-size cursor packaging.
- **Dependencies**: Consumed via Windows resource loading path (resource ID is in `res.h` as `OCR_REVERSE 107`).
- **Integration role**: Runtime cursor bitmap container; likely paired with the SVG source and used when cursor state changes in UI code elsewhere.
- **Risks**: Binary-only asset is hard to review/diff; hotspot/image-entry mismatch can break pointer precision and only appears at runtime.
- **Study notes**: Validate by loading the resource in a cursor viewer and confirming hotspots/sizes (likely 64/48/32 variants plus compatibility entries).

## `sources/gaming/wine/dlls/riched20/ocr_reverse.svg`
- **Purpose**: Editable source artwork for the reverse cursor.
- **Important symbols/config**:  
  - `rect` IDs encode metadata: `hotspot:64`, `hotspot:48`, `hotspot:32`, and `cursor:<size>-32` regions.  
  - Includes vector path groups and embedded base64 PNG raster layers (`cursor:64-1`, `cursor:48-1`, `cursor:32-1`).
- **Dependencies**: Inkscape-authored SVG; likely part of an asset-generation path to `.cur`.
- **Integration role**: Human-editable canonical cursor design/source-of-truth.
- **Risks**: Dual vector+raster content can drift; hotspot metadata is convention-based and fragile if IDs are renamed.
- **Study notes**: If regenerating `.cur`, preserve ID naming and hotspot coordinates (`x=27/20/13`, `y=0`) to avoid behavior regressions.

## `sources/gaming/wine/dlls/riched20/paint.c`
- **Purpose**: Core rendering, repaint, selection/highlight, table/paragraph decoration, caret visibility, zoom conversion, and scroll synchronization for RichEdit.
- **Important symbols/config**:
  - Paint pipeline: `editor_draw()`, `draw_paragraph()`, `draw_run()`, `draw_text_with_style()`, `draw_text()`, `draw_space()`.
  - Repaint/update entry points: `ME_Repaint()`, `ME_UpdateRepaint()`, `ME_RewrapRepaint()`, `ME_InvalidateSelection()`.
  - Geometry/units: `ME_twips2pointsX/Y()`, zoom fields `nZoomNumerator/Denominator`.
  - Borders/tables: `ME_DrawParaDecoration()`, `draw_table_borders()`, `border_details[]`, `pen_colors[]`.
  - Scrollbars/scrolling: `ME_UpdateScrollBar()`, `scroll_abs()`, `editor_ensure_visible()`.
- **Dependencies**:
  - GDI/Uniscribe (`ExtTextOutW`, `ScriptTextOut`, pens/brushes/regions, clip ops).
  - Host interface (`ITextHost_Tx*` methods for colors, invalidation, scrollbars, notifications).
  - Internal model/types from `editor.h` (`ME_Paragraph`, `ME_Run`, `ME_Cell`, flags).
- **Integration role**: The visible behavior layer that translates layout/model state into pixels and host notifications.
- **Risks**:
  - Many state branches (`bEmulateVersion10`, selection hiding, opaque/transparent background) can diverge from native behavior.
  - Border format handling has known FIXME gaps and version ambiguity.
  - Scroll range is scaled to 16-bit for host APIs; large docs may lose precision.
- **Study notes**: For rendering bugs, trace from `editor_draw()` -> paragraph/run draw path, then verify selection clipping and table-border branches.

## `sources/gaming/wine/dlls/riched20/para.c`
- **Purpose**: Paragraph lifecycle and formatting logic: creation/destruction, split/join, rewrap marking, numbering/bullets, table flags, and paragraph-format selection APIs.
- **Important symbols/config**:
  - Lifecycle: `para_create()`, `para_destroy()`, `para_split()`, `para_join()`.
  - Rewrap tracking: `para_mark_rewrap()`, `editor_mark_rewrap_all()`, RB-tree mark set (`marked_paras`).
  - Numbering: `para_num_get_num()`, `para_num_get_str()`, `para_num_init()`, `para_num_clear_list()`.
  - Format apply/query: `para_set_fmt()`, `editor_set_selection_para_fmt()`, `editor_get_selection_para_fmt()`.
  - Table linkage flags: `table_update_flags()`, `MEPF_*`, `PFE_TABLE/PFE_TABLEROWDELIMITER`.
- **Dependencies**:
  - Internal DI/run/undo/editor primitives from `editor.h`.
  - Wine RB-tree (`wine_rb_*`) for paragraph mark indexing.
  - Host defaults for initial paragraph format (`ITextHost_TxGetParaFormat`).
- **Integration role**: Owns structural consistency of the text model used later by wrap/paint/streaming logic.
- **Risks**:
  - Split/join cursor and char-offset rewrites are error-prone and can corrupt model if invariants break.
  - Numbering caches must be cleared across list boundaries; stale data can produce wrong list text.
  - Table flag transitions depend on subtle state combinations and version mode.
- **Study notes**: For paragraph-format bugs, inspect `para_set_fmt()` mask handling and list-cache invalidation first.

## `sources/gaming/wine/dlls/riched20/reader.c`
- **Purpose**: RTF tokenizer/parser plus text-writer bridge into RichEdit model insertion.
- **Important symbols/config**:
  - Tokenization: `_RTFGetChar()`, `GetChar()`, `_RTFGetToken2()`, `RTFGetToken()`, `RTFUngetToken()`.
  - Routing/callback framework: `RTFRouteToken()`, class/destination callback tables.
  - Destination readers: `ReadFontTbl()`, `ReadColorTbl()`, `ReadStyleSheet()`, `ReadPictGroup()`, etc.
  - Control-word dictionary: massive `rtfKey[]`, hash index via `LookupInit()/Lookup()/Hash()`.
  - Output conversion: `RTFPutCodePageChar()`, `RTFFlushCPOutputBuffer()`, `RTFPutUnicodeChar()`.
  - RichEdit hooks: `ME_RTFCharAttrHook`, `ME_RTFParAttrHook`, `ME_RTFTblAttrHook`, `ME_RTFSpecialCharHook`.
- **Dependencies**:
  - Stream abstraction (`ME_InStream`, `ME_StreamInFill`), Win32 codepage conversion APIs.
  - RichEdit editor insertion APIs (`ME_InsertTextFromCursor`, paragraph format apply).
- **Integration role**: Entry path for importing RTF/plain text into internal document state with charset/style/table interpretation.
- **Risks**:
  - Parser is permissive in places but still assumes specific group/token structures; malformed RTF can trigger warnings/errors or content loss.
  - Unknown destinations are skipped, which intentionally drops unsupported data.
  - Memory allocation/realloc paths are numerous; failure handling is inconsistent.
- **Study notes**: For import fidelity issues, trace control handling in `ControlClass()` and `SpecialChar()` plus destination-skipping behavior.

## `sources/gaming/wine/dlls/riched20/res.h`
- **Purpose**: Resource ID definitions for `riched20`.
- **Important symbols/config**: `#define OCR_REVERSE 107`.
- **Dependencies**: Used by resource scripts/code that loads cursor resource.
- **Integration role**: Stable symbolic mapping between code and compiled resource table.
- **Risks**: ID collisions or mismatches with `.rc`/binary resource set.
- **Study notes**: Confirm `107` matches the compiled resource declaration in the RC file.

## `sources/gaming/wine/dlls/riched20/riched20.spec`
- **Purpose**: Wine DLL export specification for `riched20`.
- **Important symbols/config**:
  - Exported entry points: `CreateTextServices`, `REExtendedRegisterClass`, `RichEdit10ANSIWndProc`, `RichEditANSIWndProc`.
  - Exported COM IIDs: `IID_IRichEditOle`, `IID_IRichEditOleCallback`, `IID_ITextServices`, `IID_ITextHost`, `IID_ITextHost2`.
- **Dependencies**: Wine build/export tooling and runtime loader.
- **Integration role**: Defines ABI surface for consumers expecting RichEdit APIs/identifiers.
- **Risks**: Signature or ordinal mismatches would break binary compatibility.
- **Study notes**: Keep this aligned with implementation and tests whenever public API changes.

## `sources/gaming/wine/dlls/riched20/riched_tom.idl`
- **Purpose**: IDL for Text Object Model (TOM) COM library and interfaces used by RichEdit automation.
- **Important symbols/config**:
  - Library: `tom` (`uuid 8cc497c9-a1df-11ce-8098-00aa0047be5d`), `version(1.0)`.
  - Large `tomConstants` enum mirrors TOM flags/modes.
  - Interfaces: `ITextDocument`, `ITextRange`, `ITextSelection`, `ITextFont`, `ITextPara`, `ITextStoryRanges` with dual/oleautomation signatures.
  - `#pragma makedep regtypelib` indicates typelib generation dependency.
- **Dependencies**: `unknwn.idl`, `objidl.idl`, `oaidl.idl`, `stdole2.tlb`.
- **Integration role**: Contract layer for COM automation clients; drives proxy/stub/type library outputs and implementation obligations.
- **Risks**:
  - Any divergence from native TOM semantics causes app compatibility issues even when COM marshaling works.
  - Constant values are ABI/signature-critical; accidental edits are high risk.
- **Study notes**: Use this file as canonical interface spec; verify implementation coverage method-by-method when debugging TOM behavior.

