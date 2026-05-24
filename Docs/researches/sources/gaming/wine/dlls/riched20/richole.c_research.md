# Research: sources/gaming/wine/dlls/riched20/richole.c

Source group: `group-019376-d470330cb0b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/riched20/richole.c`

**Purpose**
- Implements RichEdit’s OLE/TOM COM surface: `IRichEditOle`, `ITextDocument2Old`, `ITextRange`, `ITextSelection`, `ITextFont`, and `ITextPara`.
- Bridges high-level COM calls into Wine RichEdit core (`ME_*` editor/run/selection APIs).
- Handles embedded OLE object sizing/drawing/lifetime.

**Important symbols/config**
- GUID/type-library plumbing: `LIBID_tom`, `IID_IText*`, `load_typelib()`, `get_typeinfo()`.
- Private backpointer IID: `IID_Igetrichole` to recover `text_services*`.
- Range tracking list: `services->rangelist`, `textranges_update_ranges()` for delete shifts.
- Font property mapping: `textfont_prop_id`, `textfont_prop_masks`, `get/set_textfont_prop*()`.
- OLE object rendering/sizing: `ME_GetOLEObjectSize()`, `draw_ole()`, `ME_CopyReObject()`, `ME_DeleteReObject()`.

**Dependencies**
- Heavy coupling to `editor.h` internals (`ME_Cursor`, `ME_SetCharFormat`, undo/rewrap/scroll functions, object lists).
- COM/OLE interfaces from `ole2.h`, `richole.h`, TOM ids from `tom.h`.
- Win32 GDI and system colors.

**Integration role**
- Primary COM boundary layer for RichEdit automation and host OLE embedding behavior.
- Keeps editor state coherent when text/ranges change, and exposes selection/document operations to automation clients.

**Risks**
- Large API surface is partially stubbed (`E_NOTIMPL` across many `ITextRange/ITextSelection/ITextPara/ITextDocument2Old` methods), so behavior diverges from native RichEdit.
- Complex ownership/lifetime paths (`child.reole`, list removal on release) are fragile under edge-case reentrancy.
- Unit handling around font values is subtle; conversions between twips/points are a likely regression hotspot.
- Range update math is delicate; text replacement/delete paths can desync stale ranges if offsets are mishandled.

**Study notes**
- Start with implemented “happy path” methods: `Get/SetText`, `Range`, `SetFont`, `Undo/Redo`, `GetObject/InsertObject`.
- Track one operation end-to-end (e.g., `ITextRange::SetText`) into `ME_*` primitives and range list updates.
- Use FIXME sites as a capability map of unimplemented TOM/OLE features.

---

## `sources/gaming/wine/dlls/riched20/row.c`

**Purpose**
- Row navigation helpers over wrapped layout rows (display artifacts, not document storage).

**Important symbols/config**
- Row traversal: `row_next()`, `row_next_all_paras()`, `row_prev_all_paras()`.
- Run access in row: `row_first_run()`, `row_next_run()`.
- Cursor helpers: `row_first_cursor()`, `row_end_cursor()`.
- Mapping utilities: `row_from_row_number()`, `row_number_from_char_ofs()`.

**Dependencies**
- `editor.h` display-item graph (`ME_DisplayItem`, paragraph/run walkers).

**Integration role**
- Supports viewport/layout/selection calculations where char offsets must map to visual rows.

**Risks**
- Depends on consistent row/paragraph markers; corrupt display-item chains can break assertions.
- Offset-to-row logic is linear and could be hot for very large docs.

**Study notes**
- Pair this with wrapping code to understand when row lists are rebuilt.
- Verify inclusive/exclusive behavior around EOP and last-row boundaries.

---

## `sources/gaming/wine/dlls/riched20/rsrc.rc`

**Purpose**
- Resource script for riched20 module cursor assets.

**Important symbols/config**
- Includes `res.h`.
- Declares `OCR_REVERSE CURSOR ocr_reverse.cur`.

**Dependencies**
- Build-time resource compiler; external `ocr_reverse.cur`.

**Integration role**
- Provides module cursor resource used by runtime UI behavior.

**Risks**
- Minimal; mostly packaging/resource-id correctness.

**Study notes**
- Confirm `res.h` id matches code paths requesting `OCR_REVERSE`.

---

## `sources/gaming/wine/dlls/riched20/rtf.h`

**Purpose**
- Central RTF parser/writer interface and token taxonomy definitions.

**Important symbols/config**
- Massive token enums/macros (`rtfClass/major/minor`, destinations, attrs, language ids).
- Core parser state: `RTF_Info` (token fields, callback tables, stream/editor/style state, output buffers, stack).
- Data models: `RTFFont`, `RTFColor`, `RTFStyle`, `RTFTable`, border/cell/table structs.
- API surface: `RTFInit`, `RTFRead`, `RTFGetToken`, callback setup, lookup helpers.

**Dependencies**
- Win32 headers + `richedit.h`.
- RichEdit internals via `ME_TextEditor`, `ME_Style`, `ME_InStream`, paragraph/table references.

**Integration role**
- Contract header tying tokenization/parsing logic to RichEdit document construction and formatting application.

**Risks**
- Integer/macro-heavy legacy design: easy to break compatibility when adding tokens.
- Fixed-size parser stack (`maxStack 32`) and static arrays can limit deeply nested content handling.
- Tight coupling of parser state and editor mutation increases bug impact radius.

**Study notes**
- Treat this as the schema; map each token class to handlers in parser implementation files.
- Focus on table and Unicode/codepage fields (`unicodeLength`, `codePage`) for correctness-sensitive paths.

---

## `sources/gaming/wine/dlls/riched20/run.c`

**Purpose**
- Core run-level editing/layout primitives: traversal, split/join, offsets, style application, coordinate mapping.

**Important symbols/config**
- Traversal/cursor movement: `cursor_next_run`, `run_next*`, `cursor_from_char_ofs`.
- Structural mutation: `run_split`, `run_join`, `run_insert`, `editor_propagate_char_ofs`.
- Run metadata classification: `ME_UpdateRunFlags` (`MERF_*` whitespace/splittable/hidden flags).
- Geometry conversions: `ME_CharFromPoint*`, `ME_PointFromChar*`, `ME_GetRunSizeCommon`.
- Format ops: `ME_SetCharFormat`, `ME_GetCharFormat`, selection/default char format helpers.

**Dependencies**
- Uniscribe for complex scripts (`ScriptXtoCP`, `ScriptCPtoX`).
- OLE sizing callback (`ME_GetOLEObjectSize`) for graphics runs.
- Style engine (`ME_ApplyStyle`, style refs), undo hooks.

**Integration role**
- Critical low-level engine for both editing semantics and visual hit-testing/layout width calculations.

**Risks**
- Cursor validity during split/join is easy to regress.
- Complex-script and visual/logical order paths are high-risk for RTL and surrogate-edge cases.
- Tab width and table-gap calculations are version-sensitive (`bEmulateVersion10`).
- Char-format consistency merging is partial by design; some attrs intentionally not compared.

**Study notes**
- Trace invariants with `ME_CheckCharOffsets()` after mutations.
- Test matrix should include: RTL, password masking, OLE runs, tabs-in-tables, zero-length selections.

---

## `sources/gaming/wine/dlls/riched20/string.c`

**Purpose**
- String container utilities and text conversion/word-break plumbing.

**Important symbols/config**
- `ME_String` lifecycle: const/owned creation, insert/append/split/delete.
- Word breaking: default `ME_WordBreakProc`, wrapper `ME_CallWordBreakProc`.
- Encoding conversion: `ME_ToUnicode` / `ME_EndToUnicode`.

**Dependencies**
- Editor-configured word-break callback (`pfnWordBreak`, version emulation flag).
- Win32 charset conversion APIs (`MultiByteToWideChar`, `WideCharToMultiByte`).

**Integration role**
- Shared utility layer used by editing, layout, and import paths.

**Risks**
- Uses asserts for bounds/ownership assumptions; production safety relies on caller discipline.
- Word-break compatibility branch for v1.0 emulation depends on ACP byte semantics; locale-sensitive behavior differences are expected.

**Study notes**
- Pay attention to ownership rules (`ME_MakeStringConst` has no owned buffer).
- Verify codepage conversion callers always pair `ME_ToUnicode` with `ME_EndToUnicode`.

---

## `sources/gaming/wine/dlls/riched20/style.c`

**Purpose**
- Character-style representation, conversion, deduplication, reference management, and font cache selection.

**Important symbols/config**
- Format converters: `cfany_to_cf2w`, `cf2w_to_cfany`.
- Style creation/reuse: `ME_MakeStyle`, `ME_ApplyStyle`, style list lookup by full `CHARFORMAT2W` equality.
- Font realization/cache: `ME_LogFontFromStyle`, `select_style`, `HFONT` cache aging/reuse.
- Refcount lifecycle: `ME_AddRefStyle`, `ME_ReleaseStyle`, `ME_DestroyStyle`.
- Default/temporary insert styles: `style_get_insert_style`, `ME_SaveTempStyle`, `ME_SetDefaultCharFormat`.

**Dependencies**
- GDI font APIs and text metrics.
- Script shaping cache cleanup (`ScriptFreeCache`).
- Editor-wide style list and wrap invalidation.

**Integration role**
- Canonical style subsystem used by run formatting and layout measurement.

**Risks**
- Structure-size/field-layout assumptions in converter functions are explicit and brittle.
- Font cache correctness depends on precise ref/age bookkeeping.
- Default-style mutation is special-case logic; mistakes can silently reformat large document portions.

**Study notes**
- When debugging formatting bugs, inspect both `dwMask` and `dwEffects` transitions in `ME_ApplyStyle`.
- Validate weight/bold and underline/underline-type coupling logic against native behavior.

