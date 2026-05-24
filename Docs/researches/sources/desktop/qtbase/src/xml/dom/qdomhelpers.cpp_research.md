# Research: sources/desktop/qtbase/src/xml/dom/qdomhelpers.cpp

Source group: `group-014876-8c724cec1a98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/xml/dom/qdomhelpers.cpp`

**Purpose**
- Implements internal DOM parsing pipeline for Qt XML DOM (`QT_CONFIG(dom)`): `QDomParser` drives token consumption from `QXmlStreamReader`, and `QDomBuilder` mutates `QDomDocumentPrivate` tree nodes.
- Converts stream events (prolog, DTD, elements, text, PI, comments, entities/notations) into `QDom*Private` nodes with source location metadata (line/column).

**Important symbols / configuration**
- `QDomBuilder`:
  - Core mutators: `startElement`, `endElement`, `characters`, `comment`, `processingInstruction`, `skippedEntity`, DTD/entity/notation declaration handlers.
  - Error propagation: `fatalError()` stores `QDomDocument::ParseResult` (`errorMessage`, `errorLine`, `errorColumn`).
  - Parse options impact behavior:
    - `UseNamespaceProcessing`: chooses `createElementNS`/`setAttributeNS` vs non-NS versions.
    - `PreserveSpacingOnlyNodes`: controls whitespace text node retention (checked in parser).
  - `dtdInternalSubset()` extracts internal subset text from DTD declaration string.
- `QDomParser`:
  - `parse()` = `parseProlog()` + `parseBody()`.
  - `parseProlog()` handles XML declaration PI synthesis, DTD uniqueness, comment/PI before root.
  - `parseBody()` enforces start/end tag balance using `std::stack<QString> tagStack`; handles token classes and rejects unexpected tokens.
  - `parseMarkupDecl()` imports external entity declarations + notations from reader declaration lists.

**Dependencies**
- Internal/private Qt XML/DOM internals: `qdom_p.h`, `qxmlstream.h`, `private/qxmlstream_p.h`, `qdomhelpers_p.h`.
- Uses `QDomDocumentPrivate`, `QDomNodePrivate`, `QDomEntityPrivate`, `QDomNotationPrivate`, `QDomElementPrivate`.
- Relies on `QXmlStreamReader` token model and declaration APIs (`entityDeclarations()`, `notationDeclarations()`).

**Integration role**
- Acts as adapter layer between streaming parser and in-memory DOM internals used by `qdom.cpp`/`qxml.cpp` paths.
- Central place where parse options are applied and where parser diagnostics are normalized into `ParseResult`.

**Risks / edge cases**
- DTD internal subset extraction is string-index based (`indexOf`/`lastIndexOf`); malformed/unexpected DTD text shape could produce empty/partial subset.
- `parseBody()` treats any unhandled token as fatal `"Unexpected token"`; behavior is strict and may reject token patterns not explicitly accounted for.
- Entity handling has subtle ownership/refcount logic (`ref.deref()` before `appendChild`) and could be fragile if internals change.
- `characters()` forbids text directly under document node; correctness depends on parser state progression (prolog/body separation).

**Study notes**
- Track how `QDomDocument::ParseOptions` bits are set by public API and flow into this file.
- Cross-read with `QXmlStreamReader` token guarantees to understand which tokens can appear in prolog/body.
- Verify how `ParseResult` is surfaced to callers in `qdom.cpp` for user-visible error behavior.

---

### FILE: `sources/desktop/qtbase/src/xml/dom/qdomhelpers_p.h`

**Purpose**
- Private internal declarations for helper classes bridging XML stream parsing and DOM tree construction.
- Explicitly non-public API (warning block): intended for internal `qxml.cpp` / `qdom.cpp` cooperation.

**Important symbols / configuration**
- `QDomBuilder` declaration:
  - Event-style methods mirroring parser callbacks (elements, text, PI, DTD, entities, notations, comments).
  - `result()` exposes accumulated `QDomDocument::ParseResult`.
  - `preserveSpacingOnlyNodes()` checks `QDomDocument::ParseOption::PreserveSpacingOnlyNodes`.
  - Private state includes document/node pointers, reader pointer, active `entityName`, parse options.
- `QDomParser` declaration:
  - Orchestrator methods: `parse`, `parseProlog`, `parseBody`, `parseMarkupDecl`.
  - Holds `QXmlStreamReader*` and owned `QDomBuilder`.
  - `Q_DECLARE_TR_FUNCTIONS(QDomParser)` enables localized error strings in implementation.
- Build/config gating:
  - `QT_REQUIRE_CONFIG(dom)` ensures DOM feature availability.

**Dependencies**
- Public Qt headers: `<qcoreapplication.h>`, `<qdom.h>`.
- Private Qt infrastructure: `<private/qglobal_p.h>`.
- Forward declarations reduce compile coupling to DOM/XML internals.

**Integration role**
- Defines the internal contract used by implementation file and upstream DOM parsing call sites.
- Encapsulates parse state/error collection so higher-level DOM APIs can delegate parsing without exposing internals.

**Risks / maintenance notes**
- Private header volatility: signatures/types may change across Qt versions; downstream internal users must stay in lockstep.
- Raw pointer members (`doc`, `node`, `reader`) imply lifetime coupling; callers must ensure objects outlive parser/builder.

**Study notes**
- Use this header as the map of parse lifecycle responsibilities; then inspect `qdomhelpers.cpp` for behavioral details and `qdom.cpp` for call entrypoints/error propagation.

