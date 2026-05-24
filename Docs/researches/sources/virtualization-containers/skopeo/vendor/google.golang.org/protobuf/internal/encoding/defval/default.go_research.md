# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/encoding/defval/default.go

Source group: `group-037753-b03e99c0b2d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/google.golang.org/protobuf/internal/encoding/defval/default.go`

**Purpose**
- Implements default-value text conversion for protobuf fields.
- Bridges two wire/text conventions:
  - `Descriptor`: `FieldDescriptorProto.default_value` style (protoc descriptor text)
  - `GoTag`: legacy Go struct tag style

**Important symbols / behavior**
- `type Format int` with `Descriptor` and `GoTag`.
- `Unmarshal(s, k, evs, f)`:
  - Parses `s` into `protoreflect.Value` by `protoreflect.Kind`.
  - Handles format-specific differences:
    - Bool: `1/0` (`GoTag`) vs `true/false` (`Descriptor`)
    - Enum: numeric (`GoTag`) vs enum identifier (`Descriptor`)
  - Float special tokens: `-inf`, `inf`, `nan`.
  - `StringKind`: returned as-is (assumes already unescaped upstream).
  - `BytesKind`: uses C-style unescaping via internal text parser.
- `Marshal(v, ev, k, f)`:
  - Reverse of `Unmarshal`, including enum format split and float specials.
  - `BytesKind`: C-escapes bytes, matching protoc `CEscape` behavior.
- Helpers:
  - `unmarshalBytes`: wraps raw bytes string in quotes and uses `ptext.UnmarshalString`.
  - `marshalBytes`: explicit escaping for control chars, quotes, backslash, and octal for non-printable bytes.

**Dependencies**
- Stdlib: `fmt`, `math`, `strconv`.
- Internal protobuf packages:
  - `internal/encoding/text` for byte-string unescaping.
  - `internal/errors` for formatted errors.
  - `reflect/protoreflect` for typed protobuf value/kind descriptors.

**Integration role**
- Core adapter between descriptor defaults / Go-tag defaults and runtime reflective values.
- Used where protobuf metadata defaults need round-trip parse/format consistency with protoc and historical Go behavior.

**Risks / edge cases**
- `Marshal` enum in `Descriptor` mode calls `ev.Name()`; a missing/`nil` enum descriptor would fail at runtime.
- Float token handling is lowercase-specific (`inf`, `nan`); variant spellings won’t parse.
- `StringKind` bypasses unescaping, so correctness depends on caller providing already-decoded text.
- Enum parsing fails if enum number/name not found in `evs`, even if lexical parse succeeds.
- Non-printable bytes always octal-escaped; output is protoc-compatible but not minimal.

**Study notes**
- This file is primarily compatibility glue: semantic value conversion + format quirks.
- The most important distinction to remember is `Format`-dependent bool/enum handling.
- Byte escaping logic is intentionally protoc-aligned, not generic Go string escaping.

