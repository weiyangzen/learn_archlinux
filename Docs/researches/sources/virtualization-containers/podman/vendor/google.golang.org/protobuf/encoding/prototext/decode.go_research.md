# Research: sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/encoding/prototext/decode.go

Source group: `group-035995-b4920126fdb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/encoding/prototext/decode.go`

- **Purpose**: Implements textproto -> `proto.Message` parsing for protobuf v2 reflection API, including regular fields, maps/lists, extensions, and `google.protobuf.Any` (expanded + non-expanded forms).
- **Important symbols/config**:
  - `Unmarshal`, `UnmarshalOptions`, internal hot path `unmarshal`.
  - Options: `AllowPartial`, `DiscardUnknown`, `Resolver` (defaults to `protoregistry.GlobalTypes`).
  - `decoder.unmarshalMessage` is the core state machine; tracks `seenNums`/`seenOneofs` to enforce non-repeated/oneof constraints.
  - `unmarshalScalar`, `unmarshalList`, `unmarshalMap`, `unmarshalMapEntry`, `unmarshalAny`, `unmarshalExpandedAny`.
  - `skipValue`/`skipMessageValue` implement unknown-field skipping behavior.
- **Dependencies**:
  - Internal text tokenizer/parser: `internal/encoding/text`.
  - Reflection/types: `protoreflect`, `protoregistry`, `proto`.
  - Special handling: `genid` (well-known field IDs), `messageset`, `flags`, `strs` (UTF-8 policy), `set`.
- **Integration role**:
  - Primary decode entrypoint for `encoding/prototext`.
  - Resolver integration enables extension lookups and Any type URL resolution.
  - Enforces initialization checks unless `AllowPartial`.
- **Risks / edge behavior**:
  - Rejects field-number syntax even when resolvable (`cannot specify field by number`).
  - Unknown-field handling depends on `DiscardUnknown`; reserved names are skipped.
  - MessageSet unsupported when `!flags.ProtoLegacy`.
  - Skip logic for unknown list items is intentionally permissive and may not validate uniform types.
  - UTF-8 enforcement for strings is descriptor-dependent via `strs.EnforceUTF8`.
- **Study notes**:
  - Good file to trace parser correctness and error reporting (`line:column` diagnostics).
  - Any parsing has strict conflict checks between expanded (`[type]`) and `{type_url,value}` forms.

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/encoding/prototext/doc.go`

- **Purpose**: Package-level documentation stub: `prototext` marshals/unmarshals protobuf text format.
- **Important symbols/config**: No executable logic; only package comment.
- **Dependencies**: None directly.
- **Integration role**: Provides canonical package intent for docs/tooling.
- **Risks**: None in runtime terms.
- **Study notes**: Use as orientation; implementation details are entirely in `encode.go`/`decode.go`.

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/protobuf/encoding/prototext/encode.go`

- **Purpose**: Implements `proto.Message` -> textproto serialization, including formatting options, map/list emission, unknown field emission, and Any expansion.
- **Important symbols/config**:
  - `Format`, `Marshal`, `MarshalOptions`, internal hot path `marshal`.
  - Options: `Multiline`, `Indent`, `EmitASCII`, `AllowPartial`, `EmitUnknown`, `Resolver`; `allowInvalidUTF8` is internal (used by `Format`).
  - Core traversal: `encoder.marshalMessage`, `marshalField`, `marshalSingular`, `marshalList`, `marshalMap`.
  - Unknown wire data output: `marshalUnknown` using `protowire`.
  - Any expansion: `marshalAny` (type URL lookup + embedded binary unmarshal + rollback via encoder snapshot/reset).
- **Dependencies**:
  - Internal text encoder: `internal/encoding/text`.
  - Ordering helpers: `internal/order` for deterministic field/map iteration.
  - Wire parser for unknowns: `encoding/protowire`.
  - Reflection/types: `protoreflect`, `protoregistry`, `proto`.
  - Special handling: `genid`, `messageset`, `flags`, `strs`.
- **Integration role**:
  - Primary encode entrypoint for `encoding/prototext`.
  - Produces human-readable text format with optional stable ordering within a run via ordered iteration.
  - Can emit unknown fields in numeric form, which decode side may reject depending on parser policy.
- **Risks / edge behavior**:
  - API warns output is not build-stable; consumers must not rely on exact textual bytes.
  - `EmitUnknown` may generate text that default unmarshal rejects (notably numeric unknown fields).
  - UTF-8 invalid strings error unless internal `allowInvalidUTF8` is set (`Format` path).
  - Any expansion is best-effort; silently falls back to regular Any field emission on resolution/unmarshal failure.
  - MessageSet unsupported when `!flags.ProtoLegacy`.
- **Study notes**:
  - Key asymmetry to remember: encoder can emit unknown numeric fields, decoder intentionally disallows field-number input for known parsing path.
  - `Format` intentionally relaxes safety (`AllowPartial`, `EmitUnknown`, invalid UTF-8 allowed) for debug readability, not wire-safe workflows.

