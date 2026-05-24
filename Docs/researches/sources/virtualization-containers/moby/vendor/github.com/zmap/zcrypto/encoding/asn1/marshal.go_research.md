# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/encoding/asn1/marshal.go

Source group: `group-034066-d8fd0919c78d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/encoding/asn1/README.md](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/encoding/asn1/README.md)
- **Purpose**: States this package is forked from Go `encoding/asn1` to support **more permissive decoding**.
- **Integration role**: Acts as a policy marker for downstream consumers (notably X.509/cert parsing paths) that strict DER rules may be relaxed.
- **Risk**: Very short note; no explicit list of changed behaviors, so readers must inspect code to understand exact compatibility/security impact.
- **Study note**: Treat this file as intent only; use `AllowPermissiveParsing` callsites and conditionals in code for real behavior mapping.

---

### [sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/encoding/asn1/asn1.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/encoding/asn1/asn1.go)
- **Purpose**: Core DER/ASN.1 decoder and reflection-based unmarshal implementation.
- **Important symbols/configuration**:
  - `AllowPermissiveParsing` (global `bool`): toggles strict DER checks vs tolerant parsing.
  - Error types: `StructuralError`, `SyntaxError`.
  - Data models: `BitString`, `ObjectIdentifier`, `RawValue`, `RawContent`, `Enumerated`, `Flag`.
  - Entry points: `Unmarshal`, `UnmarshalWithParams`.
  - Critical parsers: `parseTagAndLength`, `parseField`, `parseSequenceOf`, primitive parsers (`parseInt64`, `parseUTCTime`, string parsers, etc.).
- **Dependencies**: `reflect`, `time`, `math/big`, UTF helpers, plus shared metadata/type mapping from `common.go`.
- **Integration role**: Decodes ASN.1 into Go structs using field tags (`optional`, `explicit`, `tag:x`, `set`, string/time variants), enabling certificate and related crypto object parsing.
- **Risks**:
  - Global mutable parsing mode can cause inconsistent behavior across callers and potential concurrency hazards.
  - Permissive mode accepts non-minimal/inexact encodings (integers, lengths, strings, time reserialization checks), which may widen acceptance of malformed inputs.
  - Reflection-heavy decode paths are hard to reason about and can fail at runtime on type/tag mismatch.
- **Study notes**:
  - Start at `parseField` control flow, then trace `parseTagAndLength`.
  - Compare strict vs permissive branches (`if !AllowPermissiveParsing`) to catalog validation gaps.
  - Pay attention to “special-case coercions” (string/tag normalization, time tag mapping, SET→SEQUENCE handling).

---

### [sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/encoding/asn1/common.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/encoding/asn1/common.go)
- **Purpose**: Shared ASN.1 constants and tag/field-parameter interpretation utilities for marshal/unmarshal.
- **Important symbols/configuration**:
  - Tag constants (`TagInteger`, `TagSequence`, `TagUTCTime`, etc.) and class constants (`ClassUniversal`, `ClassContextSpecific`, etc.).
  - `fieldParameters` struct and `parseFieldParameters` parser for struct tags (`optional`, `default:`, `explicit`, `application`, `private`, `omitempty`, string/time modes).
  - `getUniversalType` mapping Go reflection types to default ASN.1 universal tags.
- **Dependencies**: `reflect`, `strconv`, `strings`.
- **Integration role**: Canonical metadata layer used by both decode (`asn1.go`) and encode (`marshal.go`) to keep tag semantics consistent.
- **Risks**:
  - Unknown tag fragments are ignored silently, so typos in struct tags may degrade behavior without clear errors.
  - Type/tag mapping conventions (e.g., slice name suffix `SET`) are implicit and easy to miss.
- **Study notes**:
  - Use this file as the “schema contract” before reading parse/encode logic.
  - Validate field-tag strings carefully in upstream structs; parser is permissive in what it accepts.

---

### [sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/encoding/asn1/marshal.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/zmap/zcrypto/encoding/asn1/marshal.go)
- **Purpose**: Reflection-driven ASN.1 DER encoder (`Marshal`, `MarshalWithParams`) with DER ordering and tagging rules.
- **Important symbols/configuration**:
  - Encoder abstraction: `encoder` interface and implementations (`byteEncoder`, `bytesEncoder`, `multiEncoder`, `setEncoder`, `taggedEncoder`, etc.).
  - Core construction path: `makeField` → `makeBody` → `appendTagAndLength`.
  - DER-specific behavior: `setEncoder` lexicographic ordering for `SET OF`; time encoding (`UTCTime`/`GeneralizedTime`) range logic; string type selection and validation.
  - Raw passthrough support: `RawValue`, `RawContent` handling.
- **Dependencies**: `reflect`, `sort`, `bytes`, `time`, `math/big`, `utf8`, and shared types/constants from other package files.
- **Integration role**: Produces DER used for serialized ASN.1 structures compatible with this fork’s decode expectations and Go-style struct tags.
- **Risks**:
  - Reflection/runtime errors for unsupported or invalid types.
  - Optional/default omission logic may hide fields unexpectedly if defaults/zero-values are misunderstood.
  - Encoding policy differs from permissive decode policy; round-trip behavior may not preserve malformed input semantics.
- **Study notes**:
  - Trace tag/class resolution in `makeField` (explicit vs implicit tagging) to understand output wire shape.
  - Review `setEncoder` and time/string decisions for DER compliance-critical paths.


