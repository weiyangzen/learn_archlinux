# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/cryptobyte/builder.go

Source group: `group-037596-cdcc910ef3d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/cryptobyte/asn1.go`

**Purpose**
- Adds ASN.1 DER encode/decode support on top of `cryptobyte.Builder` and `cryptobyte.String`.
- Implements common DER primitives: INTEGER, ENUM, OID, BOOLEAN, NULL, OCTET STRING, BIT STRING, UTCTime, GeneralizedTime, plus generic ASN.1 element readers.

**Important symbols / configuration**
- Builder-side: `AddASN1*` family, `AddASN1`, `MarshalASN1`, `addASN1Signed`, `addBase128Int`, `isValidOID`.
- Parser-side: `ReadASN1*` family, `ReadAnyASN1`, `ReadAnyASN1Element`, `ReadOptionalASN1*`, `PeekASN1Tag`, `SkipASN1`.
- Validation helpers: `checkASN1Integer`, `asn1Signed`, `asn1Unsigned`, `readBase128Int`, `readASN1`.
- Time formats/constants:
  - `generalizedTimeFormatStr = "20060102150405Z0700"`
  - `defaultUTCTimeFormatStr = "060102150405Z0700"`
- Explicit low-tag-only constraint: tags where `tag&0x1f == 0x1f` are rejected.

**Dependencies**
- Standard: `encoding/asn1`, `fmt`, `math/big`, `reflect`, `time`.
- Internal tag constants: `golang.org/x/crypto/cryptobyte/asn1`.
- Relies on core `Builder`/`String` mechanics from sibling files (`addLengthPrefixed`, `ReadBytes`, etc.).

**Integration role**
- This is the DER codec layer used by higher-level protocol parsing/building code (certs, keys, signature structures) while preserving strict DER behavior (minimal integer/length encodings, canonical boolean values, OID sanity checks).

**Risks / edge cases**
- High-tag-number ASN.1 is unsupported (intentional limitation).
- `ReadASN1Integer` uses reflection and panics for unsupported `out` types.
- `MarshalASN1` note: struct-embedded value tag metadata may be lost.
- UTCTime fallback accepts minute precision, which is intentionally more permissive than strict X.509/X.690 expectations.
- `ReadASN1BitStringAsBytes` rejects non-byte-aligned bit strings (padding must be 0).
- Parsing APIs often return subslices sharing backing memory; callers must copy if data must outlive source buffer.

**Study notes**
- Good reference for DER canonical checks (minimal integer encoding and long-form length checks).
- `readASN1` is the core parser: validates tag form, DER length form, overflow, and header/content slicing.
- Optional field helpers model common explicit-tag patterns in ASN.1-based protocols.

---

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/cryptobyte/builder.go`

**Purpose**
- Implements incremental binary construction with support for fixed-size fields and deferred length-prefixed substructures.
- Provides error-accumulating builder semantics: once errored, later writes are ignored.

**Important symbols / configuration**
- Core type: `Builder` with state fields (`err`, `result`, `fixedSize`, `child`, `offset`, `pendingLenLen`, `pendingIsASN1`, `inContinuation`).
- Constructors: `NewBuilder`, `NewFixedBuilder`.
- Output/error interface: `Bytes`, `BytesOrPanic`, `SetError`.
- Primitive appenders: `AddUint8/16/24/32/48/64`, `AddBytes`.
- Length-prefixed API: `AddUint8/16/24/32LengthPrefixed`, `addLengthPrefixed`, `flushChild`.
- Continuation contract: `BuilderContinuation`, panic wrapper `BuildError`, `callContinuation`.
- Mutation rollback: `Unwrite`.
- Extensibility hook: `MarshalingValue` and `AddValue`.

**Dependencies**
- Standard: `errors`, `fmt`.
- Used directly by `asn1.go` for ASN.1 element construction.

**Integration role**
- Foundational write-path abstraction for protocol encoders in vendored crypto/protocol code.
- Handles nested payload sizing without precomputing lengths, including ASN.1-specific length rewriting (`pendingIsASN1`).

**Risks / edge cases**
- Strict continuation lifecycle: using child outside continuation is invalid; violating write ordering panics.
- `NewFixedBuilder` panics if continuation causes underlying buffer reallocation (guarded in `flushChild`).
- `Unwrite` panics on invalid usage (negative or excessive rollback, or while child pending).
- Length overflow and prefix overflow are explicitly trapped and converted to builder errors.
- Panic behavior is mixed by design: `BuildError` converted to `b.err`; other panics are rethrown.

**Study notes**
- `offset`/`pendingLenLen` are key to nested-length backfilling.
- ASN.1 path reserves 1 byte then expands to DER long-form length as needed, shifting child bytes in place.
- This file defines the library’s main safety model: explicit panics for programmer misuse, `err` for data/size failures.

---

### `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/cryptobyte/string.go`

**Purpose**
- Implements sequential binary parsing primitives over `type String []byte`.
- Provides fixed-width reads, length-prefixed reads, raw byte extraction/copying, and emptiness checks.

**Important symbols / configuration**
- Core cursor primitive: `read(n int) []byte` (advances on success, returns `nil` on failure).
- Fixed-width decoders: `ReadUint8/16/24/32/48/64`.
- Length-prefixed support: `readLengthPrefixed`, `ReadUint8/16/24LengthPrefixed`.
- Byte access: `ReadBytes`, `CopyBytes`, `Skip`, `Empty`.
- Internal helper: `readUnsigned` (used by ASN.1 long-length parsing).

**Dependencies**
- No imports; pure byte-slice logic.
- Consumed by `asn1.go` and any higher-level parser using `cryptobyte.String`.

**Integration role**
- Base parser substrate for the package; all higher-level ASN.1 reads depend on these cursor operations and fail-fast bool semantics.

**Risks / edge cases**
- Returned slices alias original buffer; mutable/shared-lifetime caveat applies.
- Length-prefixed reads trust encoded length and fail only on truncation; no policy-level bounds beyond available bytes.
- API is boolean-return style; callers must consistently check return values to avoid silent partial-parse bugs.

**Study notes**
- This file intentionally keeps parsing minimal and allocation-free.
- Design pairs with builder.go: symmetric primitive IO with explicit caller-managed structure validation.

