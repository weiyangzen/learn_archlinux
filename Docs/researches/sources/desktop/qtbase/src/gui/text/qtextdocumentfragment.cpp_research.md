# Research: sources/desktop/qtbase/src/gui/text/qtextdocumentfragment.cpp

Source group: `group-014400-e39695a82116`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/text/qtextdocument_p.cpp`

- **Purpose**
  - Core implementation of `QTextDocumentPrivate`: piece-table text storage, block/frame topology, cursor adjustment, undo/redo, format/object mutation, and change notification pipeline.
  - Encodes document structure using sentinel chars (`U+2029`, `QTextBeginningOfFrame`, `QTextEndOfFrame`).

- **Important symbols / configuration**
  - `QTextUndoCommand::tryMerge()` coalesces adjacent inserts/deletes for better undo granularity.
  - Structural ops: `insert_string`, `insert_block`, `remove_string`, `remove_block`, `move`, `split`, `unite`.
  - Edit lifecycle: `beginEditBlock()` / `endEditBlock()` / `finishEdit()`.
  - Change tracking: `adjustDocumentChangesAndCursors()`, `documentChange()`, `contentsChange` + layout `documentChanged`.
  - Frame maintenance: `scan_frames()`, `frameAt()`, `insertFrame()`, `removeFrame()`.
  - Memory compaction when undo disabled: `compressPieceTable()`.
  - Block cap enforcement: `ensureMaximumBlockCount()`.
  - Macros: `QT_INIT_TEXTUNDOCOMMAND` (DIAB workaround), `PMDEBUG`.

- **Dependencies**
  - Private Qt internals: `qfragmentmap_p`, `qtextformat_p`, `qtextcursor_p`, `qtextdocumentlayout_p`, `qtextobject_p`.
  - Public-facing types used internally: `QTextBlock`, `QTextFrame`, `QTextTable`, `QTextLayout`, `QTextOption`.

- **Integration role**
  - Serves as the mutation engine used by `QTextCursor`, HTML/Markdown importers, and higher-level document APIs.
  - Bridges model and layout: keeps one layout instance and emits coherent incremental change signals.

- **Risks / sharp edges**
  - Many invariants (`blocks.length() == fragments.length()`, separator placement, frame nesting) rely on assertions; subtle corruption risk if violated in non-debug builds.
  - Undo command toggling/mutation in `undoRedo()` is complex; regression-prone around grouped edits and block revisions (`TODO` markers for revision handling).
  - `scan_frames()` rebuild is full-pass and marked “optimize”; potential performance hotspot on large docs.
  - `compressPieceTable()` only when undo disabled; memory growth can persist under long undo-enabled sessions.

- **Study notes**
  - Read in order: structure comment → insert/remove primitives → undo/redo → `finishEdit()` signaling path → frame rebuild.
  - Track how `revision`, `modifiedState`, and `undoState` interact for “dirty” semantics.

---

## `sources/desktop/qtbase/src/gui/text/qtextdocument_p.h`

- **Purpose**
  - Private declaration of `QTextDocumentPrivate`, internal fragment/block record types, undo command wire format, and HTML exporter helper class.

- **Important symbols / configuration**
  - Sentinels: `QTextBeginningOfFrame` (`0xFDD0`), `QTextEndOfFrame` (`0xFDD1`).
  - Data nodes:
    - `QTextFragmentData` (`stringPosition`, `format`).
    - `QTextBlockData` (`format`, `layout`, `userData`, `userState`, `revision`, `hidden`).
  - Undo payload: `QTextUndoCommand` union (`blockFormat` / `length` / `custom` / `objectIndex`), command enum + merge support.
  - Feature/config fields: `layoutEnabled`, `maximumBlockCount`, `defaultTextOption`, CSS parser gated by `QT_NO_CSSPARSER`.

- **Dependencies**
  - Core/private infra: `QObjectPrivate`, `QFragmentMap`, `QTextFormatCollection`, optional `QCss::StyleSheet`.
  - Connected with cursor/layout/object/frame/table subsystems.

- **Integration role**
  - Central private contract used by text editing, fragment import/export, and object/layout management code across QtGui text stack.

- **Risks / sharp edges**
  - Private header explicitly unstable (“not part of Qt API”); downstream patching against it is brittle.
  - Bitfields + union in undo struct require careful initialization/order assumptions across compilers/ABIs.
  - Raw-pointer ownership (`layout`, `userData`, object map) demands strict lifecycle discipline.

- **Study notes**
  - Map public document behaviors to private methods here before diving into callsites.
  - Keep a quick reference of state fields (`editBlock`, `docChange*`, `undoState`, `modifiedState`) while reading `.cpp`.

---

## `sources/desktop/qtbase/src/gui/text/qtextdocumentfragment.cpp`

- **Purpose**
  - Implements `QTextDocumentFragment` construction, serialization (`toPlainText`, `toRawText`, `toHtml`, `toMarkdown`) and parsing/import paths (`fromPlainText`, `fromHtml`, `fromMarkdown`).
  - Provides copy/import machinery (`QTextCopyHelper`, `QTextHtmlImporter`) to preserve formatting, objects, lists, tables, and spans.

- **Important symbols / configuration**
  - `QTextCopyHelper::convertFormatIndex()` remaps format/object indices between source and destination docs.
  - `appendFragment(s)` preserves block separators and handles list/table boundary behavior.
  - HTML import pipeline:
    - `import()`, `processSpecialNodes()`, `processBlockNode()`, `appendNodeText()`, `closeTag()`, `scanTable()`.
    - Whitespace state machine (`RemoveWhiteSpace`, `CollapseWhiteSpace`, `PreserveWhiteSpace`).
  - Compile-time feature gates:
    - `QT_NO_TEXTHTMLPARSER`
    - `QT_CONFIG(textmarkdownreader)`
    - `QT_CONFIG(textmarkdownwriter)`

- **Dependencies**
  - Depends heavily on `QTextDocumentPrivate` mutation APIs, `QTextCursor`, `QTextTable`, `QTextList`, parser/importer internals (`qtexthtmlparser_p`, markdown importer/writer privates).

- **Integration role**
  - Primary bridge between external rich text representations (HTML/Markdown/plain) and internal piece-table model.
  - Also powers clipboard/selection copy semantics via fragment extraction and reinsertion.

- **Risks / sharp edges**
  - HTML handling includes compatibility/broken-markup paths; behavior can be surprising across malformed inputs.
  - Table row/col-span reconstruction logic is intricate; easy regression area.
  - Whitespace and block-merging rules are nuanced and mode-dependent (`ImportToFragment` vs `ImportToDocument`).
  - Resource loading for HTML references is delegated; security/policy behavior lives outside this file.

- **Study notes**
  - Follow a single HTML example through `import()` loop stages (close tags → special node handling → block/text insertion).
  - Compare simple selection copy vs complex table selection path in `QTextCopyHelper::copy()`.

---

## `sources/desktop/qtbase/src/gui/text/qtextdocumentfragment.h`

- **Purpose**
  - Public API surface for `QTextDocumentFragment`: lightweight value-type wrapper for formatted text fragments.

- **Important symbols / configuration**
  - Constructors from document or cursor selection; copy/assign semantics.
  - Output methods: `toPlainText`, `toRawText`, optional `toHtml`, optional `toMarkdown`.
  - Factory methods: `fromPlainText`, optional `fromHtml`, optional `fromMarkdown`.
  - Feature macros gate HTML/Markdown APIs.

- **Dependencies**
  - Public QtGui/Core types only (`QTextDocument`, `QString`), with private impl pointer (`QTextDocumentFragmentPrivate`).

- **Integration role**
  - User-facing entry point consumed by editors, clipboard-like flows, and document serialization features.

- **Risks / sharp edges**
  - API shape changes with build config macros; callers must guard optional methods.
  - Semantics depend on private importer/exporter behavior (not obvious from header alone).

- **Study notes**
  - Treat as façade; real behavior is in `qtextdocumentfragment.cpp` + private helpers.

---

## `sources/desktop/qtbase/src/gui/text/qtextdocumentfragment_p.h`

- **Purpose**
  - Private internals for fragment copy/import: declares `QTextCopyHelper`, `QTextDocumentFragmentPrivate`, and `QTextHtmlImporter`.

- **Important symbols / configuration**
  - `QTextCopyHelper` fields: source/destination private docs, format collection, object index remap, insertion cursor position.
  - `QTextDocumentFragmentPrivate`: refcounted wrapper owning internal `QTextDocument`, plus `importedFromPlainText` flag.
  - `QTextHtmlImporter` internals:
    - `ImportMode` enum.
    - Table/list tracking structs (`Table`, `TableCellIterator`, `List`, `RowColSpanInfo`).
    - parser traversal state (`currentNode`, `compressNextWhitespace`, `hasBlock`, `forceBlockMerging`).
  - `Q_DECLARE_TYPEINFO` tuning for relocatable/primitive optimization.

- **Dependencies**
  - Private parser and document internals (`qtexthtmlparser_p.h`, `qtextdocument_p.h`) plus table/cursor classes.

- **Integration role**
  - Declares the hidden machinery that powers public fragment copy and HTML import while preserving document model invariants.

- **Risks / sharp edges**
  - Private ABI and implementation-detail structs are volatile across Qt versions.
  - Multiple mutable parser/import states increase maintenance complexity and bug surface.

- **Study notes**
  - Keep this header open while reading `qtextdocumentfragment.cpp`; it is the state map for importer logic.

