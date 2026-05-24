# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/blowfish/cipher.go

Source group: `group-035793-98686ac5954c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/blowfish/block.go`

**Purpose**
- Implements Blowfish core mechanics: key schedule (`ExpandKey`, `expandKeyWithSalt`) and 16-round Feistel block transforms (`encryptBlock`, `decryptBlock`).
- Provides internal word-loading helper `getNextWord` for cyclic big-endian extraction from key/salt material.

**Important symbols / configuration**
- `ExpandKey(key []byte, c *Cipher)`: standard Blowfish key expansion into `c.p` and `c.s*`.
- `expandKeyWithSalt(key, salt []byte, c *Cipher)`: bcrypt-style salted expansion; repeatedly XORs salt words before each table update.
- `encryptBlock` / `decryptBlock`: fully unrolled rounds for speed; use `c.p` and `c.s0..c.s3`.
- `getNextWord`: circular indexing means key/salt shorter than 4 bytes still expand deterministically.

**Dependencies**
- Depends on `Cipher` structure and initialized P/S boxes from `cipher.go`/`const.go`.
- No external imports; pure arithmetic/table operations.

**Integration role**
- Cryptographic engine for package-level `Cipher.Encrypt/Decrypt`.
- `ExpandKey` is exported mainly for bcrypt setup reuse; salted variant is package-private but used by `NewSaltedCipher`.

**Risks**
- `ExpandKey` and `expandKeyWithSalt` assume non-empty `key` (and non-empty `salt` when salt path used); direct misuse can panic on indexing.
- Table lookups are data-dependent; not constant-time.
- Unrolled round code is hard to audit/modify and prone to subtle regression if edited.

**Study notes**
- Note the Feistel swap convention: both block funcs return `(xr, xl)`.
- Read alongside Blowfish spec to map each XOR/add/S-box step to F-function semantics.
- Salt folding here is computationally expensive by design and central for bcrypt compatibility.

---

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/blowfish/cipher.go`

**Purpose**
- Public API surface for Blowfish cipher instances and block operations.
- Enforces key-size constraints and initializes cipher state from π-derived constants.

**Important symbols / configuration**
- `const BlockSize = 8`: 64-bit block size.
- `type Cipher`: holds expanded state (`p`, `s0..s3`).
- `type KeySizeError`: error for invalid key lengths.
- `NewCipher(key)`: accepts 1..56-byte keys; calls `initCipher` + `ExpandKey`.
- `NewSaltedCipher(key, salt)`: allows key length >=1 for bcrypt compatibility; if salt empty, falls back to `NewCipher`.
- `Encrypt` / `Decrypt`: marshal 8-byte big-endian halves and call internal block funcs.

**Dependencies**
- Imports only `strconv` (for error string formatting).
- Relies on `block.go` (`ExpandKey`, `expandKeyWithSalt`, block funcs) and `const.go` (`p`, `s*` tables).

**Integration role**
- Acts as the package entry point and `crypto/cipher.Block` implementation.
- Vendorized dependency likely consumed indirectly (e.g., bcrypt legacy compatibility paths).

**Risks**
- `Encrypt/Decrypt` do not perform bounds checks; caller must pass 8-byte slices.
- Legacy algorithm warning is explicit: 64-bit blocks are vulnerable to Sweet32-class birthday-bound issues for large data volumes.
- `NewSaltedCipher` broad key acceptance may surprise users expecting classic Blowfish key limits.

**Study notes**
- This file deliberately separates API hygiene (validation/init) from cryptographic core.
- Deprecated notice is operationally significant: treat as compatibility-only crypto.

---

### `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/blowfish/const.go`

**Purpose**
- Defines immutable initial Blowfish key schedule material: P-array and four 256-entry S-boxes.

**Important symbols / configuration**
- `var p [18]uint32`
- `var s0, s1, s2, s3 [256]uint32`
- Values are the canonical hexadecimal digits of π per Blowfish reference constants.

**Dependencies**
- Consumed by `initCipher` in `cipher.go`, then transformed by key expansion in `block.go`.
- No imports or runtime logic.

**Integration role**
- Root entropy-like seed for every `Cipher`; correctness here is foundational to interoperability.
- Enables deterministic reproduction of standard Blowfish behavior across implementations.

**Risks**
- Any accidental constant change silently breaks compatibility and test vectors.
- Large literal tables are hard to diff-review; corruption risk is mostly maintenance/process-related.

**Study notes**
- Treat as reference data, not business logic.
- Best validated through known-answer tests rather than manual inspection.

