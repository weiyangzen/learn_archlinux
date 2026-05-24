# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/encoding/prototext/decode.go

Source group: `group-037746-b1c943846d00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/encoding/prototext/decode.go`

- **Purpose**: Implements textproto deserialization into `proto.Message` with reflection-driven parsing for scalars, lists, maps, nested messages, extensions, and `google.protobuf.Any`.
- **Important symbols/config**:
  - `Unmarshal`, `UnmarshalOptions.Unmarshal`, centralized `unmarshal` path.
  - `UnmarshalOptions`: `AllowPartial`, `DiscardUnknown`, `Resolver` (defaults to `protoregistry.GlobalTypes`).
  - `decoder` methods: `unmarshalMessage`, `unmarshalScalar`, `unmarshalList`, `unmarshalMap`, `unmarshalAny`, `unmarshalExpandedAny`, `skipValue`.
  - Validation guards: oneof duplication tracking (`seenOneofs`), non-repeated duplication (`seenNums`), UTF-8 enforcement via `strs.EnforceUTF8`.
- **Dependencies**:
  - Internal tokenizer/parser: `internal/encoding/text`.
  - Reflection + registries: `protoreflect`, `protoregistry`.
  - Proto runtime: `proto`, `genid`, `messageset`, `flags`.
  - Helpers: `set`, `errors`, `strs`, `utf8`.
- **Integration role**:
  - Core inbound text-format path in vendored protobuf runtime used by Skopeo’s vendored stack when text proto must be parsed (config/debug/interop scenarios).
  - Handles extension and `Any` type resolution through resolver interface, enabling cross-package dynamic message parsing.
- **Risks/edge behavior**:
  - Unknown fields hard-fail unless `DiscardUnknown`; skipping is permissive and may hide malformed unknown payloads.
  - Field-number names are explicitly rejected even when resolvable.
  - `Any` expanded/non-expanded forms can conflict; parser enforces mutual exclusivity.
  - MessageSet unsupported when `ProtoLegacy` is off.
  - `skipValue` intentionally does limited type validation for unknown list contents (C++ compatibility behavior).
- **Study notes**:
  - Error reporting is position-aware (`line:column`) and split into syntax vs semantic errors.
  - Map entry defaults are synthesized if `key`/`value` missing, matching protobuf map semantics.
  - `Any` expanded parsing marshals embedded message deterministically with `AllowPartial: true`.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/encoding/prototext/doc.go`

- **Purpose**: Package-level doc stub declaring `prototext` as protobuf textproto marshal/unmarshal package.
- **Important symbols/config**: No logic; only package comment.
- **Dependencies**: None beyond package declaration.
- **Integration role**: Documentation anchor for Go tooling (`go doc`) in vendored protobuf module.
- **Risks**: None functionally.
- **Study notes**: Useful only as module intent marker; real behavior is in `encode.go`/`decode.go`.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/encoding/prototext/encode.go`

- **Purpose**: Implements textproto serialization from `proto.Message`, including field ordering, map/list formatting, optional unknown emission, and optional `Any` expansion.
- **Important symbols/config**:
  - Entry points: `Format`, `Marshal`, `MarshalAppend`, centralized `marshal`.
  - `MarshalOptions`: `Multiline`, `Indent`, `EmitASCII`, `AllowPartial`, `EmitUnknown`, `Resolver`; internal `allowInvalidUTF8`.
  - `encoder` methods: `marshalMessage`, `marshalField`, `marshalSingular`, `marshalList`, `marshalMap`, `marshalUnknown`, `marshalAny`.
  - Deterministic structural ordering via `order.RangeFields(...IndexNameFieldOrder)` and `order.RangeEntries(...GenericKeyOrder)`.
- **Dependencies**:
  - Internal text encoder: `internal/encoding/text`.
  - Reflection/runtime: `protoreflect`, `proto`, `protoregistry`.
  - Unknown wire decoding: `encoding/protowire`.
  - Misc internals: `order`, `genid`, `strs`, `messageset`, `flags`, `errors`.
- **Integration role**:
  - Core outbound text-format path in vendored protobuf runtime.
  - Supports debugging/human-readable output (`Format`) and machine-oriented marshal with stricter validity gates.
  - Bridges binary unknown fields into textual numbered fields when `EmitUnknown` is enabled.
- **Risks/edge behavior**:
  - Output is intentionally unstable across builds; not safe for golden/stable serialization contracts.
  - `Format` relaxes checks (`AllowPartial`, invalid UTF-8 allowed, unknown emitted), so output may be non-roundtrippable.
  - Emitting unknown fields may produce text that strict unmarshal rejects.
  - `Any` expansion is best-effort; silently falls back to regular field form if resolution/unmarshal fails.
  - MessageSet unsupported when `ProtoLegacy` is off.
- **Study notes**:
  - Nil message is treated as empty output in `Marshal`, but `Format(nil)` returns `"<nil>"`.
  - `marshalAny` uses encoder snapshot/reset for transactional rollback if expansion fails mid-write.
  - Scalar formatting preserves enum names when known, numeric fallback otherwise.

