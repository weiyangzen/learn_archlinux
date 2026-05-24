# Research: sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-libvirt/internal/go-xdr/xdr2/encode.go

Source group: `group-035216-ea256ab27532`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-libvirt/internal/go-xdr/xdr2/decode.go`
- **Purpose**: Reflection-based and manual XDR decoding from `io.Reader` into Go values (`Unmarshal`, `Decoder.Decode*` primitives).
- **Important symbols/config**:  
  - `Decoder` fields: `r`, `maxReadSize`, `customTypes`.  
  - Entry points: `Unmarshal`, `UnmarshalLimited`, `NewDecoder*`, `Decode`.  
  - Primitive decoders: `DecodeInt/Uint/Hyper/Uhyper/Bool/Float/Double/String/Opaque/FixedOpaque/Enum`.  
  - Recursive core: `decode`, `decodeStruct`, `decodeArray`, `decodeMap`, `decodeInterface`, `indirect`.  
  - Struct tag behavior: `xdropaque:"false"` switches `[]byte`/`[#]byte` from opaque mode to element-wise uint8 array decoding.
- **Dependencies**: `io` (`ReadFull`), `reflect`, `math`, `time`, and local error helpers (`unmarshalError`, `ErrorCode` constants).
- **Integration role**: Deserializes wire XDR into libvirt/go-libvirt request/response structs in vendored Podman stack; supports both automatic struct traversal and low-level manual decoding.
- **Risks/edge cases**:  
  - Cyclic structures can recurse forever.  
  - `maxReadSize` guards opaque/string/slice lengths, but `decodeMap` count is not capped by `maxReadSize`.  
  - Custom type hooks exist only for decode path (`customTypes`), creating encode/decode extensibility asymmetry.  
  - Nil/unsettable/interface targets produce explicit typed errors (good), but callers must pass addressable pointers.
- **Study notes**:  
  - XDR big-endian parsing is implemented manually byte-by-byte (no `binary.BigEndian`).  
  - `time.Time` is special-cased as RFC3339 string decode.  
  - Byte arrays/slices default to opaque payload semantics unless tag override is present.

### `sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-libvirt/internal/go-xdr/xdr2/doc.go`
- **Purpose**: Package-level contract and mapping spec for XDR support in this library.
- **Important symbols/config**:  
  - Declares two usage modes: `Marshal/Unmarshal` and manual `Encoder/Decoder`.  
  - Canonical Go↔XDR mapping table.  
  - Explicit limitations (`xdropaque:"false"` requirement for non-opaque uint8 arrays, no DSL parser/generator, no cyclic support, unsupported channel/complex/function encode types).
- **Dependencies**: Documentation-only file; binds behavior expectations across `encode.go`, `decode.go`, `error.go`.
- **Integration role**: Serves as authoritative behavioral reference for vendored consumers (go-libvirt/Podman) and for keeping compatibility with RFC 4506 representation rules.
- **Risks/edge cases**:  
  - Notes UTF-8 handling for strings (XDR spec says ASCII; UTF-8 chosen as backward-compatible superset).  
  - Clarifies that XDR data-spec language (`.x` codegen) is out of scope.
- **Study notes**:  
  - Good orientation file before touching encode/decode internals; examples mirror actual reflection traversal behavior in code.

### `sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-libvirt/internal/go-xdr/xdr2/encode.go`
- **Purpose**: Reflection-based and manual XDR encoding to `io.Writer`.
- **Important symbols/config**:  
  - `Encoder` with `w io.Writer`; entry points `Marshal`, `NewEncoder`, `Encode`.  
  - Primitive encoders mirror decoder set (`EncodeInt/Uint/Enum/Bool/Hyper/Uhyper/Float/Double/String/Opaque/FixedOpaque`).  
  - Recursive core: `encode`, `encodeStruct`, `encodeArray`, `encodeMap`, `encodeInterface`, `indirect`.  
  - Struct tag `xdropaque:"false"` mirrors decode semantics for uint8 collections.
- **Dependencies**: `io`, `math`, `reflect`, `time`, local marshal error helpers.
- **Integration role**: Produces libvirt/go-libvirt wire payloads in XDR layout; reflection path minimizes protocol boilerplate in higher-level code.
- **Risks/edge cases**:  
  - Map iteration order is Go-randomized, so encoded map key/value pair order is nondeterministic across runs.  
  - `int`/`uint` are narrowed to 32-bit XDR integers without explicit overflow checks in those branches.  
  - No custom-type extension mechanism on encode side (contrast with decode custom types).  
  - Nil pointer/interface handling is strict at top-level and may reject structures containing unresolvable nil interface data.
- **Study notes**:  
  - Padding logic for opaque/string types is central for RFC compliance (`4-byte` alignment).  
  - `time.Time` encodes via `RFC3339Nano` string.

### `sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-libvirt/internal/go-xdr/xdr2/error.go`
- **Purpose**: Shared typed error model for marshal/unmarshal paths.
- **Important symbols/config**:  
  - `ErrorCode` enum: `ErrBadArguments`, `ErrUnsupportedType`, `ErrBadEnumValue`, `ErrNotSettable`, `ErrOverflow`, `ErrNilInterface`, `ErrIO`, `ErrParseTime`.  
  - Structured errors: `UnmarshalError`, `MarshalError` with `Func`, `Value`, `Description`, underlying `Err`.  
  - Helpers: `unmarshalError`, `marshalError` (defensive copy of `[]byte` payloads), `IsIO`.
- **Dependencies**: `fmt` and callers in encode/decode files.
- **Integration role**: Normalizes failure reporting across the package so higher layers can branch on `ErrorCode` instead of string-matching.
- **Risks/edge cases**:  
  - Error strings include captured values; useful for debugging but may expose payload snippets in logs.  
  - `IsIO` only recognizes this package’s concrete error types.
- **Study notes**:  
  - The explicit `ErrorCode` channel is the stable contract; message text should be treated as informational, not API-stable.

