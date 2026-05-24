# Research: sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/cipher/concat_kdf.go

Source group: `group-035250-d3436a6f5708`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/cipher/cbc_hmac.go`

**Purpose**
Implements a JOSE-style AEAD construction using AES-CBC encryption plus HMAC authentication (CBC-HMAC), including PKCS#7-like padding, tag computation, and constant-time tag verification.

**Important symbols / configuration**
- `NewCBCHMAC(key, newBlockCipher)`: splits key into integrity/encryption halves; selects hash by half-key size:
  - 16 bytes -> `SHA-256`
  - 24 bytes -> `SHA-512/384`
  - 32 bytes -> `SHA-512`
- `cbcAEAD` implements `cipher.AEAD`:
  - `NonceSize()` is fixed at `16` (`nonceBytes`).
  - `Overhead()` = block size padding worst-case + auth tag length (`authtagBytes`).
- `Seal(...)`: pad -> CBC encrypt -> `computeAuthTag(aad || nonce || ciphertext || bitlen(aad))` -> append tag.
- `Open(...)`: split/verify tag first (constant-time) -> CBC decrypt -> unpad.
- Helpers: `resize`, `padBuffer`, `unpadBuffer`.

**Dependencies**
- Go stdlib crypto primitives: `crypto/cipher`, `crypto/hmac`, `crypto/sha256`, `crypto/sha512`, `crypto/subtle`.
- Binary encoding via `encoding/binary`.

**Integration role**
Provides AEAD behavior for JWE algorithms in the AES-CBC-HMAC family (e.g., A128CBC-HS256 style constructions), likely called by higher-level JWE encrypt/decrypt code in go-jose.

**Risks / edge cases**
- `NewCBCHMAC` does not reject unexpected key sizes; unsupported half-size leaves `hash` nil and can panic later in `hmac.New`.
- Nonce length is not explicitly checked before CBC encrypter/decrypter creation; invalid IV size will panic in stdlib CBC constructors.
- `unpadBuffer` uses `bytes.HasSuffix`, which is not constant-time; tag is checked before decryption/padding, reducing typical padding-oracle risk.
- `Overhead()` reports max padding + tag, while actual padding varies.

**Study notes**
- This is encrypt-then-MAC with AAD length encoded in bits (JOSE-compatible pattern).
- Authentication is verified before decryption, which is the critical ordering for CBC-based AEAD safety.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/cipher/concat_kdf.go`

**Purpose**
Implements Concat KDF as an `io.Reader`, producing arbitrary-length derived bytes from shared secret `z` and context `info`.

**Important symbols / configuration**
- `concatKDF` fields:
  - `z`: shared secret input.
  - `info`: concatenated KDF context fields.
  - `i`: 32-bit counter starting at `1`.
  - `cache`: leftover digest bytes between reads.
  - `hasher`: selected hash instance.
- `NewConcatKDF(hash, z, algID, ptyUInfo, ptyVInfo, supPubInfo, supPrivInfo)`:
  - concatenates context fields into `info` (caller is responsible for any length-prefix formatting required by spec).
- `Read(out)`:
  - emits cached bytes first, then iterates:
    `Hash(counter || z || info)`, increments counter, caches remainder.

**Dependencies**
- `crypto.Hash` for hash selection.
- `encoding/binary` for big-endian counter encoding.
- `hash`, `io`.

**Integration role**
Core KDF primitive used by ECDH-ES derivation (`ecdh_es.go`), mapping ECDH shared secret into CEK/KEK material per JOSE/JWA conventions.

**Risks / edge cases**
- No explicit limit check on number of rounds/counter overflow in `Read`; practical callers should bound requested output.
- No internal validation of `hash.Available()`; assumes caller provides usable hash.
- Thread safety: mutable state (`i`, `cache`) means instance should not be shared across goroutines.

**Study notes**
- Designed as streaming KDF output source, not one-shot function.
- Correctness of JOSE compliance depends heavily on caller formatting of `algID`/party info/suppPubInfo.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/cipher/ecdh_es.go`

**Purpose**
Derives key material for JOSE ECDH-ES using ECDH shared secret + Concat KDF (SHA-256), with JOSE-required context formatting.

**Important symbols / configuration**
- `DeriveECDHES(alg, apuData, apvData, priv, pub, size)`:
  - Panics if `size > 1<<16`.
  - Builds length-prefixed `algID`, `apu`, `apv`.
  - Builds `supPubInfo` as output size in **bits** (4-byte big-endian).
  - Validates peer point is on private key curve (`IsOnCurve`), else panic.
  - Computes ECDH via `ScalarMult(pub.X, pub.Y, priv.D.Bytes())`.
  - Left-pads `z` to full coordinate size (`dSize`) to avoid dropped leading zeros.
  - Uses `NewConcatKDF(crypto.SHA256, ...)` to read `size` bytes.
- `dSize(curve)`: octet length of field size.
- `lengthPrefixed(data)`: 4-byte length prefix + data.

**Dependencies**
- `crypto/ecdsa`, `crypto/elliptic`, `crypto`, `encoding/binary`, `bytes`.
- Internal dependency on `NewConcatKDF`.

**Integration role**
Implements JWE ECDH-ES key agreement output derivation, likely feeding key wrapping or direct content encryption key generation in higher-level JOSE flows.

**Risks / edge cases**
- Uses `panic` for invalid size/curve mismatch rather than returning error; callers must prevalidate or recover.
- Function assumes keys are otherwise valid (comment states caller responsibility).
- Uses `ecdsa` key types for ECDH math; acceptable in Go but semantically mixes signing/key-agreement domains.

**Study notes**
- Leading-zero padding of `z` is a critical interoperability detail.
- `size` is bytes externally, but encoded as bits in `supPubInfo` per spec.

---

### FILE: `sources/virtualization-containers/podman/vendor/github.com/go-jose/go-jose/v4/cipher/key_wrap.go`

**Purpose**
Implements NIST AES Key Wrap / Unwrap algorithm for wrapping CEKs, used by multiple JWE key management modes.

**Important symbols / configuration**
- `defaultIV`: fixed 8-byte `A6...A6` integrity check value (RFC/NIST standard).
- `KeyWrap(block, cek)`:
  - Requires `cek` length multiple of 8.
  - Performs 6*n rounds over 64-bit blocks using AES block encrypt and XOR with counter `t`.
  - Outputs `A || R[1]..R[n]`.
- `KeyUnwrap(block, ciphertext)`:
  - Validates minimum length and 8-byte alignment.
  - Reverse rounds using decrypt.
  - Constant-time compare of recovered `A` against `defaultIV`; fail if mismatch.
  - Returns concatenated `R[1]..R[n]`.

**Dependencies**
- `crypto/cipher` for block primitive.
- `encoding/binary` for counter encoding.
- `crypto/subtle` for constant-time IV check.
- `errors`.

**Integration role**
Supports JWE algorithms that wrap CEKs with AES Key Wrap (A128KW/A192KW/A256KW and ECDH-ES+KW variants).

**Risks / edge cases**
- Input validation is block-alignment based only; assumes caller chose correct AES key size and block type.
- Returns generic unwrap failure on IV mismatch (good for not leaking detail).
- Memory allocates per-block slices; acceptable for CEK-sized inputs but not optimized for very large data (usually not needed here).

**Study notes**
- This is key wrapping, not general data encryption; intended for small key material.
- Constant-time IV verification is a good hardening choice during unwrap failure handling.

