# Research: sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/xml/xml_decoder.go

Source group: `group-033033-bb2ebe0c758d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/xml/array.go`
- **Purpose**: Defines `Array` encoder behavior for Smithy XML lists, supporting wrapped (`<member>`) and flattened forms.
- **Important symbols/config**: `arrayMemberWrapper`, `Array{memberStartElement,isFlattened}`, `newArray(...)`, `Member()`.
- **Dependencies**: Internal `writer`, `StartElement`, and `Value` (`newValue`).
- **Integration role**: Called from `Value.Array()` / `ArrayWithCustomName()` to emit per-item element wrappers.
- **Risks**: Flattening behavior depends on `isFlattened` propagation; wrong flag yields incorrect wire format.
- **Study notes**: Wrapper selection happens once in constructor; `Member()` just emits item value encoders.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/xml/constants.go`
- **Purpose**: Centralizes rune constants for XML syntax tokens.
- **Important symbols/config**: `leftAngleBracket`, `rightAngleBracket`, `forwardSlash`, `colon`, `equals`, `quote`.
- **Dependencies**: Used by writer helpers in `value.go`.
- **Integration role**: Keeps tag/attribute emission code readable and consistent.
- **Risks**: Low; incorrect constants would globally corrupt output.
- **Study notes**: Tiny but foundational utility module.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/xml/doc.go`
- **Purpose**: Package-level behavior contract and usage model for member vs flattened encoding, arrays, maps, and auto-close semantics.
- **Important symbols/config**: Conceptual APIs (`Value`, `Array`, `Map`, `FlattenedElement`, etc.) and XML shape examples.
- **Dependencies**: Documentation aligned to Smithy XML protocol trait spec.
- **Integration role**: Canonical reference for serializer authors using this package.
- **Risks**: Contains minor typos/example inconsistencies (e.g., `flattenedAarray`) that can confuse readers.
- **Study notes**: Read first to understand flattening rules before diving into code paths.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/xml/element.go`
- **Purpose**: Defines XML structural data types (`Name`, `Attr`, `StartElement`, `EndElement`) and helper constructors.
- **Important symbols/config**: `NewAttribute`, `NewNamespaceAttribute`, `StartElement.Copy()`, `StartElement.End()`, `isZero()` checks.
- **Dependencies**: Consumed throughout encoder and writer helpers.
- **Integration role**: Core schema for describing element names, namespaces, and attributes before serialization.
- **Risks**: Namespace handling depends on callers setting `Space`/`Local` correctly; `isZero` checks only `Local`.
- **Study notes**: `NewNamespaceAttribute` encodes `xmlns:` via `Name.Space="xmlns"` convention.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/xml/encoder.go`
- **Purpose**: Entry-point encoder wrapper around a `writer` plus reusable scratch buffer.
- **Important symbols/config**: `writer` interface, `Encoder`, `NewEncoder`, `RootElement`.
- **Dependencies**: Delegates object construction to `newValue`.
- **Integration role**: Public API surface for creating XML documents and retrieving output (`String`, `Bytes`).
- **Risks**: Relies on custom `writer` supporting both `io.Writer`-like and buffer-like methods.
- **Study notes**: `RootElement` writes start tag immediately; caller must ensure closure semantics are respected.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/xml/error_utils.go`
- **Purpose**: Parses XML error payloads into `{Code, Message}` for wrapped and unwrapped formats.
- **Important symbols/config**: `ErrorComponents`, `GetErrorResponseComponents`, `noWrappedErrorResponse`, `wrappedErrorResponse`.
- **Dependencies**: Go stdlib `encoding/xml`, `io`, `fmt`.
- **Integration role**: Protocol-layer convenience for consistent error extraction across AWS-like XML services.
- **Risks**: Only extracts two fields; schema variations beyond expected paths are ignored. EOF treated as non-fatal.
- **Study notes**: `noErrorWrapping` toggle selects struct tag paths (`Code` vs `Error>Code`).

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/xml/escape.go`
- **Purpose**: Implements XML escaping for string and byte/text paths, including XML-validity filtering.
- **Important symbols/config**: escape tables (`escAmp`, `escLT`, etc.), `isInCharacterRange`, `escapeString`, `escapeText`.
- **Dependencies**: `unicode/utf8`; internal `writer`.
- **Integration role**: Used by tag/attribute/text writers to enforce safe XML output.
- **Risks**: Diverges from stdlib in newline handling and additional escaped runes (`U+0085`, `U+2028`); behavior must match protocol expectations.
- **Study notes**: Replaces invalid chars with `U+FFFD`; avoids per-rune allocations by writing slices between escapes.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/xml/map.go`
- **Purpose**: Encodes XML maps with wrapped `<entry>` or flattened entry representation.
- **Important symbols/config**: `mapEntryWrapper`, `Map{memberStartElement,isFlattened}`, `newMap`, `newFlattenedMap`, `Entry()`.
- **Dependencies**: Internal `writer`, `StartElement`, `Value`.
- **Integration role**: Returned by `Value.Map()` to serialize map entries in protocol-compliant shape.
- **Risks**: Flattened/non-flattened selection is caller-driven; wrong selection changes element nesting.
- **Study notes**: `Entry()` mirrors array `Member()` pattern and forwards flattening flag into nested `Value`.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/xml/value.go`
- **Purpose**: Main XML value encoder implementing primitives, blobs, nested elements, arrays/maps, and element open/close writing.
- **Important symbols/config**: `Value`, `newValue`, `newFlattenedValue`, `writeStartElement`, `writeEndElement`, primitive writers, `MemberElement`, `FlattenedElement`, `Array`, `Map`, `Close`.
- **Dependencies**: `encoding/base64`, `strconv`, `math/big`, `fmt`, `github.com/aws/smithy-go/encoding`, internal constants/escape helpers/element types.
- **Integration role**: Central serialization engine used by generated Smithy serializers and higher-level `Encoder`.
- **Risks**:
  - `newFlattenedValue` does not open tags, but `Close()` still writes end tag; misuse can emit unmatched tags.
  - Most `Write*` calls ignore writer errors (no error propagation throughout package).
  - `writeAttribute` mutates `attr.Name.Local` when empty (local side effect on copied attr in current call path, but still subtle).
- **Study notes**: Scratch buffer reuse optimizes number/boolean/base64 writes; base64 path has size-tiered strategy.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/xml/xml_decoder.go`
- **Purpose**: Provides node-scoped XML decoding helpers for token walking, element lookup, simple value extraction, and root discovery.
- **Important symbols/config**: `NodeDecoder`, `WrapNodeDecoder`, `Token()`, `GetElement()`, `Value()`, `FetchRootElement()`, `restoreAttrNamespaces()`.
- **Dependencies**: Go stdlib `encoding/xml`, `fmt`, `strings`.
- **Integration role**: Supports deserializers that need controlled traversal within a specific start/end element boundary.
- **Risks**:
  - `restoreAttrNamespaces` currently `break`s after first `xmlns` attr; multi-namespace attrs may be only partially restored.
  - `GetElement` uses `EqualFold` (case-insensitive), which may mask case-sensitive distinctions from strict XML naming expectations.
- **Study notes**: `Token()` skips non-start/non-end tokens implicitly and returns a `done` flag when matching parent end element is reached.

