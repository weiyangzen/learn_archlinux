# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/internal/bcrypt_pbkdf/bcrypt_pbkdf.go

Source group: `group-028085-d8ce71b6a691`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/ssh/internal/bcrypt_pbkdf/bcrypt_pbkdf.go`

### Purpose
Implements OpenBSD-style `bcrypt_pbkdf(3)` key derivation for SSH-related use, deriving a key of requested length from `password`, `salt`, and iteration count (`rounds`).

### Important symbols / configuration
- `const blockSize = 32`  
  Output is generated in 32-byte blocks.
- `func Key(password, salt []byte, rounds, keyLen int) ([]byte, error)`  
  Main API with input validation:
  - `rounds >= 1`
  - non-empty password
  - `1 <= len(salt) <= 1<<20`
  - `keyLen <= 1024`
- `var magic = []byte("OxychromaticBlowfishSwatDynamite")`  
  Fixed 32-byte bcrypt PBKDF magic plaintext.
- `func bcryptHash(out, shapass, shasalt []byte)`  
  Core bcrypt-based mixing step using Blowfish key expansion and repeated encryption.

### Dependencies
- `crypto/sha512`: pre-hashes password and per-round block inputs.
- `golang.org/x/crypto/blowfish`: bcrypt-style state expansion and block encryption.
- `errors`: returns validation errors from `Key`.

### Integration role
This is vendored under `x/crypto/ssh/internal`, so it serves SSH key-material derivation (e.g., decrypting/handling passphrase-protected SSH private key formats that use bcrypt PBKDF). It is low-level, deterministic KDF logic consumed by higher-level SSH parsing/crypto flows.

### Risks / edge considerations
- `bcryptHash` panics if `blowfish.NewSaltedCipher` fails; `Key` does not return that error path. Likely acceptable because inputs are fixed-size SHA-512 digests, but still a panic surface.
- Hard cap `keyLen <= 1024` and salt length cap may reject atypical callers.
- CPU cost scales with `rounds` and block count; large parameters can be expensive (intentional for KDF hardness).
- Uses manual byte-swapping and strided output layout (`key[i*numBlocks+(block-1)]`) matching OpenBSD behavior; correctness is sensitive to this layout.

### Study notes
- Flow is: `SHA512(password)` -> per-block `SHA512(salt || counter)` -> bcrypt hash -> iterative rehash/XOR across `rounds`.
- Counter is big-endian 32-bit block index.
- Final derived bytes are interleaved across blocks, not appended linearly, to mirror reference algorithm compatibility.

