# Research: sources/virtualization-containers/moby/vendor/github.com/go-openapi/strfmt/internal/bsonlite/codec.go

Source group: `group-033343-7756abcdce5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/go-openapi/strfmt/internal/bsonlite/codec.go`

- **Purpose**
  - Defines the minimal BSON codec contract used by `strfmt` for a very narrow document shape: `{"data": value}`.
  - Exposes a replaceable global codec (`C`) so downstream can swap in a real MongoDB-driver-backed implementation.

- **Important symbols / configuration**
  - `type Codec interface { MarshalDoc(any) ([]byte,error); UnmarshalDoc([]byte) (any,error) }`
  - Global `var C Codec = liteCodec{}` and `Replace(c Codec)`; comment explicitly says not intended for concurrent replacement.
  - BSON type constants: `TypeString`, `TypeObjectID`, `TypeDateTime`, `TypeNull`.
  - `ObjectIDSize = 12`.
  - Time conversion helpers:
    - `DateTimeToMillis(time.Time) int64`
    - `MillisToTime(int64) time.Time`

- **Dependencies**
  - Only Go stdlib `time`.
  - Contract is designed for compatibility with MongoDB Go driver v2 wire expectations, but without importing that driver.

- **Integration role**
  - Acts as the stable API surface for vendored `strfmt` BSON handling.
  - `enable/mongodb` can call `Replace` during init to redirect all BSON encode/decode behavior package-wide.

- **Risks / limitations**
  - Global mutable codec (`C`) is process-wide state; replacement timing/order can cause surprising behavior in complex init paths.
  - Intentionally narrow scope; not a general BSON API.
  - Millisecond conversion truncates sub-millisecond precision (expected for BSON datetime).

- **Study notes**
  - Verify all call sites assume only `string`, `time.Time`, `[12]byte`, or `nil` payloads.
  - Check initialization flow to confirm `Replace` cannot race with runtime usage.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/go-openapi/strfmt/internal/bsonlite/lite.go`

- **Purpose**
  - Implements `liteCodec`: a hand-rolled BSON encoder/decoder for one constrained pattern used by `strfmt`.

- **Important symbols / behavior**
  - `liteCodec.MarshalDoc` supports only:
    - `string` -> `marshalStringDoc`
    - `time.Time` -> `marshalDateTimeDoc`
    - `[ObjectIDSize]byte` -> `marshalObjectIDDoc`
  - `liteCodec.UnmarshalDoc` delegates to `unmarshalDoc`.
  - Fixed key constant `dataKey = "data\x00"`.
  - Parsing helpers:
    - `unmarshalDoc(raw []byte)` validates declared doc size, iterates elements, returns first `"data"` value.
    - `readValue(typeByte, raw, pos)` supports `String`, `ObjectID`, `DateTime`, `Null`; others error.
  - Error sentinels: `errDocTooShort`, `errDocSize`, `errNoTerminator`, `errTruncated`, `errDataNotFound`, `errUnsupportedType`.

- **Dependencies**
  - Go stdlib: `encoding/binary`, `errors`, `fmt`, `time`.
  - Uses constants/converters from `codec.go` (`Type*`, `ObjectIDSize`, `DateTimeToMillis`, `MillisToTime`).

- **Integration role**
  - Default runtime implementation behind global `bsonlite.C`.
  - Provides backward-compatible behavior without requiring MongoDB driver dependency in this vendored path.

- **Risks / limitations**
  - Strictly non-general BSON: unsupported types fail decode; marshal rejects most Go types.
  - Decoder returns as soon as `"data"` found; it does not fully validate remaining trailing elements.
  - No explicit check that final document byte is `0x00`; relies on size/loop bounds.
  - String decode trusts declared length and slices `strLen-1` without verifying terminator byte content (accepts malformed-but-sized strings).
  - Unknown/unsupported type in earlier non-`data` field can abort before later valid `"data"` field.

- **Study notes**
  - Add/inspect tests for malformed BSON edge cases (bad terminators, extra trailing bytes, unsupported pre-`data` fields).
  - Compare behavior against official driver for negative/edge datetime values and null handling (`TypeNull` returns `nil`).

