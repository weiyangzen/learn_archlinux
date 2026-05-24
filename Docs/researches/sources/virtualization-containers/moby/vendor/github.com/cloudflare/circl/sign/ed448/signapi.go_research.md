# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/sign/ed448/signapi.go

Source group: `group-033097-dbde9a43e92c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/sign/ed448/ed448.go`

- **Purpose:** Core Ed448 implementation (RFC 8032) for key generation, seed derivation, signing, and verification; supports both `Ed448` and `Ed448Ph` plus generic `crypto.Signer` / `SignerOpts` dispatch (`Sign`, `VerifyAny`).
- **Important symbols/configuration:**
  - Size/constants: `ContextMaxSize=255`, `PublicKeySize=57`, `PrivateKeySize=114`, `SignatureSize=114`, `SeedSize=57`, `paramB=57`, `hashSize=114`.
  - Types: `PublicKey []byte`, `PrivateKey []byte`, `SignerOptions{Hash, Context, Scheme}`, `SchemeID` (`ED448`, `ED448Ph`).
  - Key funcs: `GenerateKey`, `NewKeyFromSeed`, `deriveSecretScalar`, `(PrivateKey).Public`, `(PrivateKey).Seed`.
  - Signing/verification path: `signAll` + `Sign`/`SignPh`; `verify` + `Verify`/`VerifyPh`; `VerifyAny` scheme switch.
  - Domain separation: `writeDom` uses `"SigEd448"` + prehash flag + context length + context bytes.
- **Dependencies:**
  - `github.com/cloudflare/circl/ecc/goldilocks` for scalar/point arithmetic.
  - `github.com/cloudflare/circl/internal/sha3` (`SHAKE256`) for nonce/challenge/prehash.
  - Go crypto/io packages; `github.com/cloudflare/circl/sign` for scheme plumbing.
- **Integration role:** This is the cryptographic engine under the scheme adapter; vendor consumers can use high-level scheme API or low-level direct sign/verify calls, including context-aware domain separation and RFC-compatible seed handling.
- **Risks/edge cases:**
  - Multiple panics on misuse (`bad seed length`, oversized context, internal point encoding error), so untrusted caller inputs should be validated before calling panic paths.
  - `(PrivateKey).Sign`/`VerifyAny` default behavior depends on `SignerOptions` type assertion; non-matching opts leave `scheme` zero-value (`ED448`) and may unexpectedly select pure Ed448 if `HashFunc()==0`.
  - `GenerateKey(nil)` falls back correctly, but direct seed-based APIs assume exact lengths.
  - Signature canonicality check is custom (`isLessThanOrder`); correctness relies on `goldilocks.Curve{}.Order()` representation.
- **Study notes:**
  - `PrivateKey` layout is `seed || public` (57 + 57), not just raw scalar bytes.
  - `Ed448Ph` here hashes message to 64 bytes before main transcript; both modes still use SHAKE256 transcript hashing.
  - Verification uses combined multiplication with negated public point (`[S]B - [k]A`) and compares encoded `R`.

---

### `sources/virtualization-containers/moby/vendor/github.com/cloudflare/circl/sign/ed448/signapi.go`

- **Purpose:** Adapter layer exposing Ed448 through CIRCL’s generic `sign.Scheme` interface (`sch` singleton), enabling algorithm-agnostic key/sign/verify handling.
- **Important symbols/configuration:**
  - `var sch sign.Scheme = &scheme{}` and `Scheme()` accessor.
  - Metadata methods: `Name()="Ed448"`, sizes, `TLSIdentifier()=0x0808`, `SupportsContext()=true`, `Oid()={1,3,101,113}`.
  - Interface glue: `GenerateKey`, `Sign`, `Verify`, `DeriveKey`, `UnmarshalBinaryPublicKey`, `UnmarshalBinaryPrivateKey`.
- **Dependencies:**
  - `github.com/cloudflare/circl/sign` interface/types/errors.
  - `crypto/rand` for key generation entropy.
  - `encoding/asn1` for OID.
  - Delegates actual crypto to functions in `ed448.go`.
- **Integration role:** Standardizes Ed448 for callers that work with `sign.Scheme` rather than concrete ed448 types, including context passing via `sign.SignatureOpts`.
- **Risks/edge cases:**
  - `Sign`/`Verify` panic on key type mismatch (`sign.ErrTypeMismatch`) instead of returning errors.
  - Unmarshal methods accept buffers `>=` expected size and silently truncate to fixed key sizes; callers must enforce exact-length policies if needed.
  - This adapter signs/verifies with pure Ed448 only (`Sign`/`Verify`), not `Ed448Ph` selection.
- **Study notes:**
  - TLS ID and OID are explicit interoperability anchors.
  - `DeriveKey` mirrors seed semantics from RFC 8032 (seed in, expanded private/public out).

