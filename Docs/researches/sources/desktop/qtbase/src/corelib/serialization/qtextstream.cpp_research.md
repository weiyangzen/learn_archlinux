# Research: sources/desktop/qtbase/src/corelib/serialization/qtextstream.cpp

Source group: `group-014239-595f370c047d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/corelib/serialization/qtextstream.cpp`

- **Purpose**
  - Implements `QTextStream` read/write behavior over `QIODevice`, `QString`, `QByteArray`, and `FILE*`.
  - Handles text decoding/encoding (`QStringDecoder`/`QStringEncoder`), locale-aware numeric parsing/formatting, buffering, tokenization, and manipulators.

- **Important symbols/configuration**
  - `QTEXTSTREAM_BUFFERSIZE` (16 KiB): core read/write buffer threshold.
  - `QTextStreamPrivate::{fillReadBuffer, flushWriteBuffer, scan, getNumber, getReal}`: core parser/IO machinery.
  - Formatting state in `QTextStreamPrivate::Params`: base, precision, field width, alignment, pad char, number flags.
  - `autoDetectUnicode`, `setEncoding()`, `setGenerateByteOrderMark()`: codec/BOM behavior.
  - Macros `IMPLEMENT_STREAM_RIGHT_INT_OPERATOR` / `...REAL...`: shared extraction logic and status handling.

- **Dependencies**
  - QtCore IO and text stack: `QIODevice`, `QFile`, `QBuffer`, `QLocale`, `QStringConverter`.
  - Numeric helpers: `qnumeric`, `qnumeric_p`, `QtMiscUtils` (`fromHex`, octal checks).

- **Integration role**
  - Primary text serialization API in QtCore; used broadly for file/console/network text and formatting.
  - Bridges low-level byte devices with Unicode/locale-aware token streams and iostream-like manipulators.

- **Risks**
  - Security-sensitive parser path (`Qt-Security score: critical`).
  - `operator>>(char *c)` is explicitly unsafe (caller-managed buffer size).
  - Buffer/position complexity (`pos()`, `seek()`, converter state restore) is error-prone for edge cases.
  - Known hack: `memcpy` of `QStringDecoder` state (`saveConverterState`/`restore...`), fragile if decoder internals change.
  - Mixed device direct reads + stream reads can desynchronize state (documented footgun).

- **Study notes**
  - Read this in layers: buffering/token scan → number/real parsing FSM → formatting/output → codec switching/BOM.
  - Cross-check with manipulator behavior (`Qt::hex`, `Qt::endl`, etc.) to understand persistent vs one-shot settings.
  - Pay attention to locale special-casing (`QLocale::c()` grouping/back-compat branches).

---

### FILE: `sources/desktop/qtbase/src/corelib/serialization/qtextstream.h`

- **Purpose**
  - Public API declaration for `QTextStream`: constructors, extraction/insertion operators, formatting controls, encoding/locale controls, status, and manipulators.

- **Important symbols/configuration**
  - Enums: `RealNumberNotation`, `FieldAlignment`, `Status`, `NumberFlag`.
  - `NumberFlags` (`Q_DECLARE_FLAGS`) and stream-safe `explicit operator bool()`.
  - Manipulator framework: `QTextStreamFunction`, `QTextStreamManipulator`, `qSetFieldWidth`, `qSetPadChar`, `qSetRealNumberPrecision`.
  - `QT_NO_INHERITABLE_TEXT_STREAM` / `QT_TEXT_STREAM_FINAL` compatibility gate.

- **Dependencies**
  - `QIODeviceBase`, `QChar`, `QStringConverter` base types; forward declarations for `QIODevice`, `QLocale`, `QString`.

- **Integration role**
  - Stable API contract consumed across Qt apps/libraries; implementation hidden in `QTextStreamPrivate`.

- **Risks**
  - Header itself is low risk (`header-decls-only`), but exposes unsafe API (`operator>>(char *c)`) and many stateful knobs that can be misused.

- **Study notes**
  - Use this as the API map; behavior details live in `qtextstream.cpp` and `qtextstream_p.h`.

---

### FILE: `sources/desktop/qtbase/src/corelib/serialization/qtextstream_p.h`

- **Purpose**
  - Private implementation declaration for `QTextStreamPrivate`; not public API, subject to change.

- **Important symbols/configuration**
  - `Params` state object for formatting controls.
  - Core buffers/state: `readBuffer`, `writeBuffer`, offsets, converter state snapshots.
  - Token/parse helpers: `scan`, `getNumber`, `getReal`, `getChar/ungetChar`, `putNumber`.
  - Device lifecycle flags: `deleteDevice`, `autoDetectUnicode`, `generateBOM`, `hasWrittenData`.

- **Dependencies**
  - Internal/private Qt headers (`qglobal_p.h`) + `qstringconverter`, `qiodevice`, `qlocale`, and public `qtextstream.h`.

- **Integration role**
  - Central state carrier behind all `QTextStream` operations; encapsulates buffering, codec, parsing, and formatting internals.

- **Risks**
  - Private ABI and implementation coupling; direct use outside Qt internals is brittle.
  - Complex mutable state means subtle bugs are likely when changing buffer/decoder/seek logic.

- **Study notes**
  - Pair this with `.cpp` to map each field to lifecycle transitions (`reset`, `setDevice`, `seek`, `pos`).

---

### FILE: `sources/desktop/qtbase/src/corelib/serialization/qxmlstream.cpp`

- **Purpose**
  - Implements XML streaming reader/writer stack:
    - `QXmlStreamReader` (forward-only XML 1.0 pull parser),
    - `QXmlStreamWriter` (UTF-8 XML writer),
    - related attribute/namespace/entity helper classes.

- **Important symbols/configuration**
  - Reader tokens/errors (`TokenType`, `Error`), context validation (`Prolog` vs `Body` via `checkToken()`).
  - Incremental parsing support (`addData`, `readNext`, `PrematureEndOfDocumentError` recovery).
  - Decoder logic in `getChar_helper()`: BOM/encoding detection and chunk decoding.
  - Entity/DTD handling: predefined entities, undeclared resolver hook, entity expansion limit (`setEntityExpansionLimit`).
  - Writer error model (`QXmlStreamWriter::Error`, `stopWritingOnError`), escaping in `writeEscaped`, namespace management (`findNamespace`, `writeNamespaceDeclaration`).
  - Newer utility behavior includes raw element content extraction (`readRawInnerData`).

- **Dependencies**
  - Internal parser machinery (`qxmlstream_p.h`, `qxmlstreamparser_p.h`, `qxmlutils_p.h`).
  - Qt string/codec/tooling internals (`qstringconverter_p.h`, iterators, tools, offset string arrays).
  - IO backends (`QIODevice`, `QBuffer`, `QFile`).

- **Integration role**
  - Core Qt XML serialization/parsing facility used where DOM is too heavy; supports streaming, low-memory parsing, and token-by-token transforms (`writeCurrentToken`).

- **Risks**
  - Security-critical parser (`Qt-Security score: critical`): malformed XML, encoding confusion, entity abuse, namespace edge cases.
  - Large state machine and manual scanning code increase regression risk.
  - Writer can continue after non-IO errors unless `stopWritingOnError` is enabled; can yield partially malformed output.
  - Parser intentionally XML 1.0-only; consumers may mis-handle 1.1 documents if assumptions are wrong.

- **Study notes**
  - Separate study into: input decoding path, lexical scanners (`fastScan*`), grammar/parser state handling, token validation, and writer escaping/namespace emission.
  - For security review, focus on entity expansion boundaries, invalid character rejection, and decoder fallback paths.

