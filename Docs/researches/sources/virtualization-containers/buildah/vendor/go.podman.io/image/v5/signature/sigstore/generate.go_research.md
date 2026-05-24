# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/sigstore/generate.go

Source group: `group-027998-2730f3a18095`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/sigstore/copied.go`

**Purpose**
- Vendor-side Sigstore/Cosign key handling helpers: decrypt/load encrypted private keys and marshal keypairs into Sigstore-compatible PEM outputs.
- Explicitly marked as copied/duplicated upstream Sigstore code (`FIXME` to remove duplication).

**Important symbols / configuration**
- `cosignPrivateKeyPemType = "ENCRYPTED COSIGN PRIVATE KEY"`
- `sigstorePrivateKeyPemType = "ENCRYPTED SIGSTORE PRIVATE KEY"`
- `loadPrivateKey(key, pass)`:
- PEM-decodes key, enforces supported PEM type.
- Decrypts payload via `encrypted.Decrypt`.
- Parses PKCS#8 private key and constructs `signature.SignerVerifier` for RSA PKCS1v15+SHA256, ECDSA+SHA256, or Ed25519.
- `marshalKeyPair(privateKey, publicKey, password)`:
- Marshals private key as PKCS#8, encrypts it, emits PEM with **COSIGN** type (compatibility comment notes SIGSTORE type exists upstream).
- Marshals public key to PEM.

**Dependencies**
- Go crypto/x509/pem stack.
- `github.com/secure-systems-lab/go-securesystemslib/encrypted` for key encryption/decryption.
- Sigstore libs: `cryptoutils`, `signature`.

**Integration role**
- Core utility layer consumed by signer/keygen code in this package (`generate.go`, `signer.go`).
- Bridges on-disk encrypted key format and runtime signer/verifier object.

**Risks**
- Drift risk from copied upstream logic (behavior/security fixes may not propagate).
- PEM type compatibility is time-sensitive (hardcoded COSIGN type choice).
- Only specific key types/algorithms supported; unsupported keys fail at runtime.
- Passphrase handling is strict (`nil`/wrong passphrase causes hard failure).

**Study notes**
- Trace upstream equivalents (`cosign.loadPrivateKey`, `marshalKeyPair`) to compare current behavior.
- Check how/where passphrases are sourced and whether zeroization or secret-lifecycle controls exist outside this file.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/sigstore/generate.go`

**Purpose**
- Public API to generate a Sigstore signing keypair and return file-storable PEM blobs (encrypted private key + public key).

**Important symbols / configuration**
- `GenerateKeyPairResult { PublicKey, PrivateKey []byte }` prevents caller confusion between key halves.
- `GenerateKeyPair(passphrase []byte)`:
- Generates ECDSA P-256 key (`ecdsa.GenerateKey(elliptic.P256(), rand.Reader)`).
- Uses `marshalKeyPair` to encrypt/private-encode and PEM-encode outputs.
- Comment cites Sigstore signature spec support requirement for ECDSA-P256.

**Dependencies**
- Standard crypto: `ecdsa`, `elliptic`, `rand`.
- Internal dependency on `marshalKeyPair` in `copied.go`.

**Integration role**
- Key provisioning entrypoint for callers needing new Sigstore-compatible signing material for image signing workflows.

**Risks**
- RNG failure is rare but fatal path.
- API intentionally leaves key format/algorithm “unspecified” over time; potential forward-compat changes for callers persisting assumptions.
- Encryption strength and KDF behavior depend on external `encrypted` package via `marshalKeyPair`.

**Study notes**
- Verify downstream consumers treat returned byte slices as secret/public respectively and store with proper file permissions.
- Confirm test coverage for passphrase edge cases (empty vs nil, wrong passphrase on reload).

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/signature/sigstore/signer.go`

**Purpose**
- Configures and constructs a `signer.Signer` for Sigstore signatures using option-based setup.

**Important symbols / configuration**
- `type Option = internal.Option` (re-exported option pattern).
- `WithPrivateKeyFile(file, passphrase)` option:
- Prevents multiple private-key sources.
- Rejects `nil` passphrase.
- Reads private key PEM from disk, loads/decrypts via `loadPrivateKey`.
- Derives and PEM-encodes public key, stores in `SigstoreSigner` fields:
- `PrivateKey` (`signature.SignerVerifier`)
- `SigningKeyOrCert` (public key PEM bytes)
- `NewSigner(opts...)`:
- Applies options to `internal.SigstoreSigner`.
- Requires at least one private key source (or Fulcio path, per error text).
- Wraps into generic signer via `internalSigner.NewSigner(&s)`.

**Dependencies**
- Filesystem I/O (`os.ReadFile`).
- Sigstore key utility (`cryptoutils.MarshalPublicKeyToPEM`, local `loadPrivateKey`).
- Internal signer abstractions: `go.podman.io/image/v5/internal/signer`, `.../sigstore/internal`, `.../signature/signer`.

**Integration role**
- Main assembly point connecting user-provided key material to the image-signing pipeline.
- Encapsulates validation and normalization of private/public key representation before signer creation.

**Risks**
- Error paths expose file path context (useful, but may leak environment paths in logs).
- Only file-based private key option shown here; misconfiguration with multiple options is guarded but requires caller discipline.
- Passphrase must be non-nil, but empty slice handling is delegated downstream (could be policy ambiguity).

**Study notes**
- Inspect other option providers (e.g., Fulcio-related) in sibling files to understand full key-source matrix.
- Validate that `SigningKeyOrCert` format matches verifier expectations throughout signature verification flow.

