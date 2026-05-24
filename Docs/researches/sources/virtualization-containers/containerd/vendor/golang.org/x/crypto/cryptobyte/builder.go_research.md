# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/cryptobyte/builder.go

Source group: `group-029107-9c50d086175d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/cryptobyte/asn1.go`

**Purpose**
- Implements ASN.1 DER encode/decode helpers on top of `cryptobyte.Builder` and `cryptobyte.String`.
- Covers common ASN.1 primitives used by crypto protocols: `INTEGER`, `ENUM`, `BOOLEAN`, `NULL`, `BIT STRING`, `OCTET STRING`, `OBJECT IDENTIFIER`, `UTCTime`, `GeneralizedTime`, and generic element readers.

**Important symbols / behavior**
- Builder side: `AddASN1*` family, `AddASN1(tag, continuation)`, `MarshalASN1`.
- Parser side: `ReadASN1*`, `ReadAnyASN1`, `ReadAnyASN1Element`, `ReadOptionalASN1*`, `PeekASN1Tag`, `SkipASN1`.
- Strict DER checks are centralized in helpers:
  - `checkASN1Integer` enforces minimal INTEGER encoding.
  - `readASN1` enforces low-tag-number only (`tag < 31`) and DER length minimality.
  - `readBase128Int` enforces canonical OID subidentifier form.
- Time handling:
  - `UTCTime` encode constrained to years `1950..2049`.
  - `GeneralizedTime` encode constrained to `0000..9999`.
  - `ReadASN1UTCTime` supports second precision plus fallback minute precision parsing.
- INTEGER conversions:
  - Signed/unsigned bounds checked (`asn1Signed`, `asn1Unsigned`).
  - `[]byte` decode path rejects negative values.
  - `big.Int` paths perform two’s-complement conversion for negatives.

**Dependencies**
- Stdlib: `encoding/asn1`, `fmt`, `math/big`, `reflect`, `time`.
- Internal tag constants: `golang.org/x/crypto/cryptobyte/asn1`.
- Relies on core `Builder` and `String` mechanics from sibling files.

**Integration role**
- This is the ASN.1 layer for higher-level crypto parsing/serialization in vendored `x/crypto`.
- Containerd consumes this transitively via vendored dependencies; correctness here impacts cert, signature, and protocol structure handling.

**Risks / edge cases**
- High-tag-number ASN.1 is intentionally unsupported; inputs using it fail.
- `ReadASN1Integer(out interface{})` panics on unsupported `out` type (caller discipline required).
- `ReadASN1UTCTime` accepts a non-X.509-compatible minute-precision fallback; potential interoperability variance.
- `ReadASN1BitStringAsBytes` requires zero unused bits; non-byte-aligned BIT STRINGs are rejected.
- `MarshalASN1` note: struct-embedded tag metadata can be lost in certain uses.

**Study notes**
- Good file to map DER canonicality rules in practice (minimal length/int encoding, canonical base-128).
- Track `skipHeader` flow in `readASN1` to understand difference between “content-only” and “full element” APIs.
- Optional-field helpers show explicit-tag parsing patterns commonly reused in ASN.1 protocol code.

---

## `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/cryptobyte/builder.go`

**Purpose**
- Provides mutable binary message construction with support for fixed-width fields and deferred length-prefixed children.
- Designed for nested binary formats (TLS-style prefixes and ASN.1 through shared machinery).

**Important symbols / behavior**
- Core type: `Builder` with error-latching (`err`) and output buffer (`result`).
- Constructors:
  - `NewBuilder` (growable buffer).
  - `NewFixedBuilder` (capacity-bounded buffer, no reallocation allowed).
- Primitive appenders: `AddUint{8,16,24,32,48,64}`, `AddBytes`.
- Length-prefixed APIs: `AddUint{8,16,24,32}LengthPrefixed`, internally `addLengthPrefixed`.
- Continuation model: `BuilderContinuation` plus panic-recovery contract via `BuildError`.
- `flushChild` finalizes child lengths, including ASN.1 dynamic length-width rewrite when `pendingIsASN1` is true.
- `Unwrite(n)` supports rollback of direct writes with strict safety checks.
- Extensibility: `MarshalingValue` + `AddValue`.

**Dependencies**
- Stdlib only: `errors`, `fmt`.
- Indirectly coupled with ASN.1 encoder (`asn1.go`) via `addLengthPrefixed(..., isASN1=true, ...)`.

**Integration role**
- Foundational serializer for this package; all higher-level binary/ASN.1 builders depend on these invariants.
- Handles nested child lifecycle and prefix patching so callers avoid manual length bookkeeping.

**Risks / edge cases**
- Writing while a child is pending panics (`attempted write while child is pending`).
- Misuse of child builder outside continuation lifetime is unsafe by contract.
- Fixed-size mode errors if capacity exceeded; additionally panics if continuation reallocates fixed buffer.
- Prefix overflow surfaces as latched errors; callers must check `Bytes()` result.
- `BuildError` is special-cased; other panics propagate.

**Study notes**
- `flushChild` is the critical path: understand offset/pendingLenLen math and ASN.1 length expansion logic.
- Error model is “sticky”; after first error, subsequent writes no-op.
- Compare growable vs fixed builder behaviors to reason about memory and safety in constrained contexts.

---

## `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/cryptobyte/string.go`

**Purpose**
- Implements incremental binary parser `String` over `[]byte` with consume-on-read semantics.
- Supplies fixed-width integer decoding, generic byte extraction, and fixed-size length-prefixed child extraction.

**Important symbols / behavior**
- Core primitive: `read(n)` returns next slice and advances cursor (or `nil` on failure).
- Integer readers: `ReadUint{8,16,24,32,48,64}` big-endian decoding.
- Length-prefix parser: `readLengthPrefixed(lenLen, outChild)` used by `ReadUint{8,16,24}LengthPrefixed`.
- Raw byte methods:
  - `ReadBytes(out, n)` returns shared subslice.
  - `CopyBytes(out)` copies into caller buffer.
- Utilities: `Skip(n)`, `Empty()`.
- Internal helper `readUnsigned(out *uint32, length int)` used by ASN.1 length decoding in `asn1.go`.

**Dependencies**
- No imports; pure byte-slice logic.
- Strongly integrated with `asn1.go` as its low-level cursor/byte reading substrate.

**Integration role**
- Base parser abstraction consumed by higher-level decoders (especially ASN.1 and other structured binary formats).
- Encapsulates bounds checks and cursor movement to reduce duplicated parsing logic.

**Risks / edge cases**
- `ReadBytes` exposes underlying memory; caller mutations can affect original buffer-backed views.
- Length-prefixed reads rely on provided prefix size and can fail cleanly on truncation.
- No semantic validation beyond bounds/endian decoding; higher layers must enforce format rules.

**Study notes**
- This file is intentionally minimal; correctness depends on consistent use of boolean return values.
- Distinguish “borrowed slice” (`ReadBytes`) vs “copied bytes” (`CopyBytes`) when analyzing mutation safety.
- Useful as a reusable cursor pattern for other binary parsers.

