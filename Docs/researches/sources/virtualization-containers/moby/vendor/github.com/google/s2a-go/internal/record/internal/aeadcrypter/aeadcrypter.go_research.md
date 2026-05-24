# Research: sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/record/internal/aeadcrypter/aeadcrypter.go

Source group: `group-033447-4d50af71e673`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/record/internal/aeadcrypter/aeadcrypter.go`

- **Purpose**: Defines the core AEAD abstraction (`S2AAEADCrypter`) used by S2A record-layer code, decoupling callers from concrete cipher choices.
- **Important symbols/configuration**:
  - `Encrypt(dst, plaintext, nonce, aad []byte) ([]byte, error)`
  - `Decrypt(dst, ciphertext, nonce, aad []byte) ([]byte, error)`
  - `TagSize() int`
  - Overlap contract is explicit: buffers may fully overlap or not at all.
- **Dependencies**: None in this file; pure interface contract.
- **Integration role**: Common interface consumed by higher record-protocol logic so AES-GCM and ChaCha20-Poly1305 can be swapped behind one API.
- **Risks**:
  - Interface does not enforce nonce lifecycle/uniqueness; misuse risk is pushed to callers.
  - No explicit method for nonce size discovery, so callers must know package constants.
- **Study notes**: This file is the seam for dependency injection and algorithm agility; most behavioral/security details live in implementations and shared helpers.

---

### `sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/record/internal/aeadcrypter/aesgcm.go`

- **Purpose**: Implements `S2AAEADCrypter` for AES-GCM.
- **Important symbols/configuration**:
  - Key-size constants: `AES128GCMKeySize = 16`, `AES256GCMKeySize = 32`.
  - Constructor: `NewAESGCM(key []byte)` validates key length, builds `aes.NewCipher` then `cipher.NewGCM`.
  - Struct: `aesgcm{aead cipher.AEAD}` delegates to shared `encrypt`/`decrypt`.
  - `TagSize()` returns shared `TagSize` constant (16 bytes).
- **Dependencies**:
  - Standard library: `crypto/aes`, `crypto/cipher`, `fmt`.
  - Shared package helpers in `common.go`.
- **Integration role**: AES-based backend for S2A record encryption; constructor is the gate where key validity is enforced.
- **Risks**:
  - Nonce-size enforcement is not here (it occurs in shared helper); consumers may assume constructor handles all validation.
  - Security depends on upstream nonce management and key rotation policies, not encoded in this type.
- **Study notes**: Thin adapter pattern; almost all operational semantics (buffer handling, nonce checks, error wrapping) come from `common.go`.

---

### `sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/record/internal/aeadcrypter/chachapoly.go`

- **Purpose**: Implements `S2AAEADCrypter` for ChaCha20-Poly1305.
- **Important symbols/configuration**:
  - Key-size constant: `Chacha20Poly1305KeySize = 32`.
  - Constructor: `NewChachaPoly(key []byte)` enforces fixed 32-byte key and calls `chacha20poly1305.New`.
  - Struct: `chachapoly{aead cipher.AEAD}` with shared `Encrypt`/`Decrypt` logic.
  - `TagSize()` returns shared `TagSize` (16).
- **Dependencies**:
  - Standard lib: `crypto/cipher`, `fmt`.
  - External: `golang.org/x/crypto/chacha20poly1305`.
  - Shared helpers in `common.go`.
- **Integration role**: Non-AES AEAD backend, likely selected by negotiated cipher suite in higher protocol layers.
- **Risks**:
  - Same caller-side nonce management risk as AES path.
  - Vendor dependency versioning (`x/crypto`) can affect behavior/perf/security fixes.
- **Study notes**: Parallel structure to AES-GCM implementation improves interchangeability and keeps cipher-specific logic minimal.

---

### `sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/record/internal/aeadcrypter/common.go`

- **Purpose**: Centralizes shared constants and common encrypt/decrypt buffer mechanics for AEAD implementations.
- **Important symbols/configuration**:
  - Constants:
    - `TagSize = 16`
    - `NonceSize = 12`
    - `SHA256DigestSize = 32`
    - `SHA384DigestSize = 48`
  - `sliceForAppend(in, n)` grows/extends destination with minimal allocations.
  - `encrypt(aead, dst, plaintext, nonce, aad)`:
    - Enforces `NonceSize`.
    - Pre-allocates for `len(plaintext)+TagSize`.
    - Copies plaintext into output window before `aead.Seal`.
  - `decrypt(aead, dst, ciphertext, nonce, aad)`:
    - Enforces `NonceSize`.
    - Calls `aead.Open`.
    - Wraps auth failures as `message auth failed: ...`.
- **Dependencies**: `crypto/cipher`, `fmt`.
- **Integration role**: Shared correctness/performance core for both AES-GCM and ChaCha20-Poly1305 wrappers; standardizes nonce checks and error shape.
- **Risks**:
  - Hardcoded `NonceSize`/`TagSize` assumes only 12-byte nonce, 16-byte tag AEAD variants; extension to other AEAD profiles would require code changes.
  - Error wrapping includes underlying error text; usually fine, but can couple tests/log parsing to message strings.
  - No guardrails against nonce reuse across records.
- **Study notes**:
  - The explicit overlap/allocation strategy is performance-oriented and avoids extra reallocation when `dst` has capacity.
  - `sliceForAppend` behavior is key to understanding in-place encryption and memory reuse semantics.

