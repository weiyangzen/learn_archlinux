# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/internal/bcrypt_pbkdf/bcrypt_pbkdf.go

Source group: `group-035815-4b3da31cfe89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/ssh/internal/bcrypt_pbkdf/bcrypt_pbkdf.go`

### Purpose
Implements OpenBSD `bcrypt_pbkdf(3)` key-derivation for Go’s `x/crypto/ssh` internals. It derives fixed-length key material from password + salt + rounds, suitable for SSH private key encryption/decryption workflows that use bcrypt-PBKDF semantics.

### Important Symbols / Configuration
- `const blockSize = 32`  
  Output is generated in 32-byte blocks.
- `Key(password, salt []byte, rounds, keyLen int) ([]byte, error)`  
  Main API. Validates inputs, hashes password once with SHA-512, then performs per-block bcrypt-based expansion and XOR accumulation across rounds.
- Input limits/guards:
  - `rounds >= 1`
  - non-empty password
  - `1 <= len(salt) <= 1<<20`
  - `keyLen <= 1024`
- `magic = []byte("OxychromaticBlowfishSwatDynamite")`  
  Standard bcrypt magic plaintext basis.
- `bcryptHash(out, shapass, shasalt []byte)`  
  Core bcrypt step:
  - `blowfish.NewSaltedCipher(shapass, shasalt)`
  - 64 alternating `ExpandKey` calls with salt/password
  - repeated block encryption
  - 32-byte output + 32-bit word byte-swap for endianness compatibility.

### Dependencies
- `crypto/sha512`: pre-hashing password and iterative salt/input hashing.
- `golang.org/x/crypto/blowfish`: EksBlowfish-like key schedule and block encryption.
- `errors`: argument validation failures.

### Integration Role
Vendored under Podman’s tree via `golang.org/x/crypto/ssh/internal`, so it is likely indirectly used when handling SSH key formats that specify bcrypt PBKDF (e.g., modern OpenSSH private key encryption). This file is low-level crypto plumbing; callers rely on deterministic, spec-compatible output.

### Risks / Caveats
- `bcryptHash` panics if `NewSaltedCipher` errors; no error return path from this helper.
- Hard cap `keyLen <= 1024` may reject unusual consumers needing larger derived material.
- CPU cost scales with `rounds * numBlocks`; large values can be expensive (DoS concern if attacker-controlled).
- Sensitive intermediates (`shapass`, `tmp`, `out`, `key`) are not zeroized after use.
- Uses bespoke block reordering (`key[i*numBlocks+(block-1)]`) per OpenBSD format; changing this would break compatibility.

### Study Notes
- This is **bcrypt_pbkdf**, not PBKDF2/bcrypt password hash string format.
- The algorithm structure is: SHA-512 preprocessing -> per-block bcrypt hash chain -> XOR fold across rounds -> interleaved final key layout.
- Endianness swap at the end of `bcryptHash` is essential for matching OpenBSD/test vectors.

