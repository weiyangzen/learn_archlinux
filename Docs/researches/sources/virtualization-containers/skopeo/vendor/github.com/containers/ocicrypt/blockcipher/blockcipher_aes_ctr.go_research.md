# Research: sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/blockcipher/blockcipher_aes_ctr.go

Source group: `group-037255-2d7fc5e94cc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/blockcipher/blockcipher.go`

- **Purpose**
  - Defines the blockcipher abstraction layer for OCI layer encryption/decryption.
  - Provides a handler (`LayerBlockCipherHandler`) that dispatches by cipher type and wires default support (`AES_256_CTR_HMAC_SHA256`).

- **Important symbols / configuration**
  - `LayerCipherType` + `AES256CTR`: canonical cipher identifier stored in metadata.
  - `PrivateLayerBlockCipherOptions`: sensitive fields (`SymmetricKey`, private `CipherOptions`, optional `Digest` for verification bookkeeping).
  - `PublicLayerBlockCipherOptions`: public metadata (`CipherType`, `Hmac`, public `CipherOptions`).
  - `LayerBlockCipher` interface: `GenerateKey`, `Encrypt`, `Decrypt`.
  - `Finalizer`: post-stream callback used to emit final encryption metadata (e.g., HMAC).
  - `GetOpt(key)`: resolves cipher options from `Public` first, then `Private`.

- **Dependencies**
  - Standard: `errors`, `fmt`, `io`.
  - External: `github.com/opencontainers/go-digest` for content digest type.

- **Integration role**
  - Central entry point for callers: `Encrypt(plainReader, typ)` and `Decrypt(encReader, opts)`.
  - `Encrypt` auto-generates a symmetric key, injects it into private options, and wraps finalizer to stamp `Public.CipherType`.
  - `NewLayerBlockCipherHandler` initializes cipher registry and installs AES-CTR implementation.

- **Risks / caveats**
  - `GetOpt` precedence (`Public` over `Private`) can hide private values if keys collide.
  - Decrypt path hard-fails when `CipherType` missing or unsupported.
  - Extensibility depends on correctly populating `cipherMap`; missing registration causes runtime errors.

- **Study notes**
  - Encryption metadata is incomplete until caller consumes stream and calls `Finalizer`.
  - Private/public option split is core to recipient sharing and dedup semantics.

---

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/blockcipher/blockcipher_aes_ctr.go`

- **Purpose**
  - Implements `LayerBlockCipher` using AES-256-CTR for encryption/decryption plus HMAC-SHA256 integrity protection.

- **Important symbols / configuration**
  - `AESCTRLayerBlockCipher` state: `keylen`, stream state, HMAC state, expected HMAC, completion flag.
  - `NewAESCTRLayerBlockCipher(bits int)`: currently only accepts `256`.
  - `init(...)`:
    - Validates key length.
    - Uses provided `nonce` (`CipherOptions["nonce"]`) or generates random `aes.BlockSize` nonce.
    - Initializes CTR stream and HMAC using the symmetric key.
    - Requires `Public.Hmac` for decryption.
  - `aesctrcryptor.Read`:
    - Encrypt mode: XOR first, then HMAC ciphertext (“encrypt-then-MAC” behavior).
    - Decrypt mode: HMAC ciphertext before XOR; verifies HMAC at EOF.
  - `Encrypt(...)` finalizer:
    - Fails if stream not fully read (`doneEncrypting == false`).
    - Publishes final `Public.Hmac`.
  - `Decrypt(...)` wraps reader with `utils.NewDelayedReader(..., 1024*10)`.

- **Dependencies**
  - Crypto: `crypto/aes`, `cipher`, `hmac`, `rand`, `sha256`.
  - IO/hash: `io`, `hash`.
  - External utils: `github.com/containers/ocicrypt/utils` (`FillBuffer`, `NewDelayedReader`).

- **Integration role**
  - Concrete cipher backend registered by handler in `blockcipher.go`.
  - Exchanges metadata through `LayerBlockCipherOptions` (`nonce` in private options, `hmac` in public options).

- **Risks / caveats**
  - Object is stateful and mutable per operation; likely unsafe for concurrent/reused calls on one instance.
  - Integrity is checked only at EOF; downstream consumers may process plaintext before authentication completes.
  - Same symmetric key is used for CTR encryption and HMAC keying (works functionally, but key separation is typically preferred).
  - Error message prints actual HMAC with `%s` (string formatting) instead of hex, reducing diagnostics clarity.

- **Study notes**
  - Nonce persistence is mandatory for successful decryption; it is returned via `Private.CipherOptions["nonce"]`.
  - Caller must drain encrypt reader before finalizer to obtain HMAC and complete metadata.

