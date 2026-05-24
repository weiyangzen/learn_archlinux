# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/cryptobyte/builder.go

Source group: `group-028066-a965378fe986`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/cryptobyte/asn1.go`

**Purpose**
- ASN.1 DER layer on top of `cryptobyte.Builder` and `cryptobyte.String`.
- Provides typed encode/decode helpers for INTEGER, ENUM, OID, BOOLEAN, NULL, BIT STRING, OCTET STRING, UTCTime, GeneralizedTime, and generic ASN.1 element reads.

**Important symbols / behavior**
- Builder side: `AddASN1*` family, `AddASN1(tag, f)`, `MarshalASN1`.
- Parser side: `ReadASN1*`, `ReadAnyASN1`, `ReadAnyASN1Element`, `ReadOptionalASN1*`, `PeekASN1Tag`, `SkipASN1`.
- Canonicality checks:
- `checkASN1Integer` rejects non-minimal INTEGER encoding.
- `readASN1` enforces DER length minimality (short vs long form, no leading zero in long form).
- High-tag-number form (`tag & 0x1f == 0x1f`) is rejected on both encode/decode.
- Time handling:
- UTCTime encode restricted to 1950-2049.
- Decode accepts second precision and fallback minute precision.
- GeneralizedTime encode restricted to year 0-9999 and decode checks round-trip formatting.
- OID handling:
- `isValidOID` validates first arcs and non-negative arcs.
- Base-128 varint parsing/encoding via `readBase128Int` / `addBase128Int`.

**Dependencies**
- Internal: `Builder` and `String` core primitives from same package.
- External: `encoding/asn1` types (`ObjectIdentifier`, `BitString`, `Marshal`), `math/big`, `time`, `reflect`, `fmt`, and ASN.1 tag constants from `golang.org/x/crypto/cryptobyte/asn1`.

**Integration role**
- This is the high-level DER codec surface used by callers that need strict, low-level ASN.1 handling (common in crypto/x509/TLS-adjacent parsing and marshaling).
- Sits on top of generic byte parsing/building from `string.go` and `builder.go`.

**Risks / edge cases**
- Reflection-based `ReadASN1Integer(out interface{})` and optional integer default path can panic on wrong `out/defaultValue` type combinations.
- `ReadASN1BitString` returns backing slices; consumers must treat lifetime/immutability carefully.
- High-tag-number ASN.1 elements are unsupported.
- Some permissiveness for UTCTime minute precision may accept non-strict encodings relative to strict profiles.
- `MarshalASN1` note: struct embedding/tag metadata caveat can surprise callers.

**Study notes**
- Read `readASN1` and `flushChild` together to understand DER length rules end-to-end.
- Trace signed integer two’s-complement logic in `AddASN1BigInt` and `readASN1BigInt`.
- Optional-field helpers (`ReadOptionalASN1*`) are key for parsing explicitly tagged X.509-like structures.

---

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/cryptobyte/builder.go`

**Purpose**
- Core byte-construction engine for fixed-width values and nested length-prefixed structures.
- Supports dynamic or fixed-size buffer modes, with deferred length finalization via continuations.

**Important symbols / behavior**
- Core type: `Builder` fields track error state, output slice, pending child builder, and pending length metadata.
- Constructors: `NewBuilder`, `NewFixedBuilder`.
- Output/error: `Bytes()`, `BytesOrPanic()`, `SetError`.
- Primitive appenders: `AddUint{8,16,24,32,48,64}`, `AddBytes`.
- Nested encoding:
- `BuilderContinuation` callback API.
- `AddUint{8,16,24,32}LengthPrefixed`.
- `addLengthPrefixed` creates child builder and reserves prefix bytes.
- `flushChild` computes actual child length and patches prefix.
- ASN.1-specific path in `flushChild` rewrites reserved single-byte length into DER short/long form.
- Error/panic model:
- `BuildError` panic is recovered and converted to `b.err`.
- Other panics propagate.
- Safety checks in `add` and `Unwrite` prevent parent writes during active child and detect overflow/misuse.
- `MarshalingValue` + `AddValue` integration hook for custom marshaling logic.

**Dependencies**
- Standard library only: `errors`, `fmt`.
- Used heavily by `asn1.go` for DER object assembly.

**Integration role**
- Foundation for all encoded message construction in `cryptobyte`.
- Enables caller code to build nested binary protocols without precomputing lengths.

**Risks / edge cases**
- Misusing continuation lifetime (keeping child reference after callback) is invalid and can cause subtle corruption/panics.
- Fixed-size builders fail if append would exceed capacity; callers must check `Bytes()` errors.
- Panics intentionally guard internal invariants (`child pending`, invalid unwrite, fixed-buffer reallocation).
- Length overflow and too-large pending child lengths are explicitly error paths.

**Study notes**
- `addLengthPrefixed -> callContinuation -> flushChild` is the core flow to memorize.
- The `inContinuation` shared flag prevents nested recover wrappers from interfering.
- Compare generic length-prefix patching vs ASN.1-specific variable-length patching for design pattern reuse.

---

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/cryptobyte/string.go`

**Purpose**
- Core parser primitive: mutable cursor over `[]byte` with helpers for fixed-width integers, length-prefixed fields, and byte extraction.

**Important symbols / behavior**
- Type `String []byte` with destructive reads (advances in place).
- Low-level cursor: `read(n)`, `Skip(n)`, `Empty()`.
- Integer readers: `ReadUint{8,16,24,32,48,64}` (big-endian).
- Length-prefixed readers:
- Internal `readLengthPrefixed(lenLen, outChild)`.
- Public `ReadUint{8,16,24}LengthPrefixed`.
- Byte extraction:
- `ReadBytes(out, n)` returns slice view.
- `CopyBytes(out)` copies into caller buffer.
- `readUnsigned` helper for up-to-32-bit unsigned integer assembly.

**Dependencies**
- No imports; minimal standalone parsing substrate.
- Extended by ASN.1 parser logic in `asn1.go`.

**Integration role**
- Base parsing layer for binary protocol decoding across package.
- `asn1.go` builds DER semantics on top of these cursor operations.

**Risks / edge cases**
- `ReadBytes` returns alias to underlying data; downstream mutation can affect shared buffers.
- API relies on caller checking boolean returns after each read; missed checks can cause silent parse drift.
- `readLengthPrefixed` trusts declared length after bounds checks; protocol-level validation is caller responsibility.
- Mutating cursor semantics (`*String`) can be error-prone if callers unintentionally copy/value-pass state.

**Study notes**
- Understand `String` as a stateful cursor, not immutable byte string.
- Prefer `CopyBytes` when ownership/isolation is needed.
- When studying higher-level parsers, map every field read to one of these primitives first, then apply semantic validation layers.

