# Research: sources/desktop/qtbase/src/xml/dom/qdom_p.h

Source group: `group-014875-9726e5d99f71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/xml/dom/qdom.cpp`

- **Purpose:** Core implementation of QtXml DOM (`QDom*`) behavior: node creation, tree mutation, traversal, parsing hookup, and XML serialization.
- **Important symbols/config:**
  - `QDomImplementationPrivate::invalidDataPolicy` controls invalid input handling globally (`AcceptInvalidChars`, `DropInvalidChars`, `ReturnNullNode`).
  - Sanitizers: `fixedXmlName`, `fixedCharData`, `fixedComment`, `fixedCDataSection`, `fixedPIData`, `fixedPubidLiteral`, `fixedSystemLiteral`.
  - Structural internals: `QDomNodePrivate` (linked tree with refcount), `QDomNodeListPrivate` (live list cache + timestamp), `QDomNamedNodeMapPrivate` (attribute/entity maps), `QDomDocumentPrivate` (factory + parser entry).
  - Serialization helpers: `encodeText`, `encodeEntity`, `saveSubTree`, per-node `save()/afterSave()`.
  - Parse path: `QDomDocument::setContent(...)` funnels into `QDomDocumentPrivate::setContent(QXmlStreamReader*, ParseOptions)` via `QDomParser`.
- **Dependencies:** QtCore containers/strings/atomic/shared data; `QXmlUtils`; `QXmlStreamReader`; optional `QRegularExpression`; private helpers like `qdomhelpers_p.h`, `qduplicatetracker_p.h`, `qstringiterator_p.h`.
- **Integration role:** Implements all public APIs declared in `qdom.h`; relies on private class contracts from `qdom_p.h`; bridges user-facing `QDomDocument` APIs with parser and serializer behavior.
- **Risks:**
  - File is explicitly marked `Qt-Security score: critical reason: data-parser`; malformed XML and hostile input are high-impact paths.
  - Global invalid-data policy is static and non-reentrant in behavior semantics; cross-component side effects possible.
  - Manual intrusive refcount/tree rewiring is complex; mutation paths (`insert/replace/remove`) are bug-prone.
  - Namespace serialization has known caveats noted in comments (duplicate/ambiguous `xmlns` edge cases).
  - `QDomNodeList` cache invalidates on any document mutation (`nodeListTime`), trading correctness for coarse invalidation and potential performance churn.
- **Study notes:**
  - Start with `QDomNodePrivate` mutation methods and refcount transitions.
  - Then trace `QDomDocumentPrivate` factory methods and parse entry.
  - Finally review serialization (`QDomElementPrivate::save`, `QDomDocumentPrivate::saveDocument`) for output correctness and compatibility behavior.

## `sources/desktop/qtbase/src/xml/dom/qdom.h`

- **Purpose:** Public QtXml DOM API surface: class declarations, enums, overloads, and inline conveniences for DOM Level 1/2-like usage.
- **Important symbols/config:**
  - Core public classes: `QDomNode`, `QDomDocument`, `QDomElement`, `QDomAttr`, `QDomNodeList`, `QDomNamedNodeMap`, and specialized node types.
  - `QDomNode::NodeType`, `QDomNode::EncodingPolicy`.
  - `QDomImplementation::InvalidDataPolicy`.
  - `QDomDocument::ParseOption`, `ParseOptions`, `ParseResult`, plus deprecated `setContent` overloads guarded by `QT_DEPRECATED_SINCE(6, 8)`.
  - Iterator support in `QDomNodeList` (`const_iterator`, reverse iterators; modernized in 6.9 area).
- **Dependencies:** Public QtCore headers (`qstring`, compare helpers, container tools), forward declarations for IO/stream/parser types.
- **Integration role:** Stable ABI/API contract consumed by applications; implemented almost entirely in `qdom.cpp`; hides private data via `*Private` pointers and friend links.
- **Risks:**
  - API legacy burden: many overloads + deprecations increase maintenance complexity.
  - Implicit sharing semantics can surprise callers expecting deep copies.
  - Some DOM-spec deviations are intentionally preserved for compatibility.
- **Study notes:**
  - Use this header as the API map, then map each method to `qdom.cpp`.
  - Pay attention to ownership semantics implied by copy/assignment and null-object behavior.

## `sources/desktop/qtbase/src/xml/dom/qdom_p.h`

- **Purpose:** Internal (non-API) DOM object model and implementation scaffolding used by `qdom.cpp` (and related internals).
- **Important symbols/config:**
  - Base internal node: `QDomNodePrivate` with intrusive linked-tree pointers, owner/parent duality, refcount, namespace/name/value storage, and virtual operations.
  - Containers: `QDomNodeListPrivate` (live list caching), `QDomNamedNodeMapPrivate` (`QMultiHash`, optional append-to-parent behavior).
  - Concrete private node classes: document, element, attr, text/comment/cdata, doctype/entity/notation/entity-ref, PI, fragment.
  - `QDomDocumentPrivate` holds shared `impl`/`type`, factories, parse function, and `nodeListTime` cache invalidation counter.
- **Dependencies:** Private Qt headers (`qglobal_p.h`, `qxpfunctional.h`) and QtCore primitives (`QAtomicInt`, `QExplicitlySharedDataPointer`, containers).
- **Integration role:** Defines the full internal type system and virtual interface contract that `qdom.cpp` implements; intentionally unstable across Qt versions.
- **Risks:**
  - Private header warns it may change/remove without notice; downstream use is fragile.
  - Manual memory/refcount + parent/owner invariants are subtle; misuse can corrupt tree state.
  - Cache invalidation is global per document mutation; correctness is prioritized over granularity.
- **Study notes:**
  - Treat this as the canonical internal model reference.
  - Validate invariants: `ownerNode` meaning, `hasParent`, refcount ownership in maps/lists, and mutation method responsibilities.

