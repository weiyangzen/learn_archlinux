# Research: sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/json/decoder_util.go

Source group: `group-033032-fce791774854`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/json/array.go`
- **Purpose**: Stateful writer for JSON arrays using streaming-style construction (`[` + elements + `]`).
- **Important symbols/config**: `Array{w, writeComma, scratch}`, `newArray`, `Value()`, `Close()`. `writeComma` gates delimiter insertion.
- **Dependencies**: `bytes.Buffer`; package constants (`leftBracket`, `rightBracket`, `comma`); `newValue` for nested element encoding.
- **Integration role**: Returned from `Value.Array()`; used by protocol serializers to emit list/tuple-like payload members.
- **Risks**: No structural enforcement (caller must call `Close()`); easy to produce malformed JSON if methods are misordered; not concurrency-safe.
- **Study notes**: `Value()` returns a fresh `Value` bound to shared buffer/scratch for low allocation chaining.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/json/constants.go`
- **Purpose**: Central token constants for JSON punctuation and `null`.
- **Important symbols/config**: runes for braces/brackets/comma/quote/colon; `null = "null"`.
- **Dependencies**: None.
- **Integration role**: Shared by object/array/value encoders to avoid literal duplication and keep emitted tokens consistent.
- **Risks**: Minimal; incorrect constant edits would globally corrupt output formatting.
- **Study notes**: Small but foundational; read first when tracing write paths.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/json/decoder_util.go`
- **Purpose**: Helpers for unknown-field handling during decode: either skip (`DiscardUnknownField`) or retain raw-equivalent bytes (`CollectUnknownField`).
- **Important symbols/config**: Recursive descent over `decoder.Token()`/`decoder.More()`; `collectUnknownField`, `collectUnknownArray`, `collectUnknownObject`.
- **Dependencies**: stdlib `encoding/json`, `bytes`, `io`, `fmt`.
- **Integration role**: Supports forward compatibility in Smithy-generated deserializers when encountering unexpected members.
- **Risks**: Deeply nested JSON can recurse deeply; `CollectUnknownField` re-encodes via `json.Encoder.Encode` (adds trailing newline); object collection uses `map[string]interface{}` (key order not preserved).
- **Study notes**: `DiscardUnknownField` intentionally separate from collection path to avoid allocation overhead.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/json/encoder.go`
- **Purpose**: Root JSON builder exposing a top-level `Value` plus output accessors.
- **Important symbols/config**: `Encoder{w, Value}`, `NewEncoder()` initializes `bytes.Buffer` and 64-byte shared scratch, `String()`, `Bytes()`.
- **Dependencies**: `bytes`; internal `newValue`.
- **Integration role**: Entry point for generated serializers to construct complete JSON documents fluently.
- **Risks**: `Bytes()` exposes underlying mutable slice; lifecycle discipline required to avoid accidental mutation races.
- **Study notes**: Embedding `Value` enables direct calls like `enc.Object()`/`enc.String(...)` at root.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/json/escape.go`
- **Purpose**: Custom JSON string escaping logic (derived from Go stdlib) for controlled, allocation-conscious output.
- **Important symbols/config**: `safeSet` ASCII allowlist, `hex`, `escapeStringBytes`.
- **Dependencies**: `bytes`, `unicode/utf8`.
- **Integration role**: Used by object key/value string emission to ensure valid and safe JSON escaping behavior.
- **Risks**: Forked-from-stdlib code can drift from modern stdlib fixes/perf/security updates; correctness depends on maintaining edge-case handling (invalid UTF-8, U+2028/U+2029).
- **Study notes**: Escapes control chars, quotes, backslashes; replaces invalid UTF-8 with `\ufffd`; always emits quoted output.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/json/object.go`
- **Purpose**: Stateful writer for JSON objects (`{ key:value, ... }`).
- **Important symbols/config**: `Object{w, writeComma, scratch}`, `newObject`, `writeKey`, `Key(name)`, `Close()`.
- **Dependencies**: `bytes.Buffer`; `escapeStringBytes`; constants (`leftBrace`, `rightBrace`, `comma`, `colon`); `newValue`.
- **Integration role**: Returned from `Value.Object()` to encode structured members in Smithy request/response payloads.
- **Risks**: Caller must balance open/close and provide values after keys; misuse can emit invalid JSON; no duplicate-key prevention.
- **Study notes**: Keys are always escaped via `escapeStringBytes`, then `:` written, then value encoder returned for immediate chaining.

### `sources/virtualization-containers/moby/vendor/github.com/aws/smithy-go/encoding/json/value.go`
- **Purpose**: Core primitive/composite JSON value encoder with low-allocation numeric/string/byte helpers.
- **Important symbols/config**: `Value{w, scratch}`; numeric encoders (`Long`, `ULong`, `Float`, `Double`, `BigInteger`, `BigDecimal`); structural creators (`Array`, `Object`); `Null`, `Write`, `Base64EncodeBytes`; helper `encodeByteSlice`.
- **Dependencies**: `bytes`, `encoding/base64`, `math/big`, `strconv`, `github.com/aws/smithy-go/encoding` (`EncodeFloat`).
- **Integration role**: Main API used by generated Smithy serializers to emit all JSON scalar and nested types consistently.
- **Risks**: `Write([]byte)` bypasses safety/escaping and can break JSON if misused; shared scratch/buffer not goroutine-safe; `BigDecimal` formatting (`Text('e', -1)`) may not match all consumer expectations.
- **Study notes**: Scratch reuse minimizes allocations for number/bool formatting; base64 path optimizes by size tiers (`scratch`, temp alloc, streaming encoder).

