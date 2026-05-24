# Research: sources/virtualization-containers/buildah/vendor/github.com/go-jose/go-jose/v4/cipher/concat_kdf.go

Source group: `group-027693-27716ea9e195`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/go-jose/go-jose/v4/cipher/cbc_hmac.go`

- **Purpose**
  - Implements JOSE-style AEAD using **AES-CBC + HMAC** (encrypt-then-MAC), used for JWE CBC-HS modes.
- **Important symbols/config**
  - `NewCBCHMAC(key, newBlockCipher)` splits input key into `integrityKey` and `encryptionKey` (half/half).
  - Hash selection by half-key length: `16 -> SHA-256`, `24 -> SHA-384`, `32 -> SHA-512`.
  - `cbcAEAD` implements `cipher.AEAD` with `NonceSize() = 16`.
  - `computeAuthTag(aad, nonce, ciphertext)` MACs `AAD || nonce || ciphertext || len(AAD in bits)` and truncates to `authtagBytes`.
  - PKCS#7-like padding via `padBuffer` / `unpadBuffer`.
- **Dependencies**
  - Go stdlib crypto: `cipher`, `hmac`, `sha256`, `sha512`, `subtle`, `encoding/binary`, `bytes`.
- **Integration role**
  - Core symmetric content encryption/decryption primitive for JOSE/JWE algorithms in the vendored `go-jose` stack.
- **Risks / caveats**
  - No explicit key-size validation fallback: unsupported half-key size leaves `hash` nil, which will fail later.
  - `NonceSize()` is fixed at 16; assumes block cipher with 16-byte block (AES). Non-AES block ciphers can misbehave/panic.
  - `padBuffer`/`computeAuthTag` allocate full temporary buffers; may impact large-message memory use.
- **Study notes**
  - Compare against RFC 7518 CBC-HMAC construction details (AAD length encoding, tag truncation, EtM order).

---

### `sources/virtualization-containers/buildah/vendor/github.com/go-jose/go-jose/v4/cipher/concat_kdf.go`

- **Purpose**
  - Implements **Concat KDF** as a streaming `io.Reader` for JOSE ECDH key derivation.
- **Important symbols/config**
  - `NewConcatKDF(hash, z, algID, ptyUInfo, ptyVInfo, supPubInfo, supPrivInfo)` prebuilds `info`.
  - `concatKDF.Read(out)` emits hash blocks of `counter || z || info`, caching remainder between reads.
  - Counter `i` starts at `1` (`uint32`, big-endian).
- **Dependencies**
  - `crypto.Hash`, `hash.Hash`, `encoding/binary`, `io`.
- **Integration role**
  - Used by ECDH-ES derivation path to produce CEK/KDF output bytes for JWE key management.
- **Risks / caveats**
  - No guard on `uint32` counter overflow for extremely large outputs.
  - Assumes provided `crypto.Hash` is usable (`hash.New()`).
- **Study notes**
  - Map parameters to NIST SP 800-56A concat KDF fields and JOSE header-driven inputs.

---

### `sources/virtualization-containers/buildah/vendor/github.com/go-jose/go-jose/v4/cipher/ecdh_es.go`

- **Purpose**
  - Implements **ECDH-ES** shared-key derivation for JOSE using ECDH + Concat KDF (SHA-256).
- **Important symbols/config**
  - `DeriveECDHES(alg, apuData, apvData, priv, pub, size)`:
    - length-prefixes `alg`, `apu`, `apv`,
    - builds `supPubInfo = keydatalen(bits)`,
    - runs `ScalarMult(pub, priv.D)`,
    - left-pads `z` to full coordinate width (`dSize`),
    - derives `size` bytes from `NewConcatKDF`.
  - Hard limit: `size <= 1<<16` else panic.
  - Panics if peer pubkey not on curve.
- **Dependencies**
  - `crypto`, `crypto/ecdsa`, `crypto/elliptic`, `encoding/binary`, `bytes`.
- **Integration role**
  - JOSE key-agreement primitive for ECDH-ES and ECDH-ES+KW flows.
- **Risks / caveats**
  - Uses `panic` for invalid inputs (size/curve mismatch); callers must validate to avoid process-level failures.
  - Assumes keys are already validated and same-curve.
- **Study notes**
  - Padding of `z` is critical interoperability detail; review against JWA ECDH-ES examples.

---

### `sources/virtualization-containers/buildah/vendor/github.com/go-jose/go-jose/v4/cipher/key_wrap.go`

- **Purpose**
  - Implements NIST/RFC-style **AES Key Wrap / Unwrap** for wrapping CEKs in JWE key-management modes.
- **Important symbols/config**
  - `defaultIV = A6A6A6A6A6A6A6A6` integrity check constant.
  - `KeyWrap(block, cek)` requires CEK length multiple of 8, runs 6*n rounds, outputs `(n+1)*8`.
  - `KeyUnwrap(block, ciphertext)` reverses rounds; verifies recovered A register equals `defaultIV` (constant-time compare).
- **Dependencies**
  - `crypto/cipher`, `crypto/subtle`, `encoding/binary`, `errors`.
- **Integration role**
  - Supports JWE encrypted key handling for AES Key Wrap-based algorithms.
- **Risks / caveats**
  - No explicit check that `block.BlockSize()==16`; non-AES block implementations may panic or be invalid semantically.
  - Input validation is size-based only; algorithm selection/enforcement happens at higher layers.
- **Study notes**
  - Good candidate to cross-check with RFC 3394 / RFC 7518 test vectors for interoperability and failure behavior.

