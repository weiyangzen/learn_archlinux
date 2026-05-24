# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/blowfish/cipher.go

Source group: `group-028063-4113637e50b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/blowfish/block.go`

**Purpose**
- Implements Blowfish core mechanics: key schedule expansion, salted key schedule variant, and 64-bit block encrypt/decrypt round functions.

**Important symbols / configuration**
- `getNextWord(b []byte, pos *int) uint32`: circular big-endian 32-bit word reader from key/salt bytes.
- `ExpandKey(key []byte, c *Cipher)`: standard Blowfish key expansion into `c.p` and `c.s*`.
- `expandKeyWithSalt(key, salt []byte, c *Cipher)`: bcrypt-style salt folding during expansion.
- `encryptBlock(l, r uint32, c *Cipher)`, `decryptBlock(...)`: fully unrolled 16-round Feistel operations plus P-array whitening.
- Hard-coded structural expectations: `p` has 18 entries, each `s*` has 256 entries.

**Dependencies**
- Internal `Cipher` struct fields (`p`, `s0..s3`) from `cipher.go`.
- Uses initialized P/S state copied from `const.go` via `initCipher` before expansion.
- No external packages in this file.

**Integration role**
- Cryptographic engine backing `Cipher.Encrypt`/`Decrypt`.
- Expansion functions are called by constructors in `cipher.go` (`NewCipher`, `NewSaltedCipher`), enabling both standard Blowfish and bcrypt-compatible salted scheduling.

**Risks**
- No local length checks in block funcs: callers must pass at least 8-byte buffers (enforced only by usage conventions).
- `ExpandKey`/`expandKeyWithSalt` assume non-empty key/salt handling is validated by constructors.
- Legacy-cipher risk is algorithmic (small 64-bit block; Sweet32 exposure in large-volume modes), not implementation-specific.
- Unrolled rounds favor speed but reduce readability/auditability.

**Study notes**
- The schedule repeatedly encrypts evolving `(l,r)` to overwrite `p` then all S-boxes, matching canonical Blowfish.
- Salt folding XORs new salt words before each re-encryption step, which is the key distinction for bcrypt workflows.
- Byte indexing (`byte(x >> n)`) is the S-box lookup path worth tracing for round-function correctness/perf.

---

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/blowfish/cipher.go`

**Purpose**
- Defines public Blowfish API surface: cipher type, constructors, block-size constant, and block encrypt/decrypt methods.

**Important symbols / configuration**
- `const BlockSize = 8`: fixed 64-bit block size.
- `type Cipher struct { p [18]uint32; s0,s1,s2,s3 [256]uint32 }`: expanded key state.
- `type KeySizeError int`: explicit invalid-key error.
- `NewCipher(key []byte)`: accepts key length `1..56`.
- `NewSaltedCipher(key, salt []byte)`: allows key length `>=1`; if salt empty, falls back to `NewCipher`.
- `BlockSize()`, `Encrypt(dst, src []byte)`, `Decrypt(dst, src []byte)`.
- `initCipher(c *Cipher)`: copies initial constants from `const.go`.

**Dependencies**
- Imports only `strconv` for error formatting.
- Calls `ExpandKey`, `expandKeyWithSalt`, `encryptBlock`, `decryptBlock` from `block.go`.
- Uses initial arrays `p`, `s0..s3` from `const.go`.
- Intended to satisfy `crypto/cipher.Block` interface semantics.

**Integration role**
- Entry point consumed by higher-level code in vendored `x/crypto` stack (notably bcrypt path for salted schedule).
- Encapsulates state init + schedule so callers get ready-to-use block primitive.

**Risks**
- `Encrypt`/`Decrypt` index `src[0..7]` and `dst[0..7]` directly; misuse with short buffers panics.
- API docs warn against raw multi-block ECB-like usage; security depends on external mode selection.
- `NewSaltedCipher` intentionally relaxes 56-byte limit for compatibility, which may surprise callers expecting strict Blowfish key-size rules.

**Study notes**
- This file clearly separates compatibility (`NewSaltedCipher`) from standard Blowfish (`NewCipher`).
- Deprecation/security guidance is embedded in package docs, signaling maintenance-for-compatibility intent.

---

## `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/blowfish/const.go`

**Purpose**
- Provides immutable initial Blowfish constants (P-array and four S-boxes) used to seed cipher state before key expansion.

**Important symbols / configuration**
- Package-level arrays: `var p [18]uint32`, `var s0/s1/s2/s3 [256]uint32`.
- Values are documented as derived from hexadecimal digits of π (standard Blowfish spec constants).

**Dependencies**
- Consumed by `initCipher` in `cipher.go` via `copy(...)` into per-instance `Cipher` state.
- No imports or runtime logic.

**Integration role**
- Static root of trust for deterministic, spec-compliant Blowfish schedule initialization across all constructed ciphers.

**Risks**
- Any accidental mutation/corruption of these tables would break correctness globally; design mitigates by copying into instance state.
- Large literal tables are hard to manually audit; integrity is typically validated indirectly via known-answer tests.

**Study notes**
- Keeping constants centralized avoids duplication and ensures consistent initialization across standard and salted constructors.
- Because these are vendored crypto constants, upstream synchronization and test coverage are key for long-term confidence.

