# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/internal/bcrypt_pbkdf/bcrypt_pbkdf.go

Source group: `group-034258-d8bf28dca1b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/ssh/internal/bcrypt_pbkdf/bcrypt_pbkdf.go`

**Purpose**
- Implements OpenBSD-style `bcrypt_pbkdf(3)` key derivation for Go’s vendored SSH crypto stack.
- Exposes `Key(password, salt, rounds, keyLen)` to derive a bounded-length symmetric key from password material.

**Important symbols / configuration**
- `const blockSize = 32`: derived output is built in 32-byte blocks.
- `Key(...)`:
  - Validates inputs:
    - `rounds >= 1`
    - non-empty password
    - `1 <= len(salt) <= 1<<20`
    - `keyLen <= 1024`
  - Pre-hashes password with SHA-512 (`shapass`).
  - For each block:
    - Computes SHA-512(salt || block_counter) into `shasalt`.
    - Runs `bcryptHash` once, then repeats for `rounds`, XOR-accumulating outputs.
    - Writes bytes into final key using interleaved layout: `key[i*numBlocks+(block-1)] = v`.
- `var magic = []byte("OxychromaticBlowfishSwatDynamite")`: bcrypt PBKDF constant input string.
- `bcryptHash(out, shapass, shasalt)`:
  - Builds Blowfish cipher with `blowfish.NewSaltedCipher`.
  - Performs repeated `ExpandKey` mixing (`64` rounds).
  - Encrypts 32-byte buffer in 8-byte segments, each encrypted 64 times.
  - Byte-swaps 32-bit words to match OpenBSD endianness behavior.

**Dependencies**
- `crypto/sha512`: pre-hashing and iterative salt/input hashing.
- `golang.org/x/crypto/blowfish`: salted Blowfish state setup and key expansion/encryption.
- `errors`: parameter validation errors.

**Integration role**
- Internal KDF primitive used by SSH-related code in vendored `x/crypto`; likely consumed where bcrypt-based private key/passphrase derivation is required (e.g., OpenSSH-compatible key handling).
- Provides deterministic compatibility behavior rather than a generic KDF interface.

**Risks / edge cases**
- `panic` in `bcryptHash` if `NewSaltedCipher` fails; assumes validated upstream inputs keep this unreachable.
- Upper bound `keyLen <= 1024` is strict and may surprise callers expecting arbitrary-length PBKDF output.
- Computational cost scales with `rounds * numBlocks`; high values can be expensive (CPU-bound DoS risk if untrusted parameters are accepted externally).
- Uses custom byte interleaving and endianness swap; subtle compatibility regressions likely if modified.

**Study notes**
- This is not bcrypt password hashing; it is bcrypt-based PBKDF as defined by OpenBSD.
- The block output permutation (`i*numBlocks + blockIndex`) is a key compatibility detail.
- Validate against known test vectors before any refactor; tiny loop/order changes can silently break interoperability.

