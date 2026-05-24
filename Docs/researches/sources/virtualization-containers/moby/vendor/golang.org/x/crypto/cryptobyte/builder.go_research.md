# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/cryptobyte/builder.go

Source group: `group-034240-766276edae65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/cryptobyte/asn1.go`

**Purpose**
- Adds ASN.1 DER encode/decode support on top of `cryptobyte.Builder` and `cryptobyte.String`.
- Covers common ASN.1 primitives (INTEGER, ENUM, OID, BOOLEAN, NULL, OCTET STRING, BIT STRING, UTCTime, GeneralizedTime) plus optional/explicit-tag helpers.

**Important symbols / configuration**
- Builder APIs: `AddASN1*` family (`AddASN1Int64`, `AddASN1BigInt`, `AddASN1ObjectIdentifier`, `AddASN1UTCTime`, etc.), core `AddASN1(tag, continuation)`.
- Parser APIs: `ReadASN1*` family, `ReadAnyASN1`, `ReadAnyASN1Element`, `ReadOptionalASN1*`, `PeekASN1Tag`, `SkipASN1`.
- Validation helpers: `checkASN1Integer`, `isValidOID`, `readBase128Int`, `asn1Signed`, `asn1Unsigned`, internal `readASN1`.
- Time formats are fixed constants: `generalizedTimeFormatStr` and `defaultUTCTimeFormatStr`.
- Explicit limitation: high-tag-number form (`tag & 0x1f == 0x1f`) is rejected for both writing and reading.

**Dependencies**
- Stdlib: `encoding/asn1` (OID/BitString + `Marshal`), `math/big`, `time`, `reflect`, `fmt`.
- Internal subpackage: `golang.org/x/crypto/cryptobyte/asn1` (tag constants/types).
- Relies on base `Builder`/`String` primitives from sibling files.

**Integration role**
- This is the DER correctness/security layer used by higher-level crypto code (e.g., cert/key/protocol structures) to enforce minimal and canonical encoding.
- `MarshalASN1` bridges stdlib ASN.1 marshaling into `Builder`’s error propagation model.

**Risks / edge cases**
- `ReadASN1Integer(out interface{})` and optional integer helpers panic on unsupported output type; misuse is a runtime hazard.
- `ReadASN1UTCTime` intentionally accepts minute-precision fallback (non-strict vs pure X.690 profile), which may broaden accepted inputs.
- Returned `[]byte` values often alias source memory (`String` slices); callers must copy if they need ownership/lifetime isolation.
- No support for high-tag-number ASN.1 elements; incompatible with encodings requiring tags > 30.
- `MarshalASN1` note: struct-embedded value tagging info can be lost (documented in code comment).

**Study notes**
- Good example of enforcing DER minimality: integer canonical checks and long-form length minimal encoding checks.
- Two’s-complement handling for negative `big.Int` is explicit and worth reviewing for interoperability reasoning.
- Optional-field helpers (`ReadOptionalASN1*`) show safe parse patterns with presence flags and defaulting semantics.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/cryptobyte/builder.go`

**Purpose**
- Implements mutable byte-construction engine with error latching and nested length-prefixed continuations.
- Supports both growable and fixed-capacity output buffers.

**Important symbols / configuration**
- Core type: `Builder` fields (`err`, `result`, `fixedSize`, `child`, `offset`, `pendingLenLen`, `pendingIsASN1`, `inContinuation`).
- Constructors: `NewBuilder`, `NewFixedBuilder`.
- Output/error APIs: `Bytes`, `BytesOrPanic`, `SetError`.
- Length-prefixed machinery: `AddUint{8,16,24,32}LengthPrefixed`, `addLengthPrefixed`, `flushChild`.
- Panic/error contract: `BuildError` + `callContinuation` recovery behavior.
- Rollback: `Unwrite` with strict parent/child boundary checks.
- Interface extension point: `MarshalingValue` + `AddValue`.

**Dependencies**
- Stdlib only: `errors`, `fmt`.
- Called by ASN.1 layer (`asn1.go`) for `pendingIsASN1` special length handling.

**Integration role**
- Foundation writer used by protocol/ASN.1 builders across vendored crypto code.
- `pendingIsASN1` path is key integration seam: ASN.1 starts with reserved 1-byte length, then expands to DER long-form as needed.

**Risks / edge cases**
- Misuse during active child continuation triggers panics (`attempted write/unwrite while child is pending`).
- Fixed-size builders fail with latched errors when exceeding capacity; callers must check `Bytes()` error.
- Continuation panic behavior is asymmetric: `BuildError` converted to latched error, other panics rethrown.
- Parent/child buffer reallocation mismatch on fixed-size paths is treated as internal panic guard.

**Study notes**
- Continuation design avoids precomputing nested lengths while still producing canonical prefixes.
- `offset`/`pendingLenLen` bookkeeping is subtle; this file is the core invariants hotspot for builder correctness.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/cryptobyte/string.go`

**Purpose**
- Implements parser-side primitive byte consumption and fixed/length-prefixed integer decoding for binary protocols.

**Important symbols / configuration**
- Core type: `type String []byte`.
- Primitive cursor ops: `read`, `Skip`, `ReadBytes`, `CopyBytes`, `Empty`.
- Integer decoders: `ReadUint8/16/24/32/48/64`, plus internal `readUnsigned`.
- Length-prefixed decoders: `readLengthPrefixed`, `ReadUint8/16/24LengthPrefixed`.

**Dependencies**
- No imports; self-contained low-level byte operations.

**Integration role**
- Base parser used directly and by ASN.1 layer (`asn1.go`) for tag/length/value extraction and bounded reads.
- Acts as the mutable “cursor” abstraction that advances in-place and shares underlying memory.

**Risks / edge cases**
- APIs return subslices into original backing array; aliasing/lifetime expectations must be explicit at call sites.
- `readLengthPrefixed` trusts declared length and only bounds-checks against remaining bytes; semantic validation is caller responsibility.
- Negative length inputs are rejected in `read`, but most public calls pass fixed positive lengths.

**Study notes**
- Minimal, intentionally allocation-light parsing surface.
- Readability is straightforward; key behavior to remember is in-place advancement and zero-copy semantics.

