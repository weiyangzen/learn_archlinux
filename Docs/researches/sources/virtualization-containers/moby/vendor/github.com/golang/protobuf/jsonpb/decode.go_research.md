# Research: sources/virtualization-containers/moby/vendor/github.com/golang/protobuf/jsonpb/decode.go

Source group: `group-033406-35ae923205d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/golang/protobuf/jsonpb/decode.go`

**Purpose**
- Implements legacy `jsonpb` JSON-to-protobuf decoding for `github.com/golang/protobuf` messages, with reflection-based handling and special cases for well-known types.

**Important symbols / configuration**
- `Unmarshaler`:
  - `AllowUnknownFields`: tolerate unknown JSON keys.
  - `AnyResolver`: custom resolver for `google.protobuf.Any`.
- Entry points: `UnmarshalNext`, `Unmarshal`, `UnmarshalString`.
- Extension hook: `JSONPBUnmarshaler` (deprecated custom decode path).
- Feature flag: `const wrapJSONUnmarshalV2 = false` (v2 `protojson` bridge is compiled out by default).
- Core internals:
  - `unmarshalMessage(...)` handles message/object and well-known type dispatch.
  - `unmarshalValue(...)` handles list/map/singular routing.
  - `unmarshalSingularValue(...)` handles scalar/enum/message decode.
- Compatibility helpers:
  - `trimQuote` (intentionally incorrect legacy behavior).
  - top-level `"null"` treated as no-op for most messages (compat quirk).

**Dependencies**
- Stdlib: `encoding/json`, `time`, `strconv`, `reflect`, `math`, etc.
- Protobuf APIs:
  - v1: `github.com/golang/protobuf/proto`
  - v2 reflection/runtime: `google.golang.org/protobuf/{proto,encoding/protojson,reflect/...}`.
- Global registries: `protoregistry.GlobalTypes` for Any/extension lookups.

**Integration role**
- Decode layer used by legacy vendored consumers expecting `jsonpb` semantics (not strict modern `protojson` behavior).
- Bridges old message interfaces and newer protoreflect descriptors.
- Enforces message initialization via `protoV2.CheckInitialized` after decode.

**Risks / edge cases**
- Behavioral divergence from protobuf JSON spec due to legacy compatibility (`trimQuote`, null no-op, merge semantics comments).
- Unknown-field behavior depends on flag; default strict failure.
- `Any`/extension resolution depends on global registry unless custom resolver is supplied.
- Potential ambiguity when both proto field name and JSON name appear; later check overwrites `raw`.
- Non-finite float strings (`"NaN"`, `"Infinity"`) accepted.
- Deprecated custom unmarshaler path can bypass reflection expectations.

**Study notes**
- Track the well-known-type switch first (`Any`, wrappers, `Duration`, `Timestamp`, `Struct/Value/ListValue`) to understand most special behavior.
- Compare this file against `protojson.UnmarshalOptions` to identify migration incompatibilities.
- For bug triage, inspect null-handling conditions:
  - regular fields skip on `null` except singular `google.protobuf.Value` and custom unmarshaler cases.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/golang/protobuf/jsonpb/encode.go`

**Purpose**
- Implements legacy `jsonpb` protobuf-to-JSON encoding with formatting options, well-known type mappings, map-key sorting, and proto2 extension emission.

**Important symbols / configuration**
- `Marshaler` options:
  - `OrigName`, `EnumsAsInts`, `EmitDefaults`, `Indent`, `AnyResolver`.
- Extension hook: `JSONPBMarshaler` (deprecated custom encode path).
- Feature flag: `const wrapJSONMarshalV2 = false` (v2 `protojson` path disabled by default).
- Main flow:
  - `Marshal` / `MarshalToString` -> `marshal`.
  - `jsonWriter.marshalMessage` recursively emits JSON.
- Key routines:
  - `marshalAny` for `google.protobuf.Any`.
  - `marshalField`, `marshalValue`, `marshalSingularValue`.
  - `marshalTypeURL` inserts `"@type"`.

**Dependencies**
- Stdlib: `encoding/json`, `sort`, `time`, `strconv`, `math`.
- Protobuf APIs:
  - v1 proto interface + v2 reflection/check/unmarshal helpers.
  - `protoregistry.GlobalTypes` for `Any` resolution.
- Uses `CheckInitialized` before output to reject unset required fields.

**Integration role**
- Canonical legacy encoder for vendored code requiring `jsonpb` output conventions.
- Handles deterministic-ish map ordering (sorted keys), extension rendering (`"[full.name]"`), and Any embedding rules.

**Risks / edge cases**
- Legacy output differences vs `protojson` (field defaults/null choices, extension formatting, 64-bit integers emitted as strings).
- Numeric edge cases:
  - floats emit `"NaN"` / `"±Infinity"` strings.
  - `Duration` and `Timestamp` perform strict range/sign checks and may error.
- Any decode+re-encode path requires resolvable type URL and valid embedded wire bytes.
- Deprecated custom marshaler can return invalid JSON; code validates when wrapping in Any.

**Study notes**
- Understand value formatting precedence in `marshalSingularValue` (invalid/null, message, enum, float specials, int64/uint64-as-string, generic JSON marshal).
- Review `EmitDefaults` behavior carefully: proto2 scalars and singular messages can become explicit `null`.
- If migrating, test snapshots around Any, extensions, and int64 fields first.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/golang/protobuf/jsonpb/json.go`

**Purpose**
- Shared support definitions for legacy `jsonpb`: resolver interfaces/adapters and small reflection helpers.

**Important symbols / configuration**
- `AnyResolver` interface: `Resolve(typeURL string) (proto.Message, error)`.
- `anyResolver` adapter: implements resolver methods expected by v2 `protojson` options.
- Helper functions:
  - `wellKnownType(...)` identifies supported `google.protobuf` WKTs.
  - `isMessageSet(...)` detects proto2 MessageSet descriptors.

**Dependencies**
- `github.com/golang/protobuf/proto` (v1 message type).
- v2 reflection/runtime packages:
  - `protoreflect`, `protoregistry`, `protoimpl`.

**Integration role**
- Glue between user-supplied Any resolvers and protobuf v2 resolver interfaces.
- Centralizes WKT classification used by both encoder and decoder switches.

**Risks / edge cases**
- `wellKnownType` is whitelist-based; unsupported/new WKTs won’t get special mapping.
- `FindMessageByName` delegates to URL path (`string(message)`), which assumes resolver can handle that form.
- Extension lookup methods always use global registry, even with custom Any resolver.

**Study notes**
- This file is low-complexity but high-leverage: WKT classification drives many encode/decode branches.
- When debugging Any resolution mismatches, inspect both `Resolve` implementation and adapter behavior here.

