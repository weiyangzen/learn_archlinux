# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/sigstore/generate.go

Source group: `group-035724-bf5147149db2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/sigstore/copied.go`

**Purpose**
- Vendor-copied key handling helpers for sigstore/cosign-compatible signing keys.
- Handles encrypted private key PEM decoding/decryption/loading and private/public key serialization.

**Important symbols / configuration**
- `cosignPrivateKeyPemType = "ENCRYPTED COSIGN PRIVATE KEY"`
- `sigstorePrivateKeyPemType = "ENCRYPTED SIGSTORE PRIVATE KEY"`
- `loadPrivateKey(key, pass)`:
  - Expects PEM block of one of the two types above.
  - Decrypts with `encrypted.Decrypt`, parses PKCS#8 private key, wraps in sigstore `signature.SignerVerifier`.
  - Supports `*rsa.PrivateKey` (PKCS1v15 SHA-256), `*ecdsa.PrivateKey` (SHA-256), `ed25519.PrivateKey`.
- `marshalKeyPair(privateKey, publicKey, password)`:
  - PKCS#8-marshals private key, encrypts it, emits PEM using **COSIGN** type (compat note in comment).
  - Marshals public key to PEM via sigstore `cryptoutils`.

**Dependencies**
- Go crypto/x509/pem stack.
- `github.com/secure-systems-lab/go-securesystemslib/encrypted` for passphrase encryption format.
- `github.com/sigstore/sigstore/pkg/signature` and `.../cryptoutils` for signer abstraction + PEM helpers.

**Integration role**
- Core adapter layer between Podman signature code and sigstore key material formats.
- Used by higher-level signer construction (`WithPrivateKeyFile`) and key generation flow.

**Risks**
- Explicit duplication from upstream sigstore (`FIXME`), so drift risk if upstream semantics/security fixes change.
- Mixed PEM-type compatibility logic indicates ecosystem version skew; future format transitions can break interop.
- Uses PKCS1v15 for RSA path (legacy/compatibility choice), may be policy-sensitive in stricter environments.
- Minimal key-format extensibility and strict PEM-type checks can cause confusing failures for user-provided keys.

**Study notes**
- Track upstream `cosign`/`sigstore` changes around private key PEM type naming and encryption format.
- Confirm whether RSA/Ed25519 support is actually required by this codepath; comment questions this already.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/sigstore/generate.go`

**Purpose**
- Generates a sigstore-usable keypair for image signing and returns serialized encrypted private key + PEM public key blobs.

**Important symbols / configuration**
- `GenerateKeyPairResult`:
  - `PublicKey []byte`
  - `PrivateKey []byte`
  - Struct shape reduces caller mix-up risk.
- `GenerateKeyPair(passphrase []byte)`:
  - Hard-codes `ECDSA P-256` generation (`ecdsa.GenerateKey(elliptic.P256(), rand.Reader)`).
  - Serializes using `marshalKeyPair(...)` (thus encrypted private key is mandatory).

**Dependencies**
- Go `crypto/ecdsa`, `elliptic`, `rand`.
- Internal dependency on `marshalKeyPair` from `copied.go`.

**Integration role**
- Public API entry for creating long-term key files compatible with this sigstore signer path.
- Encodes algorithm policy choice locally: “must support ECDSA-P256” based on referenced sigstore spec comment.

**Risks**
- Algorithm is intentionally fixed; no agility knobs in this API.
- Only runtime failure path in keygen step is entropy source failure; operationally rare but possible in constrained environments.
- Passphrase handling is delegated; no local checks for empty/weak passphrases in this function.

**Study notes**
- If future policy requires algorithm negotiation/rotation, this function signature likely needs extension.
- Review whether callers validate passphrase quality before invoking.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/sigstore/signer.go`

**Purpose**
- Builds a configured sigstore signer from options, currently focused on private-key-file input.

**Important symbols / configuration**
- `type Option = internal.Option` (re-export alias).
- `WithPrivateKeyFile(file, passphrase)` option:
  - Rejects multiple private key sources.
  - Requires non-`nil` passphrase.
  - Reads PEM from disk, loads signer via `loadPrivateKey`, derives public key PEM, sets:
    - `s.PrivateKey`
    - `s.SigningKeyOrCert`
- `NewSigner(opts...)`:
  - Applies all options to `internal.SigstoreSigner`.
  - Enforces presence of a private key source; mentions “neither a private key nor Fulcio” in error text.
  - Returns wrapped generic signer via `internalSigner.NewSigner(&s)`.

**Dependencies**
- `os.ReadFile` for key loading.
- sigstore PEM marshal utility.
- internal packages:
  - `go.podman.io/image/v5/signature/sigstore/internal`
  - `go.podman.io/image/v5/internal/signer`
  - exported API type `go.podman.io/image/v5/signature/signer`.

**Integration role**
- User-facing construction layer that validates and translates config into internal signer implementation.
- Connects filesystem key material to the common signing framework used elsewhere in the image library.

**Risks**
- Passphrase check is only `nil` check, not empty content; empty byte slice behavior depends on decrypt library semantics.
- Reads private key file fully from path provided; path/security concerns are caller/environment responsibility.
- Option conflict handling exists for multiple key sources, but only visible source here is file-based key; other sources (e.g., Fulcio) live outside this snippet.

**Study notes**
- Follow `sigstore/internal` option set to see all key source combinations and Fulcio integration details.
- Verify error UX for wrong passphrase / wrong PEM type in CLI-facing layers (wrapping currently preserves causes).

