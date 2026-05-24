# Research: sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/tls/signature.go

Source group: `group-033422-9a8024a97668`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/tls/signature.go`

- **Purpose**
  - Implements TLS `DigitallySigned` creation and verification logic: hash selection, key-type dispatch, ASN.1 `(R,S)` handling for DSA/ECDSA.
- **Important symbols/config**
  - `generateHash(HashAlgorithm, []byte)`: maps TLS hash enum to `crypto.Hash`.
  - `VerifySignature(pubKey, data, sig)`: verifies based on `sig.Algorithm.Signature`.
  - `CreateSignature(privKey, hashAlgo, data)`: builds `DigitallySigned` from private key + hash.
  - `dsaSig {R,S *big.Int}`: shared ASN.1 structure for DSA/ECDSA signatures.
- **Dependencies**
  - Go crypto packages (`rsa`, `ecdsa`, `dsa`, `crypto.Hash` family), `rand`, CT’s local `asn1` package.
  - Hash packages imported for registration side effects (`md5`, `sha1`, `sha256`, `sha512`).
- **Integration role**
  - Bridges wire-level TLS signature metadata (`types.go` enums/structs) with actual crypto verification/signing.
- **Risks / edge cases**
  - Supports legacy/weak hashes (MD5/SHA1) and DSA verification path.
  - `CreateSignature` only matches **value** types (`rsa.PrivateKey`, `ecdsa.PrivateKey`), not pointers; common pointer keys may fail type switch.
  - Unsupported-signature error message uses `sig.Algorithm.Hash` in text (likely wrong field, diagnostics quality issue).
  - Logs trailing bytes after ASN.1 decode but does not fail hard.
- **Study notes**
  - Compare with callers to confirm whether private keys are passed by value or pointer.
  - Check whether policy layer restricts disallowed hash/signature combinations (this file enforces mechanics, not policy).

---

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/tls/tls.go`

- **Purpose**
  - Generic RFC 5246-style TLS encoder/decoder using reflection, tags, and custom type mapping.
- **Important symbols/config**
  - Core APIs: `Unmarshal`, `UnmarshalWithParams`, `Marshal`, `MarshalWithParams`.
  - Tag parser: `fieldTagToFieldInfo` supports `size`, `maxval`, `minlen`, `maxlen`, `selector`, `val`.
  - Numeric helpers: `Uint24`, `Enum`, `byteCount`, `readVarUint`.
  - Error types: `structuralError` (type/schema mismatch) vs `syntaxError` (bad/truncated bytes).
  - Recursive engines: `parseField` / `marshalField`.
- **Dependencies**
  - Standard libs: `reflect`, `encoding/binary`, `bytes`, `strconv`, `strings`, `fmt`.
- **Integration role**
  - Serialization backbone for TLS-modeled structs in this package (including `DigitallySigned` and other CT wire structures using `tls` tags).
- **Risks / edge cases**
  - Reflection-heavy behavior means correctness depends on precise struct tags and exported fields.
  - `select(...)` variant support requires selector enum field to appear earlier and choice fields to be pointers.
  - Fixed-length arrays only support `[]uint8` element type.
  - Potential bug in `parseField` `uint24` branch: reads from `data[0..2]` instead of `rest[0..2]`, which can decode wrong values when `offset != 0`.
  - Slice decoding for non-`[]byte` repeatedly reuses one temp object; appends value copy, which is fine, but worth careful review for mutable/reference element types.
- **Study notes**
  - Focus on tag semantics and selector flow; most parse/marshal failures will be schema-tag issues.
  - Add targeted tests for nested `uint24` fields and `select` annotations to detect subtle wire-compat regressions.

---

### `sources/virtualization-containers/moby/vendor/github.com/google/certificate-transparency-go/tls/types.go`

- **Purpose**
  - Defines TLS signature-related wire types and enums from RFC 5246 (hash/signature algorithm IDs and signed payload container).
- **Important symbols/config**
  - `DigitallySigned { Algorithm, Signature }` with tag `tls:"minlen:0,maxlen:65535"`.
  - `SignatureAndHashAlgorithm` with enum bounds `tls:"maxval:255"` on both fields.
  - Enums: `HashAlgorithm` (`None`, `MD5`, `SHA1`, `SHA224`, `SHA256`, `SHA384`, `SHA512`) and `SignatureAlgorithm` (`Anonymous`, `RSA`, `DSA`, `ECDSA`).
  - `SignatureAlgorithmFromPubKey(crypto.PublicKey)`.
- **Dependencies**
  - `crypto` key interfaces plus concrete key packages (`ecdsa`, `rsa`, `dsa`), `fmt` for `String()` formatting.
- **Integration role**
  - Shared type contract between TLS serializer (`tls.go`) and crypto operations (`signature.go`).
- **Risks / edge cases**
  - Enum set includes deprecated algorithms for compatibility; policy enforcement must happen elsewhere.
  - Unknown key types map to `Anonymous`, which may hide unsupported-key handling unless callers check explicitly.
- **Study notes**
  - Keep this file in sync with any policy/validation layer; it models protocol values, not trust decisions.


