# Research: sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/plugin/marshalto/marshalto.go

Source group: `group-033375-f135484badc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [marshalto.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/gogo/protobuf/plugin/marshalto/marshalto.go)

- **Purpose:** Implements the `marshalto` codegen plugin for `protoc-gen-gogo`, generating per-message `Marshal`, `MarshalTo`, and `MarshalToSizedBuffer` methods that avoid reflection and write protobuf bytes efficiently (backwards into a pre-sized buffer).
- **Core symbols:**
  - `type marshalto`: plugin state (`Generator`, imported package handles, local file name suffix, feature flags).
  - `Generate(file *generator.FileDescriptor)`: main emitter; walks messages, emits marshal methods, helper `encodeVarint<localName>`, and oneof-specific marshal code.
  - `generateField(...)`: central per-field codegen switch by protobuf field type, handling proto2/proto3 presence rules, nullable/repeated/packed/map/oneof/custom-type behavior.
  - `mapField(...)`: map key/value element serialization logic reused from map-message emission.
  - `marshalAllSizeOf` / `marshalSizeOf`: special handling for gogoproto “std*” wrapper mappings via `types` helpers.
  - `forward` vs `backward`: two marshal strategies depending on target APIs (`MarshalTo` with known size vs `MarshalToSizedBuffer`).
  - `numGen`: unique temp variable name generator for emitted code.
- **Important configuration/extensions reflected in code:**
  - Generation gated by `gogoproto.IsMarshaler` / `IsUnsafeMarshaler`.
  - Size call switches between `Size()` and `ProtoSize()` via `IsProtoSizer`.
  - Deterministic map output only when `IsStableMarshaler` is enabled; keys are collected and sorted via `sortkeys`.
  - Handles gogoproto custom types, std types, nullable options, proto3 zero-value elision, extensions/unrecognized fields.
- **Dependencies and their role:**
  - `protoc-gen-gogo/generator`, `descriptor`: AST + code emission framework.
  - `gogoproto`, `vanity`: extension option checks and field tweaks.
  - `proto` (gogo or golang fallback): wire constants and extension encoding helpers.
  - `encoding/binary`, `math`: fixed-width numeric encoding.
  - `sort`, `sortkeys`: deterministic map key order.
  - `types`: marshaling/size helpers for std mapped types.
- **Integration role in repository/toolchain:**
  - Registered via `init() -> generator.RegisterPlugin(NewMarshal())`; participates in gogo protobuf generation pipeline used by vendored Moby codegen paths.
  - Produces runtime-facing marshal methods relied on for wire compatibility and performance.
- **Risks / sharp edges:**
  - Explicit panic for `TYPE_GROUP` (`group` unsupported by this marshaler path).
  - Determinism scope is limited (map ordering); non-map serialization remains standard behavior.
  - Correctness depends on generated `Size/ProtoSize` matching marshal output exactly; mismatch can cause slicing issues in generated code.
  - Packed numeric paths allocate temporary buffers (`make([]byte, len(...)*N)`), which may trade CPU for extra allocations.
  - `sort.Sort(fields)` mutates the underlying field slice before reverse traversal; intentional for emission order, but relies on shared-slice behavior.
- **Study notes:**
  - Read this plugin as a “code template builder”: every `p.P(...)` line is emitted Go source, not runtime marshal logic here.
  - Backwards encoding pattern is key: write payload first, then length varint, then field key.
  - Map entry emission is nested mini-message encoding (`baseI - i` length prefix) with key tag `1` and value tag `2`.


