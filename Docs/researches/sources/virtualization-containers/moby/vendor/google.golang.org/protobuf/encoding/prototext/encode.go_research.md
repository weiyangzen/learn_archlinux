# Research: sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/encoding/prototext/encode.go

Source group: `group-034481-83b0165ce976`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/encoding/prototext/decode.go`

**Purpose**
- Implements textproto -> protobuf parsing (`Unmarshal`, `UnmarshalOptions`) for reflective messages.
- Central parse path is `UnmarshalOptions.unmarshal` and `decoder.unmarshalMessage`.

**Important symbols/configuration**
- `UnmarshalOptions`:
  - `AllowPartial`: skip required-field validation (`proto.CheckInitialized`).
  - `DiscardUnknown`: skip unknown fields/map-entry fields instead of failing.
  - `Resolver`: extension/Any type lookup; defaults to `protoregistry.GlobalTypes`.
- `decoder` wraps `internal/encoding/text.Decoder` and emits position-aware errors (`newError`, `syntaxError`).
- Field resolution logic in `unmarshalMessage` supports:
  - normal text names (`ByTextName`)
  - extension type names (`FindExtensionByName`)
  - field-number tokens (`FindExtensionByNumber`) but then explicitly rejected for normal parsing.
- `unmarshalAny` supports both canonical (`type_url` + `value`) and expanded (`[type.googleapis.com/...] { ... }`) forms.
- `skipValue`/`skipMessageValue` implement unknown-field skipping.

**Dependencies**
- Reflection and registry APIs: `protoreflect`, `protoregistry`, `proto`.
- Internal parser/token model: `internal/encoding/text`.
- Internal metadata/helpers: `genid`, `strs`, `set`, `messageset`, `flags`.

**Integration role**
- Read-side counterpart to `encode.go`; used wherever text-format protobuf input is accepted.
- Critical for extension resolution and `google.protobuf.Any` decoding in ecosystems that rely on textual config/debug representations.
- Enforces modern behavior by rejecting proto1 MessageSet when legacy mode is off.

**Risks / edge behavior**
- Unknown handling is strict by default; callers must opt into `DiscardUnknown`.
- Field-number names are parsed but always rejected, which can break round-trips when unknowns were emitted numerically elsewhere.
- `skipValue` intentionally does shallow type validation for skipped list items (compat behavior), so malformed skipped unknown content may pass further than expected.
- Oneof duplication and non-repeated duplication are hard errors.
- UTF-8 enforcement depends on `strs.EnforceUTF8(fd)`; invalid strings fail.

**Study notes**
- Good file to study parser control flow: token read loop, descriptor resolution, and reflective assignment.
- `Any` path is especially important for interoperability; expanded Any is decoded then re-marshaled deterministically into `Any.value`.

---

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/encoding/prototext/doc.go`

**Purpose**
- Package-level documentation only: `prototext` marshals/unmarshals protobuf text format.

**Important symbols/configuration**
- No runtime logic; just package comment.

**Dependencies**
- None beyond package declaration.

**Integration role**
- Declares public intent of the package in generated docs.

**Risks**
- None in behavior; documentation brevity may hide nuanced constraints implemented in `encode.go`/`decode.go`.

**Study notes**
- Use as entry point, then jump immediately to marshal/unmarshal option structs for real semantics.

---

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/protobuf/encoding/prototext/encode.go`

**Purpose**
- Implements protobuf -> textproto encoding (`Marshal`, `MarshalOptions`, `Format`).

**Important symbols/configuration**
- `MarshalOptions`:
  - formatting: `Multiline`, `Indent` (default `"  "` when multiline), `EmitASCII`.
  - validation/output controls: `AllowPartial`, `EmitUnknown`.
  - type lookup: `Resolver` for `Any` expansion; defaults to `protoregistry.GlobalTypes`.
  - internal `allowInvalidUTF8` used by debug-style `Format`.
- Central path: `MarshalOptions.marshal`.
- Deterministic field ordering via `order.RangeFields(...IndexNameFieldOrder)` and map key ordering via `order.RangeEntries(...GenericKeyOrder)`.
- `marshalAny` attempts expanded Any output (`[type_url] { ... }`), with rollback via encoder snapshot if expansion fails.
- `marshalUnknown` emits unknown wire fields in numeric/hex/text forms.

**Dependencies**
- Reflection/proto APIs: `protoreflect`, `proto`, `protoregistry`.
- Internal text encoder/order/helpers: `internal/encoding/text`, `internal/order`, `genid`, `strs`.
- Wire parsing for unknown fields: `encoding/protowire`.

**Integration role**
- Write-side pair for `decode.go`; used for human-readable dumps, config-like outputs, and tests.
- `Format` is explicitly non-stable/human-oriented and relaxes checks (`AllowPartial`, unknown emission, invalid UTF-8 allowance).

**Risks / edge behavior**
- Output stability is intentionally not guaranteed across builds.
- `EmitUnknown` may generate text that default unmarshal rejects (notably numeric field names).
- If `Any` expansion fails (resolver/unmarshal/marshal issue), code silently falls back to regular Any fields.
- Invalid UTF-8 in strings is rejected unless using `Format` path or internal override.

**Study notes**
- Key for understanding round-trip caveats: unknown emission, Any expansion fallback, and strict-vs-debug option differences.
- Snapshot/reset pattern in `marshalAny` is a useful transactional encoding technique.

