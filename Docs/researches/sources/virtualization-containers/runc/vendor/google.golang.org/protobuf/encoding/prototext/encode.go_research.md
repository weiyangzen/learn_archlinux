# Research: sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/encoding/prototext/encode.go

Source group: `group-037172-4f32a6786d97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/encoding/prototext/decode.go`

**Purpose**
- Implements textproto -> `proto.Message` parsing for protobuf v2 API (`Unmarshal`, `UnmarshalOptions`).
- Handles regular messages plus special logic for `google.protobuf.Any`, maps, lists, scalars, extensions, unknown-field skipping, and error reporting with line/column.

**Important symbols / configuration**
- `UnmarshalOptions`:
  - `AllowPartial`: skip required-field initialization check.
  - `DiscardUnknown`: ignore unresolved/invalid fields (including map-entry unknowns).
  - `Resolver`: type/extension lookup (defaults to `protoregistry.GlobalTypes`).
- Central pipeline: `unmarshal` -> `decoder.unmarshalMessage`.
- Strict behaviors:
  - Rejects proto1 MessageSet unless legacy flag allows.
  - Rejects field-number form for known fields (`cannot specify field by number`).
  - Enforces oneof uniqueness and non-repeated scalar/message singular uniqueness.
  - UTF-8 validation for strings when `strs.EnforceUTF8(fd)` is true.
- `Any` handling:
  - Supports non-expanded (`type_url`, `value`) and expanded (`[type/url] { ... }`) forms.
  - Expanded form resolves message type and marshals embedded message bytes deterministically.

**Dependencies**
- Internal tokenizer/parser: `internal/encoding/text`.
- Reflection descriptors and registries: `protoreflect`, `protoregistry`.
- Type metadata/constants: `genid`, `messageset`, `flags`.
- Utility/state: `set.Ints`, `strs`, `errors`.
- Binary marshal for expanded Any payload: `proto.MarshalOptions`.

**Integration role**
- Serves as the canonical text decoding path for this vendored protobuf runtime.
- Upstream-facing API is small (`Unmarshal`, `UnmarshalOptions.Unmarshal`), with most behavior inside `decoder` methods.

**Risks / edge cases**
- `DiscardUnknown` can hide schema drift and malformed input by skipping values.
- Field-number textual inputs are intentionally rejected, which may surprise tooling that emits numeric tags.
- Expanded `Any` depends on resolver completeness; missing type registrations fail parse.
- Unknown-skipping logic is permissive for list contents (C++ compatibility), so type mismatches in skipped unknown data are not validated.

**Study notes**
- If behavior differences appear, inspect `internal/encoding/text` tokenization/separator rules first.
- Compare `skipValue` semantics with C++ TextFormat unknown-field behavior for interoperability assumptions.

---

### FILE: `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/encoding/prototext/doc.go`

**Purpose**
- Package doc stub: declares `prototext` package responsibility (marshal/unmarshal protobuf text format).

**Important symbols / configuration**
- No executable logic; only package-level documentation comment.

**Dependencies**
- None beyond package declaration.

**Integration role**
- Entry-point documentation for Go tooling (`godoc`) in vendored protobuf text codec package.

**Risks / edge cases**
- None in code terms.

**Study notes**
- Actual behavior is defined in `encode.go` and `decode.go`; this file is purely descriptive.

---

### FILE: `sources/virtualization-containers/runc/vendor/google.golang.org/protobuf/encoding/prototext/encode.go`

**Purpose**
- Implements `proto.Message` -> textproto encoding (`Marshal`, `Format`, `MarshalOptions`, `MarshalAppend`).
- Supports deterministic field traversal for known fields/maps and optional unknown-field emission.

**Important symbols / configuration**
- `MarshalOptions`:
  - Formatting: `Multiline`, `Indent`, `EmitASCII`.
  - Validation/policy: `AllowPartial`, `EmitUnknown`.
  - Type resolution for `Any`: `Resolver` (defaults to `protoregistry.GlobalTypes`).
  - Internal `allowInvalidUTF8` used by debug-style `Format`.
- `Format` is explicitly non-stable, human-oriented, and forces permissive settings (`AllowPartial`, `EmitUnknown`, invalid UTF-8 allowed).
- `marshalMessage`:
  - Rejects proto1 MessageSet unless legacy mode.
  - Attempts `Any` expanded output (`[type_url] { ... }`); falls back to regular message form on failure.
- Ordering:
  - Known fields via `order.RangeFields(...IndexNameFieldOrder...)`.
  - Map entries via `order.GenericKeyOrder`.
- Unknown fields:
  - Parsed from wire bytes (`protowire`) and emitted as numeric field names; includes group recursion.

**Dependencies**
- Internal text encoder: `internal/encoding/text`.
- Reflection and registries: `protoreflect`, `protoregistry`.
- Ordering helpers: `internal/order`.
- Wire decoding for unknown fields: `encoding/protowire`.
- Metadata/constants: `genid`, `messageset`, `flags`, `strs`.

**Integration role**
- Canonical text-format serializer paired with `decode.go`.
- Provides both API-level marshal and debug-friendly formatter used by callers that need human-readable protobuf output.

**Risks / edge cases**
- Output stability is not guaranteed across builds; unsafe for golden/protocol-stable artifacts.
- `EmitUnknown` may produce text that parser cannot reliably round-trip (explicitly documented).
- `Any` expansion is best-effort; resolver or payload decode failure silently downgrades to regular Any fields.
- Invalid UTF-8 in strings errors during normal marshal unless using `Format` path.

**Study notes**
- For reproducibility-sensitive workflows, review whether field ordering guarantees here are sufficient versus documented non-stability.
- Check caller expectations around `Format` vs `Marshal`; they differ materially in strictness and unknown handling.

