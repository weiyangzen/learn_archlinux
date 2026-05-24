# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/encoding/prototext/decode.go

Source group: `group-028217-688238a36379`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/encoding/prototext/decode.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/encoding/prototext/decode.go)
- **Purpose**: Implements textproto -> protobuf decoding (`Unmarshal`, `UnmarshalOptions`) for reflective messages, including lists, maps, scalars, oneofs, extensions, and `google.protobuf.Any`.
- **Important symbols/config**
  - `UnmarshalOptions`: `AllowPartial`, `DiscardUnknown`, `Resolver`.
  - `decoder.unmarshalMessage`: central parse loop, field resolution, duplicate/oneof enforcement, reserved-name handling, delimiter checks.
  - `unmarshalScalar`, `unmarshalList`, `unmarshalMap`, `unmarshalMapEntry`: type-specific value parsing.
  - `unmarshalAny` + `unmarshalExpandedAny`: supports standard (`type_url`/`value`) and expanded (`[type] { ... }`) Any forms.
  - `skipValue` / `skipMessageValue`: unknown-field skipping logic.
- **Dependencies**
  - Internal tokenizer/parser: `internal/encoding/text`.
  - Reflection/type metadata: `protoreflect`, `protoregistry`, `genid`, `set`, `strs`.
  - Runtime behavior gates: `flags`, `messageset`.
  - Core proto ops: `proto.Reset`, `proto.CheckInitialized`, deterministic marshal for Any payload.
- **Integration role**
  - Acts as the package’s strict parser and validation boundary before messages enter the rest of the protobuf stack.
  - Resolver wiring ties decoding to global/custom type registries for extensions and Any expansion.
- **Risks**
  - Rejects field-number-based input (`cannot specify field by number`), so text emitted with unknown numeric fields may not round-trip.
  - Unknown handling is policy-sensitive (`DiscardUnknown`); strict mode hard-fails.
  - Proto1 MessageSet unsupported when `!flags.ProtoLegacy`.
  - `skipValue` intentionally does shallow type-consistency checks for skipped list items, which can hide malformed unknown data.
- **Study notes**
  - Compare with C++ TextFormat compatibility behavior for unknowns/extensions.
  - Verify resolver behavior in callers that parse custom Any type URLs.

## [sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/encoding/prototext/doc.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/encoding/prototext/doc.go)
- **Purpose**: Package doc stub declaring `prototext` as marshal/unmarshal support for protobuf text format.
- **Important symbols/config**: None beyond package-level description.
- **Dependencies**: None in this file.
- **Integration role**: Documentation entrypoint for `encoding/prototext`.
- **Risks**: No behavioral logic.
- **Study notes**: Behavior guarantees and caveats are in `encode.go`/`decode.go`, not here.

## [sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/encoding/prototext/encode.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/buildah/vendor/google.golang.org/protobuf/encoding/prototext/encode.go)
- **Purpose**: Implements protobuf -> textproto encoding (`Marshal`, `MarshalAppend`, `Format`, `MarshalOptions`) with reflective traversal.
- **Important symbols/config**
  - `MarshalOptions`: `Multiline`, `Indent`, `EmitASCII`, `AllowPartial`, `EmitUnknown`, `Resolver` (`allowInvalidUTF8` internal for `Format`).
  - `marshal` centralized path; sets defaults (`defaultIndent`, global resolver), runs `proto.CheckInitialized` unless partial.
  - `marshalMessage` handles Any expansion attempt first, ordered field emission via `order.RangeFields`, optional unknown emission.
  - `marshalSingular` enforces UTF-8 (unless debug `Format` path), emits enum names or numeric fallback.
  - `marshalUnknown` decodes wire-format unknown fields to textual numeric-field output.
  - `marshalAny` expands Any by resolving URL and unmarshaling embedded bytes; rolls back encoder state on failure.
- **Dependencies**
  - Internal text encoder and ordering helpers: `internal/encoding/text`, `internal/order`.
  - Wire parsing for unknowns: `encoding/protowire`.
  - Reflection/types: `protoreflect`, `protoregistry`, `genid`, `strs`.
  - Runtime guardrails: `flags`, `messageset`.
- **Integration role**
  - Canonical text emission layer for debugging/interchange-like flows in Go protobuf runtime.
  - Bridges reflective message values, extension/type registry, and Any expansion.
- **Risks**
  - Output stability explicitly not guaranteed across builds.
  - `EmitUnknown` can produce output that decoder may reject (not fully round-trippable).
  - MessageSet unsupported when legacy flag is off.
  - Panic paths exist for impossible wire kinds/descriptor kinds (assumes internal invariants).
- **Study notes**
  - `Format` is intentionally permissive/debug-oriented (`AllowPartial`, `EmitUnknown`, invalid UTF-8 allowed), distinct from strict `Marshal`.
  - Any expansion is best-effort; fallback silently serializes as regular Any fields if resolution/unmarshal fails.

