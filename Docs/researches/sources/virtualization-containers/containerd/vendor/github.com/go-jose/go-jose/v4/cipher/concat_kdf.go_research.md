# Research: sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/cipher/concat_kdf.go

Source group: `group-028862-166b929cf293`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/cipher/cbc_hmac.go`

- **Purpose**
  - Implements JOSE-style AEAD construction using `AES-CBC + HMAC` (encrypt-then-MAC) behind Go’s `cipher.AEAD` interface.
  - Provides padding helpers and buffer resizing utilities used by this mode.

- **Important symbols / configuration**
  - `NewCBCHMAC(key, newBlockCipher)` splits input key into:
    - `integrityKey` (HMAC key) and `encryptionKey` (block cipher key).
    - Hash selection by half-key size: `16->SHA-256`, `24->SHA-384`, `32->SHA-512`.
  - `cbcAEAD` fields: `hash`, `authtagBytes`, `integrityKey`, `blockCipher`.
  - `NonceSize()` fixed at `16` (`nonceBytes`), matching CBC IV size expectation.
  - `Overhead()` = block size padding worst case + auth tag bytes.
  - `Seal`:
    - PKCS#7-like padding (`padBuffer`), CBC encrypt, then HMAC over `AAD || nonce || ciphertext || len(AAD in bits)`.
  - `Open`:
    - Verifies tag in constant time before decryption, then CBC decrypt + padding removal (`unpadBuffer`).

- **Dependencies**
  - `crypto/cipher`, `crypto/hmac`, `crypto/sha256`, `crypto/sha512`, `crypto/subtle`, `encoding/binary`, `bytes`, `hash`.
  - Internal helpers: `resize`, `padBuffer`, `unpadBuffer`.

- **Integration role**
  - Core symmetric content encryption path for JWE algorithms using CBC-HMAC families (e.g., A128CBC-HS256 style construction).
  - Exposed as AEAD to higher JOSE layers for uniform encrypt/decrypt handling.

- **Risks / sharp edges**
  - `NewCBCHMAC` does not reject unsupported key lengths explicitly; invalid half-size leaves `hash` nil and likely panics later.
  - `Seal/Open` rely on caller-supplied nonce length; mismatch with block size may panic via CBC constructor.
  - `unpadBuffer` uses `bytes.HasSuffix` (not constant-time). Since tag check occurs first, padding oracle exposure is mitigated but still worth scrutiny.
  - Uses `panic`-prone size conversions minimally, but many `uint64` allocations should still be reviewed for large untrusted sizes.

- **Study notes**
  - Clear encrypt-then-MAC ordering with pre-decrypt tag verification.
  - AAD length encoding (`uint64` bits) aligns with JOSE/CBC-HMAC spec pattern.
  - Helper `resize` avoids repeated reallocations and supports `dst` append semantics of `AEAD`.

---

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/cipher/concat_kdf.go`

- **Purpose**
  - Implements Concat KDF as an `io.Reader`, generating arbitrary-length derived key stream from shared secret + context fields.

- **Important symbols / configuration**
  - `concatKDF` state: `z` (shared secret), `info` (OtherInfo concat), counter `i` (`uint32`, starts at 1), output `cache`, reusable `hasher`.
  - `NewConcatKDF(hash, z, algID, ptyUInfo, ptyVInfo, supPubInfo, supPrivInfo)` pre-concatenates info fields.
  - `Read(out)` emits bytes by hashing: `counter || z || info`, increments counter each block, caches remainder.

- **Dependencies**
  - `crypto` (hash selection), `hash`, `encoding/binary`, `io`.

- **Integration role**
  - KDF primitive used by ECDH-ES key agreement flow (`ecdh_es.go`) for JOSE-compliant key derivation.

- **Risks / sharp edges**
  - Counter wraparound (`uint32`) is not guarded; extremely large reads could cycle.
  - `binary.Write` error intentionally ignored; valid for hash writer, but silently assumes invariants.
  - `hash.New()` validity depends on caller-provided `crypto.Hash` being available.

- **Study notes**
  - Reader abstraction is convenient for variable key sizes.
  - Cached remainder logic avoids recomputing hash blocks when `Read` requests partial output.

---

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/cipher/ecdh_es.go`

- **Purpose**
  - Implements ECDH-ES key derivation for JWE/JWA using ECDH shared secret + Concat KDF (SHA-256).

- **Important symbols / configuration**
  - `DeriveECDHES(alg, apuData, apvData, priv, pub, size)`:
    - Enforces `size <= 1<<16` via panic.
    - Length-prefixes `alg`, `apu`, `apv` using `lengthPrefixed`.
    - Computes `supPubInfo = keydatalen(bits)` as 4-byte BE.
    - Checks `pub` on `priv` curve (`IsOnCurve`) and panics otherwise.
    - Computes `z = ScalarMult(pub, priv.D)`.
    - Left-pads `z` to fixed coordinate byte length (`dSize(curve)`) to avoid dropped leading zeros.
    - Runs `NewConcatKDF(crypto.SHA256, ...)` and fills key bytes.
  - Helpers:
    - `dSize(curve)` computes coordinate octet length from field prime bit length.
    - `lengthPrefixed(data)` adds 4-byte BE length.

- **Dependencies**
  - `crypto`, `crypto/ecdsa`, `crypto/elliptic`, `encoding/binary`, `bytes`.
  - Internal dependency: `NewConcatKDF`.

- **Integration role**
  - Key agreement component for ECDH-based JWE algorithms, supplying CEK or key-encryption key material to higher JOSE layers.

- **Risks / sharp edges**
  - Uses `panic` for invalid size/curve mismatch; callers must pre-validate or recover.
  - Curve check only verifies point-on-curve, not broader key validation policy.
  - `ScalarMult` result handling ignores second return value (fine for API shape but worth noting).

- **Study notes**
  - Zero-padding of `z` is critical correctness detail for interoperability.
  - Encoded context fields match JOSE Concat KDF OtherInfo structure expectations.

---

### `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/cipher/key_wrap.go`

- **Purpose**
  - Implements AES Key Wrap / Unwrap (RFC 3394-style NIST key wrap) for JOSE encrypted key handling.

- **Important symbols / configuration**
  - `defaultIV` = `A6A6A6A6A6A6A6A6` integrity check constant.
  - `KeyWrap(block, cek)`:
    - Requires CEK length multiple of 8 bytes.
    - Initializes `R[i]` blocks and `A=IV`, then performs `6*n` rounds:
      - `B = AES(A | R[t mod n])`, `A = MSB(B) xor t`, `R[...] = LSB(B)`.
    - Outputs `A | R[1..n]`.
  - `KeyUnwrap(block, ciphertext)`:
    - Validates length (`>=16`, multiple of 8), derives `n`.
    - Reverse rounds from `t=6*n-1..0` with decrypt.
    - Constant-time checks recovered `A == defaultIV`.
    - Returns concatenated `R` blocks.

- **Dependencies**
  - `crypto/cipher`, `crypto/subtle`, `encoding/binary`, `errors`.

- **Integration role**
  - Used by JWE key management modes (`AxxxKW`, and related wrapped CEK handling) to protect/deprotect CEKs.

- **Risks / sharp edges**
  - Assumes provided `cipher.Block` is correct algorithm/key size (typically AES); not enforced by type.
  - Only default-IV variant implemented; no explicit support for alternative IV/padding variants (e.g., RFC 5649).
  - Error strings are generic; debugging malformed inputs may need external tracing.

- **Study notes**
  - Constant-time IV compare in unwrap avoids trivial timing leak on integrity check.
  - Round structure and `t` xor handling closely mirror RFC/NIST pseudocode, useful for cross-checking test vectors.

