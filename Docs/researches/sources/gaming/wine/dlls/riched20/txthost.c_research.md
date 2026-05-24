# Research: sources/gaming/wine/dlls/riched20/txthost.c

Source group: `group-019377-cad377256c3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/riched20/table.c`
- **Purpose:** Implements RichEdit table structure/edit behavior, with explicit split between v4.1-style table model (`diCell`, row start/end marker paragraphs) and legacy v1.0–3.0 tab-stop model.
- **Important symbols/config:**
  - `editor->bEmulateVersion10` is the core mode switch.
  - Row/cell flags: `MEPF_ROWSTART`, `MEPF_CELL`, `MEPF_ROWEND`; format effects like `PFE_TABLE`, `PFE_TABLEROWDELIMITER`.
  - Structural helpers: `table_row_start/end`, `table_row_first_cell`, `table_row_end_cell`, `cell_first_para`, `cell_end_para`.
  - Editing behaviors: `table_protect_partial_deletion()`, `table_append_row()`, `table_handle_tab()`.
- **Dependencies:** Heavy use of editor core primitives (`run_split`, `para_split`, cursor movement, run/para traversal, wrapping trigger `ME_WrapMarkedParagraphs`) plus table/cell DI traversal (`ME_FindItemFwd/Back`).
- **Integration role:** Sits on the mutation path for table navigation (Tab key), deletion safety, row insertion, and cursor validity; wrap/layout code assumes these invariants are preserved.
- **Risks:**
  - Complex branchy logic for partial deletions across row boundaries; easy source of off-by-one/corruption bugs.
  - Many assumptions enforced via `assert()` (row/cell delimiters existing); malformed structures can cascade.
  - Uses global cursor slots (`editor->pCursors[0/1]`) in helper flows, so reentrancy/concurrent assumptions are fragile.
- **Study notes:** Track invariants first: in v4.1 each row has hidden start/end paragraphs and cell delimiters; in legacy mode table boundaries are tabs/endpara only.

## `sources/gaming/wine/dlls/riched20/txthost.c`
- **Purpose:** Windowed `ITextHost2` implementation and RichEdit window procedure bridge (`RichEditWndProc_common`) between Win32 messages and `ITextServices`.
- **Important symbols/config:**
  - `struct host` stores HWNDs, text service pointer, option bits (`props`, `scrollbars`, `event_mask`), formatting rect state, password/background config.
  - `host_init_props()` maps window styles to `TXTBIT_*`.
  - Conversion/compat helpers: `get_lineA()`, `get_text_rangeA()`, ANSI/Unicode dispatch, Win9x `WM_GETTEXT` quirk.
  - Notification pipeline: `TxNotify`, `send_msg_filter()`, deferred release via `notify_level`/`defer_release`.
- **Dependencies:** Win32 API, IME (`imm.h`), COM `ITextHost2`/`ITextServices`, conversion helpers (`ME_ToUnicode`), `create_text_services()` from `txtsrv.c`.
- **Integration role:** Main control surface for applications; owns class registration, host lifecycle, message translation, paint/caret/scroll behavior, and parent notifications (`WM_NOTIFY`/`WM_COMMAND`).
- **Risks:**
  - Many `ITextHost2` methods are `E_NOTIMPL` stubs, potentially affecting advanced host scenarios.
  - Message/filter/release sequencing is subtle; deferred destruction bugs are plausible.
  - Behavior differs across emulate modes and ANSI/Unicode paths; compatibility regressions can be mode-specific.
- **Study notes:** Start from `RichEditWndProc_common()` switch: it defines almost all externally visible behavior and compatibility decisions.

## `sources/gaming/wine/dlls/riched20/txtsrv.c`
- **Purpose:** Implements `CreateTextServices` internals and `ITextServices` adapter around Wine’s editor core.
- **Important symbols/config:**
  - `struct text_services` COM aggregation pattern (`outer_unk`, `IUnknown_inner`, interface vtables).
  - `fnTextSrv_TxSendMessage()` delegates directly to `editor_handle_message()`.
  - Render/layout entry points: `TxDraw`, `TxGetNaturalSize`, `OnTxPropertyBitsChange`, `OnTxInPlaceActivate`.
  - `update_client_rect()` centralizes format rectangle updates plus selection-bar offset handling.
- **Dependencies:** editor core (`ME_MakeEditor`, wrap/paint functions), `ITextHost` callbacks, OLE helpers (`richole_release_children`, `OleFlushClipboard` indirectly through editor flows).
- **Integration role:** Core abstraction boundary between host/window code and internal document engine; translates property-bit changes into editor state and redraw/rewrap.
- **Risks:**
  - Several API methods are stubs (`E_NOTIMPL`), leaving feature gaps (hit testing, UI activation, drop target).
  - Layout correctness depends on timely `update_client_rect()`/rewrap triggers; missing property notifications can desync view.
  - Aggregation/lifetime issues can be subtle if outer unknown usage is incorrect.
- **Study notes:** For behavior tracing, pair `TxSendMessage` path with `txthost.c` message dispatch; for visual bugs, focus on `TxDraw` + `OnTxPropertyBitsChange`.

## `sources/gaming/wine/dlls/riched20/undo.c`
- **Purpose:** Undo/redo transaction engine for editor operations, including coalescing typed input and replaying structural/text edits.
- **Important symbols/config:**
  - Stacks: `undo_stack`, `redo_stack`; modes: `umAddToUndo`, `umAddToRedo`, `umAddBackToUndo`, `umIgnore`.
  - Transaction markers: `undo_end_transaction`, `undo_potential_end_transaction`.
  - Public control: `ME_CommitUndo`, `ME_CommitCoalescingUndo`, `ME_ContinueCoalescingTransaction`, `ME_Undo`, `ME_Redo`.
  - Replay core: `ME_PlayUndoItem()` handles insert/delete run, para split/join, char/para format changes.
- **Dependencies:** editor mutation APIs (`run_insert`, `ME_InternalDeleteText`, `para_split/join`, formatting ops), table cursor fixup (`table_move_from_row_start`).
- **Integration role:** Ensures user operations are reversible and grouped meaningfully; tightly coupled with text/table structural invariants.
- **Risks:**
  - Memory ownership per undo type is manual; mistakes can leak or corrupt.
  - Correctness depends on strict transaction marker discipline.
  - Table-aware split undo path is delicate (`MEPF_ROWSTART` fixup, cell border restoration).
- **Study notes:** Understand mode transitions first, then transaction boundary markers, then replay behavior per undo item type.

## `sources/gaming/wine/dlls/riched20/wrap.c`
- **Purpose:** Paragraph layout/wrapping engine, including bidi shaping, run splitting, row creation, and table-cell-aware geometry updates.
- **Important symbols/config:**
  - `ME_WrapContext` tracks margins, available width, row state, overflow/backtracking state.
  - Complex script path: `itemize_para()` + `shape_run()`/`shape_para()` using Uniscribe (`ScriptItemize/Shape/Place/Layout`).
  - Wrap pipeline: `ME_PrepareParagraphForWrapping` → `ME_WrapTextParagraph` → `adjust_para_y` → invalidation.
  - Table/layout coupling via `table_row_*`, `para_cell()`, cell border offsets/heights.
- **Dependencies:** editor display item/run model, Uniscribe, table helpers, host invalidation (`ITextHost_TxInvalidateRect`), zoom/twips conversions.
- **Integration role:** Produces visual rows and positions used by drawing, hit-testing, scroll metrics, and resize notifications.
- **Risks:**
  - High algorithmic complexity (overflow backtracking, split points, bidi reordering) makes regressions easy.
  - Table row height synchronization and border offsets are fragile inter-paragraph calculations.
  - Some known limitations called out in comments (objects/images/tabs behavior gaps).
- **Study notes:** For debugging, inspect row boundaries and `pt` propagation first; many downstream issues are coordinate drift from wrap stage.

## `sources/gaming/wine/dlls/riched20/writer.c`
- **Purpose:** Streams document content out as RTF or plain text (`EM_STREAMOUT` backend), including tables, paragraph/char formatting, numbering, and embedded graphics.
- **Important symbols/config:**
  - `ME_OutStream` buffering/state (`buffer`, codepage/font/color tables, current fmt, table nesting level).
  - Core output paths: `ME_StreamOutRTF()`, `ME_StreamOutText()`, `ME_StreamOutRange()`, `ME_StreamOut()`.
  - RTF emitters: header/font+color tables, paragraph props (`stream_out_para_props`), char props (`ME_StreamOutRTFCharProps`), text escaping/encoding.
  - Table serialization handles both v4.1 nested tables and v1.0–3.0 tab-based rows.
- **Dependencies:** editor run/paragraph traversal, codepage conversion APIs, OLE data extraction for EMF picture output, table helpers (`table_row_*`, `para_cell`).
- **Integration role:** Persistence/export boundary for RichEdit content; must mirror internal model accurately in external RTF/TEXT representations.
- **Risks:**
  - String assembly via repeated `sprintf`/`strcat` into fixed buffers can be brittle under large property payloads.
  - Encoding behavior varies by mode/codepage; edge cases with unknown mappings and symbol codepages.
  - Likely bug: `find_color_in_colortbl()` returns `i < stream->nFontTblLen` (font length) instead of color-table length, which can misreport color lookup success.
- **Study notes:** Verify table and newline emission first when comparing with native RichEdit; those branches diverge by emulate mode and are compatibility-critical.

