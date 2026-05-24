# Research: sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/blockcipher/blockcipher_aes_ctr.go

Source group: `group-027643-536ef04ad9fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/blockcipher/blockcipher.go`

**Purpose**
Defines the block-cipher abstraction and dispatch layer for OCI layer encryption/decryption, including shared option structs and a default handler wiring supported algorithms.

**Important symbols / configuration**
- `LayerCipherType` and constant `AES256CTR = "AES_256_CTR_HMAC_SHA256"`.
- `PrivateLayerBlockCipherOptions`:
  - Sensitive fields: `SymmetricKey`, `Digest`, private `CipherOptions`.
- `PublicLayerBlockCipherOptions`:
  - Public metadata: `CipherType`, `Hmac`, public `CipherOptions`.
- `LayerBlockCipherOptions`: bundles `Public` + `Private`.
- `LayerBlockCipher` interface:
  - `GenerateKey()`, `Encrypt(...)`, `Decrypt(...)`.
- `LayerBlockCipherHandler` with `cipherMap` registry.
- `Finalizer`: deferred metadata producer after full stream write.
- `GetOpt(key)` searches public options first, then private.
- `NewLayerBlockCipherHandler()` registers AES-256-CTR via `NewAESCTRLayerBlockCipher(256)`.

**Dependencies**
- Standard libs: `errors`, `fmt`, `io`.
- External: `github.com/opencontainers/go-digest` for plaintext digest metadata carrier.

**Integration role**
- Entry point for callers that only know cipher type string.
- Encrypt flow: resolve cipher -> generate key -> start stream encryption -> wrap finalizer to stamp `CipherType`.
- Decrypt flow: requires `opt.Public.CipherType`; dispatches to concrete implementation.
- Acts as compatibility seam for adding more cipher backends later.

**Risks / edge cases**
- `GetOpt` precedence (public over private) can surprise if keys overlap.
- `Digest` is documented but not populated by encrypt/decrypt here; upstream must manage it.
- Finalizer contract is strict: if caller doesn’t fully drain/write stream, metadata finalization fails downstream.

**Study notes**
- This file is orchestration/API boundary, not crypto logic.
- Cipher extensibility is map-based; adding algorithms requires constant + constructor registration + implementation.

---

### `sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/blockcipher/blockcipher_aes_ctr.go`

**Purpose**
Implements concrete `LayerBlockCipher` using AES-CTR for confidentiality plus HMAC-SHA256 for integrity/authentication (“encrypt-then-MAC” behavior over ciphertext).

**Important symbols / configuration**
- `AESCTRLayerBlockCipher` stateful stream engine:
  - `keylen`, `reader`, `encrypt`, `stream`, `hmac`, `expHmac`, `doneEncrypting`, `err`.
- `NewAESCTRLayerBlockCipher(bits int)`:
  - Only supports `256` bits; returns error otherwise.
- `init(...)`:
  - Validates key length.
  - Loads/generates `nonce` (`aes.BlockSize` bytes) via `opts.GetOpt("nonce")` or RNG.
  - Builds `cipher.NewCTR(...)`.
  - Uses same symmetric key as HMAC key.
  - On decrypt, requires expected HMAC in `opts.Public.Hmac`.
  - Returns options with private `CipherOptions["nonce"]`.
- `aesctrcryptor.Read`:
  - Reads input, HMACs ciphertext, XORs CTR keystream in place.
  - Decrypt: verifies HMAC at EOF before final return.
  - Encrypt: marks `doneEncrypting` at EOF for finalizer gating.
- `Encrypt(...)`:
  - Returns streaming reader + finalizer.
  - Finalizer fails unless stream fully consumed.
  - Finalizer emits computed `Public.Hmac`.
- `Decrypt(...)`:
  - Wraps reader in `utils.NewDelayedReader(..., 10KiB)` and returns derived options.

**Dependencies**
- Crypto: `crypto/aes`, `cipher`, `hmac`, `rand`, `sha256`.
- I/O/errors/fmt/hash.
- External utility: `github.com/containers/ocicrypt/utils`:
  - `FillBuffer` (read loop behavior),
  - `NewDelayedReader` (buffered/delayed error propagation behavior).

**Integration role**
- Registered by handler as implementation for `AES_256_CTR_HMAC_SHA256`.
- Provides stream-safe read-based transform usable during layer blob copy pipelines.
- Produces/consumes nonce + HMAC metadata through `LayerBlockCipherOptions`.

**Risks / edge cases**
- Object is stateful and mutable; unsafe for concurrent reuse across streams.
- HMAC checked only at EOF: consumers must read full stream to detect tampering.
- Error message prints expected/actual HMAC bytes (potentially sensitive in logs).
- Same key used for AES-CTR and HMAC (design choice; acceptable in some constructions but worth cryptographic review).
- Finalizer dependency on full read can cause integration bugs if writers/consumers stop early.

**Study notes**
- Nonce lifecycle is critical: generated once per encryption, must be preserved for decrypt.
- Integrity is over ciphertext (encrypt-then-MAC pattern), not plaintext.
- Decrypt path’s delayed reader suggests pipeline-friendly behavior for chunked consumers, but error timing may be deferred.

