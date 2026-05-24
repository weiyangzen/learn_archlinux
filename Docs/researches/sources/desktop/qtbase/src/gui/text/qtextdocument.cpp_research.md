# Research: sources/desktop/qtbase/src/gui/text/qtextdocument.cpp

Source group: `group-014399-59e323c75894`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/text/qtextcursor.cpp`
- Purpose: Core implementation of `QTextCursor` editing/navigation behavior over `QTextDocument`, including movement, selection, insertion/deletion, format application, and table-aware cursor semantics.
- Important symbols/configuration: `QTextCursorPrivate` state (`position`, `anchor`, `adjusted_anchor`, `x`, `currentCharFormat`, `visualNavigation`, `keepPositionOnInsert`); `movePosition()` switch over `MoveOperation`; `adjustPosition()` for document mutations; table helpers (`complexSelectionTable()`, `selectedTableCells()`, `clearCells()`); feature gates `QT_NO_TEXTHTMLPARSER`, `QT_CONFIG(textmarkdownreader)`.
- Dependencies: Tight coupling to `QTextDocumentPrivate`, `QTextLayout/QTextLine`, `QTextEngine` word/cluster logic, `QTextTable/QTextFrame`, `QTextFormatCollection`, and undo command operations (`QTextUndoCommand::Operation`).
- Integration role: Acts as the public editing API bridge while delegating storage/layout/undo details to `QTextDocumentPrivate`; enforces cursor invariants and selection normalization before private document operations.
- Risks: Many boundary-sensitive paths (block ends, paragraph separators, merged table cells, RTL/logical-vs-visual movement); correctness depends on synchronized `anchor/adjusted_anchor`; emoji/backspace path depends on script analysis (`Script_Emoji`) and compile flags.
- Study notes: Trace `setPosition()` + `movePosition()` + `adjustCursor()` together; then table-specific flows (`KeepAnchor` + cell traversal) and deletion semantics (`remove()`, `deletePreviousChar()` cluster behavior).

## `sources/desktop/qtbase/src/gui/text/qtextcursor.h`
- Purpose: Public API declaration for cursor-based text editing/navigation and selection in rich text documents.
- Important symbols/configuration: `MoveMode`, `MoveOperation`, `SelectionType`; insertion APIs (text/block/list/table/frame/image/html/markdown), formatting APIs, undo block APIs, selection inspection APIs, comparators, and document/query helpers.
- Dependencies: Forward declarations for document model objects (`QTextDocument`, `QTextBlock`, `QTextTable`, etc.); uses `QSharedDataPointer<QTextCursorPrivate>` for implicit sharing.
- Integration role: Stable external contract used by widgets (`QTextEdit`/related) and direct document users; maps to private implementation in `qtextcursor.cpp`.
- Risks: API breadth means behavioral expectations are high; enum semantics and move/selection contracts must stay consistent with private implementation.
- Study notes: Keep header and cpp aligned for semantics around `KeepAnchor`, table navigation ops, and feature-gated methods (`insertHtml`, `insertMarkdown`).

## `sources/desktop/qtbase/src/gui/text/qtextcursor_p.h`
- Purpose: Private, non-ABI-stable internal cursor data structure and helper interface for Qt internals.
- Important symbols/configuration: `QTextCursorPrivate` methods (`adjustPosition`, `movePosition`, `remove`, format setters, `aboutToRemoveCell`), inline `setPosition()` assertion logic, bitfields (`visualNavigation`, `keepPositionOnInsert`, `changed`).
- Dependencies: Includes private document internals (`qtextdocument_p.h`, `qtextformat_p.h`) and object model (`qtextobject.h`).
- Integration role: Internal coordination point between cursor operations and document mutation/layout/undo plumbing; used by friend classes in public cursor/document APIs.
- Risks: Invariant-heavy state container; misuse of private API can desync cursor/document state; private header may change across Qt versions.
- Study notes: Treat as invariant map for cursor state; useful for understanding what mutations must reset cached format/X position.

## `sources/desktop/qtbase/src/gui/text/qtextdocument.cpp`
- Purpose: Main implementation of `QTextDocument` behavior: content lifecycle, layout management, undo/redo, find/search, resource loading, plain/rich text conversion, printing, and HTML/Markdown import/export integration.
- Important symbols/configuration: `Qt::mightBeRichText`, `Qt::convertFromPlainText`; document properties (`defaultTextOption`, `baseUrl`, `defaultCursorMoveStyle`, `layoutEnabled`, etc.); find overloads (string/regex); resource pipeline (`resource`, `loadResource`, providers, cache); optional subsystems via compile flags (`QT_NO_TEXTHTMLPARSER`, `QT_CONFIG(textmarkdownreader/writer)`, `QT_NO_PRINTER`); `QTextHtmlExporter`.
- Dependencies: Uses `QTextCursor` for mutation flows, `QTextDocumentPrivate` for storage/undo/layout internals, parser/importer/exporter classes, `QAbstractTextDocumentLayout`, printing and IO classes.
- Integration role: Central document runtime used by editing widgets and non-UI text processing; coordinates between high-level API and low-level private data/layout engines.
- Risks: Large, cross-cutting file with many feature gates and side effects; undo/layout coupling and resource loading path (including parent-invoked `loadResource`) can introduce subtle behavior differences across contexts/threads.
- Study notes: Follow core mutation paths (`setPlainText`, `setHtml`, undo/redo) and document-change notifications; separately trace resource resolution order and caching rules.

## `sources/desktop/qtbase/src/gui/text/qtextdocument.h`
- Purpose: Public `QTextDocument` interface exposing rich-text document model, properties, traversal, search, serialization, resources, layout control, and undo/redo.
- Important symbols/configuration: Q_PROPERTY surface (undo, modified, page/font/layout/text width, margins, base URL, etc.); enums (`MetaInformation`, `FindFlag`, `ResourceType`, `MarkdownFeature`, `Stacks`); signals for change tracking and editor integration.
- Dependencies: Core Qt object/property system (`QObject`, signals/slots), forward-declared text/layout classes, optional regex/markdown/html features via compile-time config.
- Integration role: Primary contract for both UI editors and programmatic document processing; provider for `QTextCursor` instances and object/frame traversal.
- Risks: Property and signal semantics must match cpp/private behavior; feature-gated API availability can differ per build.
- Study notes: Pair this with `qtextdocument.cpp` to map each property/signal to its mutation and notification behavior; note where behavior is explicitly “undefined” (e.g., block counts with tables/frames).

