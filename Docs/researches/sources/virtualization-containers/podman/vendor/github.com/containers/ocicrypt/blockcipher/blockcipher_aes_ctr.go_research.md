# Research: sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/blockcipher/blockcipher_aes_ctr.go

Source group: `group-035156-7f1dd1d51444`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/blockcipher/blockcipher.go`

**Purpose**
- Defines the block-cipher abstraction for OCI layer encryption/decryption and a handler that dispatches by cipher type.
- Establishes public/private metadata containers used alongside encrypted layer blobs.

**Important symbols / configuration**
- `LayerCipherType` and constant `AES256CTR = "AES_256_CTR_HMAC_SHA256"`.
- `PrivateLayerBlockCipherOptions`: sensitive fields (`SymmetricKey`, optional `Digest`, private `CipherOptions`).
- `PublicLayerBlockCipherOptions`: public fields (`CipherType`, `Hmac`, public `CipherOptions`).
- `LayerBlockCipher` interface: `GenerateKey`, `Encrypt`, `Decrypt`.
- `LayerBlockCipherHandler`: `cipherMap` registry; currently initialized with AES-CTR 256-bit only.
- `Finalizer`: post-stream callback returning final encryption metadata.
- `GetOpt`: resolves option key from public first, then private map.

**Dependencies**
- Standard: `errors`, `fmt`, `io`.
- External: `github.com/opencontainers/go-digest` (`Digest` type only in this file).

**Integration role**
- Entry point for higher-level image-layer crypto flows: picks algorithm, generates key, starts stream transform, and returns metadata via `Finalizer`.
- Ensures `CipherType` is set at finalize time (`wrapFinalizerWithType`) so downstream consumers know how to decrypt.

**Risks / gotchas**
- Handler stores cipher implementations in a map; if implementation is stateful (AES-CTR one is), shared-instance concurrency can be unsafe.
- `Encrypt` requires caller to consume stream fully before calling finalizer; otherwise finalize fails.
- `Digest` exists in options but is not populated/validated by these methods (verification responsibility is elsewhere).

**Study notes**
- Metadata separation is intentional: recipient-shareable fields in `Public`, key/secret material in `Private`.
- The handler pattern is extensible for future OCI cipher types, but only one is currently registered.

---

## FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/blockcipher/blockcipher_aes_ctr.go`

**Purpose**
- Implements `LayerBlockCipher` using AES-CTR for streaming encryption/decryption plus HMAC-SHA256 integrity.

**Important symbols / configuration**
- `AESCTRLayerBlockCipher`: mutable stream state (`reader`, `stream`, `hmac`, `err`, `doneEncrypting`, etc.).
- `NewAESCTRLayerBlockCipher(bits int)`: only accepts `256` (key length `32` bytes).
- `init(...)`:
  - Validates symmetric key length.
  - Uses `nonce` from options or generates random `aes.BlockSize` (16 bytes).
  - Initializes CTR stream and HMAC with same symmetric key.
  - Requires expected HMAC on decrypt.
- `aesctrcryptor.Read`:
  - Encrypt path: XOR first, then HMAC ciphertext (encrypt-then-MAC).
  - Decrypt path: HMAC ciphertext before XOR; on EOF compares expected vs computed HMAC.
- `Encrypt(...)` returns reader + finalizer; finalizer emits `Public.Hmac` once full read completed.
- `Decrypt(...)` wraps reader with `utils.NewDelayedReader(..., 1024*10)` and returns options including nonce.

**Dependencies**
- Standard crypto: `aes`, `cipher`, `hmac`, `rand`, `sha256`, `hash`.
- IO/error/fmt.
- External utility: `github.com/containers/ocicrypt/utils` (`FillBuffer`, `NewDelayedReader`).

**Integration role**
- Concrete implementation plugged into handler’s `cipherMap` for `AES_256_CTR_HMAC_SHA256`.
- Produces/consumes nonce + HMAC metadata expected by layer crypto metadata pipeline.

**Risks / gotchas**
- **Concurrency/state risk:** instance fields are mutated per operation; sharing one `AESCTRLayerBlockCipher` across concurrent encrypt/decrypt calls can race/corrupt state.
- Finalizer fails unless reader reached EOF (`doneEncrypting`), so partial reads break metadata completion.
- Error string formatting inconsistency in HMAC mismatch (`exp` hex, `actual` formatted as string) reduces diagnostics quality.
- Same key used for CTR and HMAC; acceptable in many practical constructions here, but cryptographic design choices should be reviewed against project threat model/spec.

**Study notes**
- Decrypt path’s delayed reader likely reduces chance of releasing plaintext before integrity checking has progressed.
- Nonce is carried in `Private.CipherOptions`; `GetOpt` allows fallback from either public/private maps.

