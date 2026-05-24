# Research: sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/blockcipher/blockcipher_aes_ctr.go

Source group: `group-028815-3e9dda6df2af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/blockcipher/blockcipher.go`

**Purpose**
- Defines the block-cipher abstraction used by ocicrypt for layer encryption/decryption.
- Provides shared option structs (public/private metadata) and a handler that dispatches by cipher type.

**Important symbols / configuration**
- `LayerCipherType` and constant `AES256CTR` (`"AES_256_CTR_HMAC_SHA256"`): algorithm identifier stored in layer metadata.
- `PrivateLayerBlockCipherOptions`: sensitive fields (`SymmetricKey`, optional `Digest`, private `CipherOptions` like nonce).
- `PublicLayerBlockCipherOptions`: non-sensitive fields (`CipherType`, `Hmac`, public `CipherOptions`).
- `LayerBlockCipher` interface: `GenerateKey`, `Encrypt`, `Decrypt`.
- `Finalizer`: post-stream callback to emit finalized metadata after full blob write.
- `LayerBlockCipherOptions.GetOpt`: resolves option key from public first, then private map.
- `LayerBlockCipherHandler`:
  - `Encrypt`: selects cipher, generates key, starts encryption, wraps finalizer to stamp `CipherType`.
  - `Decrypt`: requires `opt.Public.CipherType`, then dispatches to cipher.
  - `NewLayerBlockCipherHandler`: currently registers only `AES256CTR` via `NewAESCTRLayerBlockCipher(256)`.

**Dependencies**
- Standard: `errors`, `fmt`, `io`.
- External: `github.com/opencontainers/go-digest` for original data digest field.

**Integration role**
- Central algorithm router between higher-level image/layer code and concrete cipher implementations.
- Normal flow: caller streams data through `Encrypt`/`Decrypt`; encryption caller must execute finalizer after stream completion to persist HMAC/options/cipher type.

**Risks**
- If caller does not fully drain encrypted stream, finalizer fails (`Read()ing not complete` downstream) and metadata is incomplete.
- `GetOpt` priority (public before private) can mask private values if duplicate keys exist.
- Only one supported cipher type; unknown metadata fails hard with “unsupported cipher type”.

**Study notes**
- `Digest` is present but intentionally not populated by cipher `Encrypt`/`Decrypt`; digest management is external.
- Cipher-type stamping is deferred to wrapped finalizer, not immediate at `Encrypt` call time.

---

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/blockcipher/blockcipher_aes_ctr.go`

**Purpose**
- Implements `LayerBlockCipher` using AES-CTR for streaming confidentiality plus HMAC-SHA256 for integrity/authentication.

**Important symbols / configuration**
- `AESCTRLayerBlockCipher` state:
  - `keylen` (bytes), `reader`, `encrypt`, `stream`, `hmac`, `expHmac`, `doneEncrypting`, `err`.
- `NewAESCTRLayerBlockCipher(bits int)`:
  - Accepts only `256`; key length becomes `32` bytes.
- `init(...)`:
  - Validates symmetric key length.
  - Loads `nonce` from `CipherOptions` or generates random 16-byte nonce (`aes.BlockSize`).
  - Builds CTR stream and HMAC using same symmetric key.
  - For decrypt path, requires non-empty expected HMAC.
  - Returns options containing private `"nonce"`.
- `aesctrcryptor.Read`:
  - Reads chunks via `utils.FillBuffer`.
  - Decrypt path: computes HMAC over ciphertext before XOR and verifies at EOF.
  - Encrypt path: XOR first, then HMAC over ciphertext (“encrypt-then-MAC”), marks `doneEncrypting` at EOF.
- `Encrypt`:
  - Returns streaming reader and finalizer.
  - Finalizer requires full read completion, then publishes `Public.Hmac`.
- `Decrypt`:
  - Returns delayed reader via `utils.NewDelayedReader(..., 1024*10)` and updated options.

**Dependencies**
- Crypto: `crypto/aes`, `cipher`, `hmac`, `rand`, `sha256`.
- Standard: `errors`, `fmt`, `hash`, `io`.
- External: `github.com/containers/ocicrypt/utils` (`FillBuffer`, `NewDelayedReader`).

**Integration role**
- Concrete implementation plugged into `LayerBlockCipherHandler` for `AES_256_CTR_HMAC_SHA256`.
- Supplies nonce/HMAC metadata needed by recipients to decrypt and verify layers.

**Risks**
- Stateful struct is mutated per operation; sharing one `AESCTRLayerBlockCipher` instance concurrently would be unsafe.
- Same key used for CTR encryption and HMAC; acceptable in some constructions but less conservative than key separation.
- HMAC mismatch only appears at stream end; consumers may process data before final integrity failure if they don’t handle EOF/error semantics carefully.
- Finalizer depends on full stream consumption; partial reads break metadata emission.

**Study notes**
- Decrypt validates integrity over ciphertext (not plaintext), matching encrypt-then-MAC design.
- Nonce can come from either private or public options through `GetOpt`; this enables transport flexibility but requires key-name consistency (`"nonce"`).

