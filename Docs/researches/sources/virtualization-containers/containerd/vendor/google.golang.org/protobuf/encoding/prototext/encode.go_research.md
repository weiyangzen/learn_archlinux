# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/encoding/prototext/encode.go

Source group: `group-029265-a3181a6ce1a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/encoding/prototext/decode.go`

- **Purpose**: Implements textproto parsing (`Unmarshal`) into `proto.Message`, including scalar/list/map/message fields, extensions, and `google.protobuf.Any` (expanded and non-expanded forms).
- **Important symbols/configuration**:
  - `UnmarshalOptions`: `AllowPartial`, `DiscardUnknown`, `Resolver`, `RecursionLimit`.
  - `decoder.unmarshalMessage`: main parse loop; enforces oneof exclusivity and non-repeated field uniqueness.
  - `unmarshalScalar`, `unmarshalList`, `unmarshalMap`, `unmarshalMapEntry`: type-specific decoding logic.
  - `unmarshalAny` / `unmarshalExpandedAny`: special handling for `Any`.
  - `skipValue` / `skipMessageValue`: unknown-field skipping path.
  - `errRecursionDepth`: recursion guard.
- **Dependencies**:
  - Internal text tokenizer/parser: `internal/encoding/text`.
  - Reflection/types: `protoreflect`, `protoregistry`, `proto`.
  - Internal helpers: `genid`, `strs`, `set`, `flags`, `messageset`, `errors`.
- **Integration role**:
  - Core inbound text-format path for vendored protobuf in containerd tree.
  - Resolver-based extension and Any type lookup ties decoding to runtime type registry.
- **Risks/edge cases**:
  - Field-number input is explicitly rejected (`cannot specify field by number`) even if resolvable.
  - Unknown handling is strict by default; behavior changes significantly with `DiscardUnknown`.
  - Recursion limit decremented across nested message/map parsing; deep payloads can fail early.
  - UTF-8 enforcement depends on descriptor (`strs.EnforceUTF8`).
  - `Any` conflicts (expanded vs `type_url`/`value`) are strict and error-prone for mixed inputs.
- **Study notes**:
  - Trace parse control flow from `unmarshalMessage` first; most behaviors fan out from that loop.
  - Compare map/list grammar acceptance here vs encoder output shape for round-trip expectations.
  - Review how `Resolver` failures surface (`NotFound` vs other resolver errors).

### `sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/encoding/prototext/doc.go`

- **Purpose**: Package-level doc stub declaring `prototext` as marshal/unmarshal support for protobuf text format.
- **Important symbols/configuration**: None beyond package declaration/comment.
- **Dependencies**: None in-file.
- **Integration role**: Documentation anchor for Go package tooling.
- **Risks**: None functionally; only high-level description.
- **Study notes**: Use as entry point; real behavior lives in `encode.go` and `decode.go`.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/protobuf/encoding/prototext/encode.go`

- **Purpose**: Implements textproto serialization (`Marshal`, `MarshalAppend`, debug `Format`) from `proto.Message`, including unknown fields and optional `Any` expansion.
- **Important symbols/configuration**:
  - `MarshalOptions`: `Multiline`, `Indent`, `EmitASCII`, `AllowPartial`, `EmitUnknown`, `Resolver` (+ internal `allowInvalidUTF8`).
  - `encoder.marshalMessage`: central field traversal/output writer.
  - `marshalSingular`, `marshalList`, `marshalMap`: type-specific emitters.
  - `marshalUnknown`: wire-level decode-and-print of unknown bytes.
  - `marshalAny`: expanded Any output path via resolver and nested unmarshal.
- **Dependencies**:
  - Internal text encoder: `internal/encoding/text`.
  - Ordering utilities: `internal/order` (stable field/map entry iteration strategy).
  - Wire parsing for unknowns: `encoding/protowire`.
  - Reflection/types and registries: `protoreflect`, `protoregistry`, `proto`.
- **Integration role**:
  - Core outbound text-format rendering path for vendored protobuf.
  - Debug-focused `Format` intentionally relaxes correctness (`AllowPartial`, `EmitUnknown`, invalid UTF-8 allowed) for inspectability.
- **Risks/edge cases**:
  - Output stability is explicitly not guaranteed across builds.
  - `EmitUnknown` can produce text that decoder may not accept (not round-trip safe).
  - `marshalAny` silently falls back to regular message form when expansion fails.
  - UTF-8 validation for strings enforced unless `Format` path toggles `allowInvalidUTF8`.
  - MessageSet unsupported when legacy mode disabled.
- **Study notes**:
  - Distinguish human/debug output (`Format`) vs strict machine usage (`Marshal` options).
  - Unknown-field formatting uses numeric field names and wire-type rendering; check compatibility assumptions before relying on parse-back.
  - Pair with `decode.go` to understand asymmetries (especially Any expansion and unknown behavior).

