# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/cryptobyte/builder.go

Source group: `group-034063-d5b85c2a99fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/cryptobyte/NOTICE.md`
- **Purpose**: Documents that this vendored `cryptobyte` copy is forked from `golang.org/x/crypto/cryptobyte` specifically to support *permissive ASN.1 parsing*.
- **Important configuration/context**: This is a provenance and behavior signal, not executable config; it warns maintainers that parsing behavior may intentionally diverge from upstream strictness.
- **Dependencies**: None directly, but it frames expectations for adjacent ASN.1 code under this vendored package.
- **Integration role**: Helps reviewers/auditors understand why vendor code exists and why upstream updates may not be drop-in.
- **Risks**: “Permissive parsing” can expand compatibility but may also widen acceptance of non-canonical or malformed encodings if not tightly bounded.
- **Study notes**: Compare this fork’s ASN.1 read paths against upstream to identify exactly which permissive behaviors were introduced.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/cryptobyte/asn1.go`
- **Purpose**: Implements ASN.1 DER encode/decode helpers on top of `Builder` and `String`, covering INTEGER/ENUM/OID/BOOLEAN/NULL/BIT STRING/UTCTime/GeneralizedTime and generic element readers.
- **Important symbols**:
  - Encode side: `AddASN1*` family (`AddASN1Int64`, `AddASN1BigInt`, `AddASN1ObjectIdentifier`, `AddASN1GeneralizedTime`, `AddASN1`, etc.).
  - Decode side: `ReadASN1*` family (`ReadASN1Integer`, `ReadASN1ObjectIdentifier`, `ReadASN1UTCTime`, optional-tag helpers, `ReadAnyASN1*`).
  - Validation helpers: `checkASN1Integer`, `asn1Signed`, `asn1Unsigned`, `isValidOID`, `readASN1`.
  - Constants/formats: `generalizedTimeFormatStr`, `defaultUTCTimeFormatStr`.
- **Configuration/behavior details**:
  - Only low-tag-number identifiers are supported (tags `< 31`); high-tag-number form rejected.
  - DER minimal-length checks are enforced in integer and length parsing.
  - `ReadASN1UTCTime` includes permissive fallback for minute precision (`YYMMDDhhmmZ`), even though strict X.509/X.690 profiles expect seconds.
  - `MarshalASN1` delegates to vendored `encoding/asn1`, propagating marshal errors through `Builder.err`.
- **Dependencies**:
  - Internal: `Builder`, `String` primitives from same package.
  - External vendored: `github.com/zmap/zcrypto/cryptobyte/asn1` (tag constants), `github.com/zmap/zcrypto/encoding/asn1` (OID/BitString/Marshal types), plus stdlib `time`, `math/big`, `reflect`, `fmt`.
- **Integration role**: Core codec layer for parsing and building ASN.1 objects used by higher-level crypto/X.509/TLS structures in vendored zcrypto paths.
- **Risks**:
  - Reflection-based `ReadASN1Integer`/optional integer APIs can panic on wrong types.
  - Permissive UTCTime fallback may accept inputs strict validators reject.
  - Tag-number limitation can fail on uncommon ASN.1 using high-tag-number encoding.
  - Complex length/header logic is correctness-critical; bugs here affect parsing safety.
- **Study notes**:
  - Trace `readASN1` carefully (short vs long form, minimal-encoding checks, overflow guards).
  - Check optional-tag flows (`ReadOptionalASN1*`) for caller expectations on explicit tagging.
  - For security review, focus on malformed length handling and non-canonical encodings.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/cryptobyte/builder.go`
- **Purpose**: Provides a stateful binary message builder supporting fixed-width fields and deferred length-prefixed substructures via continuation callbacks.
- **Important symbols**:
  - Core type/state: `Builder` (`err`, `result`, `fixedSize`, child/pending length metadata).
  - Constructors: `NewBuilder`, `NewFixedBuilder`.
  - Output/error APIs: `Bytes`, `BytesOrPanic`, `SetError`.
  - Write APIs: `AddUint*`, `AddBytes`, `Add*LengthPrefixed`, `Unwrite`, `AddValue`.
  - Continuation model: `BuilderContinuation`, `BuildError`, `callContinuation`, `addLengthPrefixed`, `flushChild`.
- **Configuration/behavior details**:
  - Two modes: growable (`append`) and fixed-size (capacity overflow becomes error).
  - Nested length-prefix assembly uses child builders and post-write backfilling.
  - Continuation panics with `BuildError` are converted into `Builder.err`; other panics propagate.
  - ASN.1 length path (`pendingIsASN1`) can expand reserved length area and shift payload when long-form length is needed.
- **Dependencies**: Stdlib `errors`, `fmt`; integrates tightly with `asn1.go` through `AddASN1` and shared length-prefix mechanics.
- **Integration role**: Foundation for constructing binary protocol payloads and ASN.1 DER blobs without precomputing nested lengths.
- **Risks**:
  - Misuse of continuation lifetime (retaining child references) violates API contract.
  - Panics on illegal state transitions (write/unwrite while child pending) can crash callers if not controlled.
  - Fixed-size behavior relies on no reallocation; code enforces this with pointer checks.
- **Study notes**:
  - Understand `offset`/`pendingLenLen` math before modifying.
  - `flushChild` is the critical path for correctness and should be regression-tested for boundary lengths (127/128, 255/256, etc.).

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/cryptobyte/string.go`
- **Purpose**: Defines `String` parser utilities for sequentially consuming binary data (fixed-width integers, length-prefixed slices, raw byte reads).
- **Important symbols**:
  - Primitive cursor ops: `read`, `Skip`, `Empty`.
  - Numeric readers: `ReadUint8/16/24/32`, `readUnsigned`.
  - Length-prefixed readers: `readLengthPrefixed`, `ReadUint8/16/24LengthPrefixed`.
  - Byte readers: `ReadBytes`, `CopyBytes`.
- **Configuration/behavior details**:
  - Parsing is non-allocating for many paths (slice views) and mutation-based (advances in-place).
  - All operations fail soft via `bool` (except callers that panic higher up), with bounds checks centralized in `read`.
- **Dependencies**: No imports; foundational dependency for `asn1.go` and general binary parsing in package.
- **Integration role**: Low-level cursor abstraction that higher-level ASN.1 and protocol parsers build upon.
- **Risks**:
  - Caller must check booleans consistently; ignored failures can lead to partial/invalid decode logic.
  - Returned slices alias original backing data, so later mutation elsewhere can affect parsed values.
- **Study notes**:
  - Start with `read` semantics, then follow `readLengthPrefixed` since many higher-level decoders depend on it.
  - Pair this file with `builder.go` to understand encode/decode symmetry.

