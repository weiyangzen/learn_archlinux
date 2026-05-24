# Research: sources/desktop/qtbase/src/corelib/serialization/qxmlstreamgrammar_p.h

Source group: `group-014240-278a45ff7e93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/serialization/qxmlstream.g`
- **Purpose:** Source-of-truth LALR grammar and semantic actions for `QXmlStreamReaderPrivate::parse()`. It defines XML tokenization, productions (prolog/content/DTD/entities), and per-rule parser behavior.
- **Important symbols/config:**
  - `%parser QXmlStreamGrammar`, `%impl qxmlstreamparser_p.h`, `%expect 4` (known grammar conflicts).
  - Token set includes XML syntax, DTD keywords, entity flow tokens (`PARSE_ENTITY`, `ENTITY_DONE`, `UNRESOLVED_ENTITY`), and error token (`XML_ERROR`).
  - Core actions: `setType(...)`, `resume(rule)` for incremental/incomplete input, entity expansion/reference handling, namespace and attribute normalization logic.
- **Dependencies:** Generated code includes `qxmlstream.h`, `qxmlstream_p.h`, `qxmlutils_p.h`, `qstringconverter.h`; relies on qlalr-generated tables (`QXmlStreamGrammar`).
- **Integration role:** Drives all `QXmlStreamReader` token production (`StartElement`, `Characters`, `DTD`, etc.) and enforces well-formedness rules.
- **Risks:** Security-critical parser surface; entity expansion/recursive references are attack vectors (mitigated by `entityExpansionLimit` and self-reference checks). Grammar/action drift can cause subtle correctness bugs.
- **Study notes:** Modify this file, not generated artifacts; regenerate with `qlalr --no-debug --no-lines --qt qxmlstream.g`.

## `sources/desktop/qtbase/src/corelib/serialization/qxmlstream.h`
- **Purpose:** Public API for Qt XML streaming reader/writer and related value types.
- **Important symbols/config:**
  - `QXmlStreamReader` token model (`TokenType`), errors, `readNext()`, namespace processing, DTD/entity exposure, entity expansion limit.
  - `QXmlStreamWriter` output API, formatting controls, error reporting.
  - Value objects: `QXmlStreamAttribute`, namespace/notation/entity declaration classes; resolver hook `QXmlStreamEntityResolver`.
  - Feature gates: `QT_CONFIG(xmlstream)`, `QT_CONFIG(xmlstreamreader)`, `QT_CONFIG(xmlstreamwriter)`.
- **Dependencies:** `QIODevice`, `QString`/`QStringView`/`QAnyStringView`, `QList`, private shared-string helper (`QtPrivate::QXmlString`).
- **Integration role:** Stable façade over private parser/writer implementations (`QXmlStreamReaderPrivate`, `QXmlStreamWriterPrivate`).
- **Risks:** API compatibility and overload migration (`QAnyStringView` vs removed legacy overloads); misuse of token loop can miss errors/end conditions.
- **Study notes:** Reader consumers should centralize on `readNext()` + `tokenType()` checks and inspect `hasError()/errorString()` consistently.

## `sources/desktop/qtbase/src/corelib/serialization/qxmlstream_p.h`
- **Purpose:** Internal implementation contract for XML reader state, stacks, buffers, scanner helpers, and parser integration.
- **Important symbols/config:**
  - `XmlStringRef` (view-like reference into backing `QString`), `QXmlStreamSimpleStack<T>` (manual stack container).
  - `QXmlStreamPrivateTagStack` for tag/namespace scope tracking.
  - `QXmlStreamReaderPrivate` state: buffers/decoder, token state, entity tables, DTD/notation/entity declarations, flags controlling parsing behavior.
  - Security-relevant logic: `referenceEntity(...)`, `entityExpansionLimit`, `entitiesMustBeDeclared()`.
- **Dependencies:** `qxmlstreamgrammar_p.h`, `qxmlstream.h`, `qstringconverter`, `QHash`, `QCoreApplication`.
- **Integration role:** Core glue between generated parser (`qxmlstreamparser_p.h`) and public API object behavior.
- **Risks:** Lifetime-sensitive `QStringView` hash keys, manual memory/realloc in custom stack, high flag complexity leading to edge-case regressions.
- **Study notes:** Track data ownership (`textBuffer`, tag string storage, entity hashes) before changing parser actions.

## `sources/desktop/qtbase/src/corelib/serialization/qxmlstreamgrammar.cpp`
- **Purpose:** Auto-generated parse tables (`lhs/rhs/action/goto/spell`) from `qxmlstream.g`.
- **Important symbols/config:** `RULE_COUNT=270`, `STATE_COUNT=427`, `TERMINAL_COUNT=57`; large static arrays defining automaton behavior.
- **Dependencies:** `qxmlstreamgrammar_p.h`.
- **Integration role:** Runtime transition data consumed by `t_action()`/`nt_action()` in parser loop.
- **Risks:** Hand edits are unsafe and non-persistent; any generation mismatch can break parser determinism.
- **Study notes:** Treat as compiled grammar artifact; debug by mapping rule numbers back to `.g`.

## `sources/desktop/qtbase/src/corelib/serialization/qxmlstreamgrammar_p.h`
- **Purpose:** Generated grammar interface and constants used by parser implementation.
- **Important symbols/config:** Token enum IDs, parser constants (`ACCEPT_STATE`, table offsets), inline transition helpers `t_action()` and `nt_action()`.
- **Dependencies:** `QtCore/qglobal.h`.
- **Integration role:** Base class for `QXmlStreamReaderPrivate`; links parser code to table data.
- **Risks:** Token ID/table offset inconsistency with generated `.cpp` or parser code would be catastrophic.
- **Study notes:** Useful for decoding parser traces and rule/token numeric references in generated code.

## `sources/desktop/qtbase/src/corelib/serialization/qxmlstreamparser_p.h`
- **Purpose:** Auto-generated `QXmlStreamReaderPrivate::parse()` implementation emitted from `qxmlstream.g`.
- **Important symbols/config:**
  - Main shift/reduce loop, tokenization from `getChar()`, acceptance/reset behavior.
  - Per-rule `case` actions implement XML semantics (entities, DTD, attributes, namespaces, PI/comment/CDATA handling).
  - Incremental parsing support via `resumeReduction` and `resume(rule)`.
- **Dependencies:** `qxmlstream.h`, `qxmlstream_p.h`, `qxmlutils_p.h`, `qstringconverter.h`, grammar tables.
- **Integration role:** Executable parser engine used by `QXmlStreamReader`.
- **Risks:** Generated and dense; manual edits will be lost and are error-prone. Security-critical due to untrusted XML input handling.
- **Study notes:** If behavior changes are needed, patch `.g` and regenerate; compare rule numbers between generated file and grammar source.

## `sources/desktop/qtbase/src/corelib/serialization/qxmlutils.cpp`
- **Purpose:** XML character-class and identifier validation helpers used by parser and other XML code.
- **Important symbols/config:**
  - Range-table based validators (`isBaseChar`, `isIdeographic`, `isCombiningChar`, `isDigit`, `isExtender`).
  - Public checks: `isEncName`, `isChar`, `isNameChar`, `isPublicID`, `isNCName`.
  - `rangeContains(...)` binary-search helper with fast-path checks.
- **Dependencies:** `qxmlutils_p.h`, `qstring.h`, `private/qtools_p.h` (`QtMiscUtils` ASCII helpers).
- **Integration role:** Enforces XML spec character/name constraints used during parse validation.
- **Risks:** Spec-version coupling (tables/comments reference XML 1.0 4th edition); incorrect ranges can accept invalid names or reject valid ones.
- **Study notes:** Changes here affect parser acceptance rules globally; add targeted tests for name/public-id edge cases.

## `sources/desktop/qtbase/src/corelib/serialization/qxmlutils_p.h`
- **Purpose:** Private declaration header for `QXmlUtils`.
- **Important symbols/config:** Static validator API declarations plus internal helper declarations (`rangeContains`, char-class checks).
- **Dependencies:** `qglobal_p.h`, `qstring.h`.
- **Integration role:** Shared private utility contract for XML-related modules (`qxmlstream`, others noted in warning comment).
- **Risks:** Private header may change across Qt versions; not stable for external consumers.
- **Study notes:** Keep declarations tightly aligned with `qxmlutils.cpp`; this file is low logic, high coupling to implementation signatures.

