# Research: sources/virtualization-containers/moby/vendor/github.com/miekg/dns/ztypes.go

Source group: `group-033524-b798863c41ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/zmsg.go`
**Purpose**
- Generated wire-format codec for DNS RR payloads: per-type `pack(...)` and `unpack(...)` methods.
- Implements binary serialization/deserialization for many RR structs (A, MX, RRSIG, SVCB/HTTPS, TSIG, etc.).

**Important symbols / behavior**
- `pack(msg, off, compression, compress)` writes RDATA fields in protocol order via helpers like `packUint*`, `packDomainName`, `packStringHex/Base64/Base32`, `packData*`.
- `unpack(msg, off)` mirrors field order using `unpack*` helpers; wraps errors with field/type context via `fmt.Errorf("Type.Field: %w", err)`.
- `rdStart := off` + `rr.Hdr.Rdlength` are used as decode bounds for variable-length blobs.
- Name compression policy is explicit per field (`compress` vs forced `false`), which matters for canonical/non-canonical name handling.

**Dependencies**
- Internal helpers from the same `dns` package (`packData*`, `unpackData*`, `UnpackDomainName`, `compressionMap`).
- `fmt` only for error wrapping.

**Integration role**
- Core runtime path for message marshal/unmarshal in vendored `miekg/dns`.
- Must stay aligned with RR struct definitions and `len()` logic in generated type code.

**Risks**
- Generated file: manual edits are lost.
- Many `if off == len(msg) { return off, nil }` early exits tolerate truncated tails; can yield partially populated RRs without hard failure.
- Correctness depends on consistent length fields (`SaltLength`, `HashLength`, `MACSize`, etc.) and accurate `Hdr.Rdlength`.
- Compression toggles differ by RR/field; accidental mismatch elsewhere can break canonical encodings/signatures.

**Study notes**
- Read alongside generator (`msg_generate.go`) to understand patterns/edge-case policy.
- Validate round-trip invariants (`pack` → `unpack`) especially for variable-length/security-sensitive RRs (DNSSEC, TSIG, SVCB/HTTPS).

---

### `sources/virtualization-containers/moby/vendor/github.com/miekg/dns/ztypes.go`
**Purpose**
- Generated RR type registry + per-type utility methods:
  - constructor dispatch (`TypeToRR`)
  - type name mapping (`TypeToString`)
  - interface plumbing (`Header()`)
  - wire-size estimation (`len(...)`)
  - duplication (`copy()`)

**Important symbols / behavior**
- `TypeToRR map[uint16]func() RR`: factory used to instantiate concrete RR by numeric type during parsing.
- `TypeToString map[uint16]string`: canonical text labels, including meta/query types (e.g., `AXFR`, `IXFR`, `MAILA`).
- `len(off, compression)` methods compute encoded size using:
  - `RR_Header.len(...)`
  - `domainNameLen(...)` with compression/canonical flags
  - decoded sizes for Base64 (`base64.StdEncoding.DecodedLen`)
  - hex-derived sizes (`len(field)/2`)
- `copy()` methods perform per-type cloning; slices/options are deep-copied where needed.

**Dependencies**
- `encoding/base64`, `net` (`IPv4len`/`IPv6len`).
- Internal helpers (`domainNameLen`, `cloneSlice`, RR-specific copy helpers/interfaces).

**Integration role**
- Drives dynamic RR creation, string rendering, pre-pack length calculation (including header `Rdlength`), and safe message/RR cloning.

**Risks**
- Generated synchronization risk: `TypeToRR`, `TypeToString`, pack/unpack, and RR structs must evolve together.
- `len()` trusts field formatting assumptions (valid Base64/hex, length fields matching payload content); malformed inputs can produce size mismatch with actual packed bytes.
- Factory map intentionally excludes some non-instantiable/meta names present in `TypeToString`; callers must handle absent constructors safely.

**Study notes**
- Cross-check `len()` formulas against corresponding `pack()` order/encoding for each RR family.
- For maintenance, treat generator inputs as source of truth, not these emitted files.

