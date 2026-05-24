# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/helpers/derhelpers/derhelpers.go

Source group: `group-033078-07dad55a92e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/helpers/derhelpers/derhelpers.go`

- **Purpose**: Provides a single entrypoint (`ParsePrivateKeyDER`) to parse DER-encoded private keys across multiple formats and key algorithms, returning a `crypto.Signer`.
- **Important symbols/configuration**:
  - `ParsePrivateKeyDER(keyDER []byte) (crypto.Signer, error)`: tries parsers in order:
    1. `x509.ParsePKCS8PrivateKey`
    2. `x509.ParsePKCS1PrivateKey`
    3. `x509.ParseECPrivateKey`
    4. `ParseEd25519PrivateKey` (local helper)
  - Final accepted concrete types: `*rsa.PrivateKey`, `*ecdsa.PrivateKey`, `ed25519.PrivateKey`.
  - Error policy: collapses parse failures to `cferr.New(cferr.PrivateKeyError, cferr.ParseFailed)` to avoid leaking parser-specific details.
- **Dependencies**:
  - Go crypto stdlib: `crypto`, `crypto/x509`, `rsa`, `ecdsa`, `ed25519`.
  - CFSSL error package: `github.com/cloudflare/cfssl/errors`.
  - Internal dependency on sibling Ed25519 DER parser.
- **Integration role**: Acts as compatibility glue for consumers that ingest raw DER private keys from mixed ecosystems, especially where stdlib parsing historically lacked Ed25519 coverage.
- **Risks/edge cases**:
  - Parser order can influence which format “wins” for ambiguous inputs.
  - Generic returned error reduces diagnosability during debugging.
  - Comment says “should never reach here,” but future key types from PKCS#8 could trigger that path if not added to switch.
- **Study notes**:
  - Understand why `crypto.Signer` is the common abstraction for downstream signing code.
  - Compare with PEM-handling paths elsewhere; this function explicitly expects non-PEM DER.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/helpers/derhelpers/ed25519.go`

- **Purpose**: Implements ASN.1 DER marshal/parse helpers for Ed25519 public/private keys, filling gaps around stdlib support in older Go/CFSSL compatibility contexts.
- **Important symbols/configuration**:
  - OID constant: `ed25519OID = {1,3,101,112}`.
  - Public key APIs:
    - `MarshalEd25519PublicKey(pk crypto.PublicKey) ([]byte, error)` builds `SubjectPublicKeyInfo`.
    - `ParseEd25519PublicKey(der []byte) (crypto.PublicKey, error)` validates OID and bit length.
  - Private key APIs:
    - `MarshalEd25519PrivateKey(sk crypto.PrivateKey) ([]byte, error)` emits PKCS#8-like `oneAsymmetricKey` with seed bytes encoded as inner ASN.1 octet string.
    - `ParseEd25519PrivateKey(der []byte) (crypto.PrivateKey, error)` validates OID, decodes seed, reconstructs via `ed25519.NewKeyFromSeed`.
  - Custom errors: `errEd25519WrongID`, `errEd25519WrongKeyType`.
  - Strict DER parsing pattern: reject trailing bytes (`len(rest) > 0`).
- **Dependencies**:
  - `crypto/ed25519`, `crypto/x509/pkix`, `encoding/asn1`, `errors`.
  - Used by `ParsePrivateKeyDER` in the companion file.
- **Integration role**: Supplies Ed25519 key encoding/decoding primitives so higher-level key-loading code can uniformly handle RSA/ECDSA/Ed25519.
- **Risks/edge cases**:
  - Uses draft references in comments (`draft-ietf-curdle-pkix-04`); spec provenance is old, though OID/structure are standard in practice.
  - No explicit seed length check before `NewKeyFromSeed`; invalid length relies on callee behavior (panic risk if caller passes malformed DER that decodes to wrong-sized seed).
  - Type assertions are strict (`ed25519.PublicKey` / `ed25519.PrivateKey` only), so wrappers/custom key types are rejected.
- **Study notes**:
  - Confirm current Go version behavior of `ed25519.NewKeyFromSeed` for bad seed lengths.
  - Compare emitted DER against RFC 8410 tooling expectations when interoperability-testing.

