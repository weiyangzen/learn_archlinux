# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/crypto/blowfish/cipher.go

Source group: `group-035010-81af18645238`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/crypto/blowfish/block.go`

- **Purpose**
  - Implements Blowfish core mechanics: key schedule (`ExpandKey`, `expandKeyWithSalt`) and 64-bit block round functions (`encryptBlock`, `decryptBlock`).
  - `getNextWord` feeds 32-bit big-endian words from key/salt with circular indexing, matching Blowfish/bcrypt-style expansion behavior.

- **Important symbols/config**
  - `ExpandKey(key []byte, c *Cipher)`: standard Blowfish key expansion into `c.p` and `c.s*`.
  - `expandKeyWithSalt(key, salt []byte, c *Cipher)`: bcrypt-oriented expansion that XOR-folds salt while regenerating P-array/S-boxes.
  - `encryptBlock`/`decryptBlock`: fully unrolled 16-round Feistel operations plus final swap/whitening.

- **Dependencies**
  - Depends on `Cipher` layout (`p`, `s0`-`s3`) from `cipher.go`.
  - Relies on initialized constants copied by `initCipher` (from `const.go` via `cipher.go`).
  - No external imports; hot-path code is self-contained for speed.

- **Integration role**
  - This is the cryptographic engine beneath public `Encrypt`/`Decrypt` and constructor APIs.
  - `ExpandKey` is exported mainly for bcrypt reuse (as stated in comments), not general app code.

- **Risks**
  - Assumes non-empty key/salt where used; direct misuse of internals can panic on slice access.
  - Unrolled arithmetic/bitwise code is hard to audit and easy to break if modified.
  - Blowfish itself is legacy; safe operation depends on higher-level mode/usage constraints.

- **Study notes**
  - Track lifecycle: `initCipher` seeds constants, then key schedule repeatedly encrypts zero/accumulated state to overwrite P/S tables.
  - Compare `ExpandKey` vs `expandKeyWithSalt` to understand bcrypt’s expensive setup and salt folding semantics.

---

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/crypto/blowfish/cipher.go`

- **Purpose**
  - Defines public Blowfish API surface for this package: cipher state type, key validation, constructors, and block encrypt/decrypt methods.

- **Important symbols/config**
  - `const BlockSize = 8`: fixed 64-bit block.
  - `type Cipher`: contains 18-entry P-array and four 256-entry S-boxes.
  - `NewCipher(key []byte)`: accepts key length `1..56`; initializes and expands key.
  - `NewSaltedCipher(key, salt []byte)`: allows key length `>=1` for bcrypt compatibility when salt is used.
  - `KeySizeError`: explicit error type with key length in message.
  - `Encrypt`/`Decrypt`: convert 8-byte big-endian halves to/from `uint32` and call core block functions.
  - Package comment explicitly deprecates Blowfish for new systems (Sweet32 warning).

- **Dependencies**
  - Imports only `strconv` for error formatting.
  - Uses `initCipher`, `ExpandKey`, `expandKeyWithSalt`, `encryptBlock`, `decryptBlock` in sibling files.
  - Implements `crypto/cipher.Block`-compatible methods (`BlockSize`, `Encrypt`, `Decrypt`).

- **Integration role**
  - Main entry point for any caller in vendored test tooling needing Blowfish-compatible block cipher behavior.
  - Bridges safe constructor checks with low-level engine functions.

- **Risks**
  - `Encrypt`/`Decrypt` do not check `len(src)`/`len(dst)`; callers must provide at least 8 bytes or panic.
  - Legacy algorithm risk is documented but still easy for downstream code to misuse without modern mode/AEAD wrapping.
  - `NewSaltedCipher` behavior differs from classic Blowfish key-size cap; compatibility-focused but potentially surprising.

- **Study notes**
  - Constructor path is critical: `initCipher` must run before any expansion.
  - For interface behavior, confirm expectations from `crypto/cipher.Block` (in-place operation is supported if slices overlap correctly at same start).

---

### `sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/crypto/blowfish/const.go`

- **Purpose**
  - Stores Blowfish initial constants: P-array and four S-boxes derived from hexadecimal digits of π.

- **Important symbols/config**
  - `var p [18]uint32`
  - `var s0, s1, s2, s3 [256]uint32`
  - These are immutable seeds conceptually; runtime copies are made into each `Cipher` instance before key schedule mutation.

- **Dependencies**
  - Consumed by `initCipher` in `cipher.go`.
  - Indirectly drives all round/key-schedule output through copied per-cipher tables.

- **Integration role**
  - Provides canonical algorithm constants required for standards-compatible Blowfish behavior.
  - Central correctness anchor: any change breaks interoperability/test vectors.

- **Risks**
  - Large literal tables are high-value integrity data; accidental edits are hard to spot manually.
  - Vendor drift risk: if upstream constants or file integrity diverges, behavior silently changes.

- **Study notes**
  - Treat as reference data, not logic.
  - Verification strategy is checksum/test-vector based rather than visual inspection of literals.

