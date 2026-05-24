# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/crypto/pbkdf2/pbkdf2.go

Source group: `group-035011-e64376d78516`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/crypto/pbkdf2/pbkdf2.go`

### Purpose
Implements PBKDF2 key derivation (`RFC 2898 / PKCS #5 v2.0`) for deriving fixed-length cryptographic keys from low-entropy inputs (e.g., passwords) using HMAC + iteration hardening.

### Important symbols / configuration
- `func Key(password, salt []byte, iter, keyLen int, h func() hash.Hash) []byte`
  - Core API.
  - Inputs:
    - `password`: secret input.
    - `salt`: non-secret random salt.
    - `iter`: PBKDF2 iteration count (work factor).
    - `keyLen`: output key length in bytes.
    - `h`: hash constructor used inside HMAC (e.g., `sha1.New`, `sha256.New`).
- Internal mechanics:
  - `prf := hmac.New(h, password)` sets PRF.
  - `hashLen := prf.Size()` and `numBlocks := ceil(keyLen/hashLen)`.
  - Block loop computes each `T_i` as XOR of `U_1..U_iter`.
  - 32-bit big-endian block counter encoded via local `buf[4]byte`.
  - Returns truncated `dk[:keyLen]`.

### Dependencies
- Standard library only:
  - `crypto/hmac`
  - `hash` (interface type for hash constructor)

### Integration role
- Vendored crypto primitive used by tooling/tests under Podman’s test tree.
- Provides deterministic password-based key expansion for consumers that need PBKDF2 without pulling external runtime dependencies.
- Hash agility is delegated to caller through `h func() hash.Hash`.

### Risks / caveats
- No input validation:
  - `iter <= 0` yields behavior that does not enforce PBKDF2’s intended minimum rounds.
  - Large `keyLen`/`iter` can cause high CPU/memory cost.
- Security depends on caller choices:
  - Weak salt, low iteration count, or weaker hash lowers resistance to brute force.
- Implementation does not address memory zeroization of sensitive buffers (`U`, `dk`, password in HMAC state).

### Study notes
- This is a straightforward, canonical PBKDF2 implementation pattern in Go.
- Good example of block-wise derivation and XOR folding of iterative PRF outputs.
- Useful to compare with higher-level password KDF choices (e.g., scrypt/Argon2) when evaluating modern password storage vs compatibility-focused derivation.

