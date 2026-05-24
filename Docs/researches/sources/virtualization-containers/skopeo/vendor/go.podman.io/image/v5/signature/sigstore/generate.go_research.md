# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/sigstore/generate.go

Source group: `group-037532-dce07d22b258`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/sigstore/copied.go`

- **Purpose**: Implements private key load/decrypt and keypair serialization logic for Sigstore-style signing keys. This is explicitly vendored/copied compatibility code.
- **Important symbols/config**:
  - `cosignPrivateKeyPemType = "ENCRYPTED COSIGN PRIVATE KEY"`
  - `sigstorePrivateKeyPemType = "ENCRYPTED SIGSTORE PRIVATE KEY"`
  - `loadPrivateKey(key, pass)`:
    - Requires PEM block type to be one of the above.
    - Decrypts with `encrypted.Decrypt`.
    - Parses PKCS#8 private key and supports `RSA`, `ECDSA`, `ed25519`.
  - `marshalKeyPair(privateKey, publicKey, password)`:
    - PKCS#8 marshals private key, encrypts it, emits PEM with **COSIGN** type (intentional compatibility choice).
    - Marshals public key to PEM via `cryptoutils`.
- **Dependencies**:
  - `go-securesystemslib/encrypted` for key encryption/decryption.
  - `sigstore/pkg/signature` for algorithm-specific signer/verifier wrappers.
  - `sigstore/pkg/cryptoutils` for PEM public-key encoding.
- **Integration role**: Core utility layer used by higher-level signer setup (`signer.go`) and key generation (`generate.go`).
- **Risks**:
  - Upstream drift: file is copied with `FIXME` to remove duplication.
  - Format drift: compatibility comment indicates ecosystem transition from `COSIGN` to `SIGSTORE` PEM type names.
  - Passphrase handling is required path-wise; weak passphrases are not checked here.
- **Study notes**:
  - Verify whether RSA/ed25519 support is still required in this project path (`FIXME` asks this).
  - Track when consumers fully accept `ENCRYPTED SIGSTORE PRIVATE KEY` so output type can be modernized.

---

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/sigstore/generate.go`

- **Purpose**: Public API to generate a sigstore-compatible signing key pair, with encrypted private key output.
- **Important symbols/config**:
  - `GenerateKeyPairResult` with explicit `PublicKey`/`PrivateKey` byte fields to prevent caller confusion.
  - `GenerateKeyPair(passphrase)`:
    - Uses `ecdsa.GenerateKey(elliptic.P256(), rand.Reader)`.
    - Calls `marshalKeyPair` for encrypted private key + PEM public key.
- **Dependencies**:
  - Go crypto primitives: `ecdsa`, `elliptic.P256`, `rand.Reader`.
  - Internal helper `marshalKeyPair` from `copied.go`.
- **Integration role**: Key provisioning entrypoint for clients that need long-term stored keys for image signing.
- **Risks**:
  - Randomness source failure is a hard failure path.
  - No policy checks here for passphrase strength/emptiness; behavior depends on downstream encryption helper.
  - Algorithm choice fixed to P-256 (intentional spec compatibility, but rigid).
- **Study notes**:
  - Confirm caller-side UX/policy for passphrase quality.
  - If future signature spec expands, this API contract allows internal algorithm changes without signature change.

---

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/sigstore/signer.go`

- **Purpose**: Builds a configured sigstore signer from options, currently focused on loading a private key file.
- **Important symbols/config**:
  - `type Option = internal.Option` (re-exported option type).
  - `WithPrivateKeyFile(file, passphrase)` option:
    - Enforces single private key source.
    - Rejects `nil` passphrase.
    - Reads PEM from disk, calls `loadPrivateKey`, derives and PEM-encodes public key.
    - Stores:
      - `s.PrivateKey` (signer/verifier)
      - `s.SigningKeyOrCert` (public key PEM)
  - `NewSigner(opts...)`:
    - Applies options.
    - Requires `s.PrivateKey != nil`.
    - Returns wrapped signer via `internalSigner.NewSigner(&s)`.
- **Dependencies**:
  - Local `loadPrivateKey`.
  - `sigstore/pkg/cryptoutils` for public-key PEM.
  - Internal packages: `signature/sigstore/internal`, `internal/signer`, and public `signature/signer`.
- **Integration role**: Construction boundary between config/options and runtime signing implementation.
- **Risks**:
  - Option conflict handling is explicit for multiple private key sources, but other source types (e.g., Fulcio path hinted by error text) are outside this file and can create behavioral coupling.
  - File I/O and key parsing errors are surfaced, but no path sanitation/policy layer here.
- **Study notes**:
  - Inspect `signature/sigstore/internal` for other key source options and Fulcio flow to validate complete signer-source matrix.
  - Confirm whether `nil` vs empty passphrase semantics are intentionally distinct across callers.

