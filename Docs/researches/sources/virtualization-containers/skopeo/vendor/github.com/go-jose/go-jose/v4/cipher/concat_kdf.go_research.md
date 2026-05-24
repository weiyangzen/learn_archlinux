# Research: sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/cipher/concat_kdf.go

Source group: `group-037301-ecb12557420d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/cipher/cbc_hmac.go`

- **Purpose:** Implements a JOSE-style AEAD using `AES-CBC + HMAC` (encrypt-then-MAC), with PKCS#7-like padding and truncated auth tags.
- **Important symbols/config:**
  - `NewCBCHMAC(key, newBlockCipher)` splits input key into `integrityKey` and `encryptionKey`.
  - `cbcAEAD` implements `cipher.AEAD` (`NonceSize`, `Overhead`, `Seal`, `Open`).
  - `computeAuthTag(aad, nonce, ciphertext)` MACs `aad || nonce || ciphertext || bitlen(aad)` and truncates to `authtagBytes`.
  - `nonceBytes = 16`; expected IV/nonce size is fixed 16 bytes (AES-CBC block size assumption).
  - `hash` selection by half-key size: 16→SHA-256, 24→SHA-384, 32→SHA-512.
- **Dependencies:** `crypto/cipher`, `crypto/hmac`, `crypto/sha256`, `crypto/sha512`, `crypto/subtle`, `encoding/binary`, `bytes`.
- **Integration role:** Core primitive used by higher-level JWE paths needing `AxxxCBC-HSyyy` content encryption behavior in vendored `go-jose`.
- **Risks/edge cases:**
  - No explicit validation for unsupported key lengths; unknown half-size leaves `hash` nil and can panic later.
  - `Seal/Open` rely on caller passing correct nonce length; underlying CBC encrypter/decrypter will panic on wrong IV size.
  - `unpadBuffer` uses `bytes.HasSuffix`, not constant-time; acceptable after MAC verification, but still notable.
- **Study notes:** Good example of encrypt-then-MAC ordering and constant-time tag comparison. `resize`/buffer handling avoids in-place corruption and supports `dst` appending per Go AEAD conventions.

---

## `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/cipher/concat_kdf.go`

- **Purpose:** Implements Concat KDF (NIST SP 800-56A style) as an `io.Reader`, generating arbitrary-length key stream from shared secret + context.
- **Important symbols/config:**
  - `concatKDF` state: `z`, `info`, counter `i`, `cache`, `hasher`.
  - `NewConcatKDF(...)` concatenates `algID || ptyUInfo || ptyVInfo || supPubInfo || supPrivInfo`.
  - `Read(out)` loops hash blocks over `counter || z || info`, caching remainder for partial reads.
- **Dependencies:** `crypto.Hash`, `encoding/binary`, `hash`, `io`.
- **Integration role:** Utility KDF consumed by ECDH-ES derivation (`ecdh_es.go`) to produce CEK/KEK material.
- **Risks/edge cases:**
  - Counter overflow (`uint32`) is not guarded; practically unreachable for normal JOSE key sizes.
  - Assumes provided `crypto.Hash` is available and initialized correctly by caller.
- **Study notes:** Reader abstraction is clean for variable output sizes and avoids manual block assembly in callers.

---

## `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/cipher/ecdh_es.go`

- **Purpose:** Derives JOSE ECDH-ES key material from EC key pair via ECDH shared secret + Concat KDF.
- **Important symbols/config:**
  - `DeriveECDHES(alg, apuData, apvData, priv, pub, size)`:
    - length-prefixes `alg`, `apu`, `apv`;
    - sets `supPubInfo` as output bit length;
    - computes `z = ScalarMult(pub, priv.D)`;
    - left-pads `z` to curve coordinate size (`dSize`);
    - runs `NewConcatKDF(crypto.SHA256, ...)`.
  - `size > 1<<16` panics.
  - Curve mismatch (`pub` not on `priv` curve) panics.
- **Dependencies:** `crypto`, `crypto/ecdsa`, `crypto/elliptic`, `encoding/binary`, `bytes`; depends on `NewConcatKDF`.
- **Integration role:** Key agreement primitive for JWE `ECDH-ES` modes in `go-jose`.
- **Risks/edge cases:**
  - Uses `panic` for invalid inputs instead of returning error; caller must pre-validate.
  - Hardcoded SHA-256 aligns with common JOSE ECDH-ES usage, but limits algorithm agility in this helper.
- **Study notes:** Padding `z` to full coordinate width is a critical correctness detail; without it, derived keys can be inconsistent across implementations.

---

## `sources/virtualization-containers/skopeo/vendor/github.com/go-jose/go-jose/v4/cipher/key_wrap.go`

- **Purpose:** Implements AES Key Wrap / Unwrap (RFC 3394 pattern used by JWE `AxxxKW`).
- **Important symbols/config:**
  - `defaultIV = A6A6A6A6A6A6A6A6`.
  - `KeyWrap(block, cek)` requires CEK length multiple of 8; performs 6*n wrapping rounds.
  - `KeyUnwrap(block, ciphertext)` reverses rounds, then constant-time checks recovered IV against `defaultIV`.
  - References RFC7518 sections in comments.
- **Dependencies:** `crypto/cipher`, `crypto/subtle`, `encoding/binary`, `errors`.
- **Integration role:** KEK-based wrapping/unwrapping for JWE encrypted key handling.
- **Risks/edge cases:**
  - Caller must provide correct AES block instance; function does not enforce cipher type.
  - Input size validation is minimal (block-multiple and minimum length), consistent with primitive-level API.
- **Study notes:** Implementation follows standard round structure (`t` counter xor into A register) and uses constant-time IV verification on unwrap failure path.

