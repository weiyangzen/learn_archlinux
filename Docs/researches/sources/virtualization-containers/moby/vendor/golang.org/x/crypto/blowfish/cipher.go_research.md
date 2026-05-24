# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/blowfish/cipher.go

Source group: `group-034236-004224ae4d8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/blowfish/block.go`

- **Purpose**
  - Implements Blowfish core mechanics: key schedule expansion and single-block Feistel encrypt/decrypt primitives over internal P-array/S-box state.
- **Important symbols/configuration**
  - `getNextWord(b []byte, pos *int) uint32`: circular big-endian 32-bit reader used by key/salt folding.
  - `ExpandKey(key []byte, c *Cipher)`: standard Blowfish key schedule (P-array XOR with key stream, then iterative self-encryption to rewrite `p/s0/s1/s2/s3`).
  - `expandKeyWithSalt(key, salt []byte, c *Cipher)`: bcrypt-style salted schedule; interleaves salt words into state expansion.
  - `encryptBlock` / `decryptBlock`: fully unrolled 16-round Blowfish Feistel operations, returning swapped halves (`xr, xl`).
- **Dependencies**
  - Depends on `Cipher` layout from `cipher.go` (`p`, `s0..s3` tables).
  - Used by constructors in `cipher.go`; indirectly supports bcrypt-compatible flows.
- **Integration role**
  - This is the package’s cryptographic core: all block operations and key setup flow through these functions.
  - Performance-sensitive choices are explicit (round unrolling, inlined key-word extraction in `ExpandKey`).
- **Risks**
  - Assumes non-empty `key` (and non-empty `salt` when salted path used); misuse can panic via index access.
  - `Encrypt`/`Decrypt` callers ultimately rely on exact 8-byte blocks; invalid lengths panic downstream.
  - Constant-time behavior is not guaranteed (table lookups), which is typical for Blowfish software implementations.
- **Study notes**
  - Good file to trace Blowfish structure quickly: P-array whitening, F-function composition from 4 S-boxes, final swap behavior.
  - `ExpandKey` vs `expandKeyWithSalt` clarifies why bcrypt needs a salted schedule variant rather than plain Blowfish setup.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/blowfish/cipher.go`

- **Purpose**
  - Public API surface for Blowfish cipher construction and block operations; wraps core routines into a `crypto/cipher.Block`-compatible type.
- **Important symbols/configuration**
  - `const BlockSize = 8`: fixed 64-bit block size.
  - `type Cipher`: mutable key schedule state (`p`, `s0..s3`).
  - `type KeySizeError`: key length validation error.
  - `NewCipher(key []byte)`: validates key length `1..56`, initializes constants, expands key.
  - `NewSaltedCipher(key, salt []byte)`: bcrypt-compatible constructor; allows key length >56 when salted path is used.
  - `Encrypt` / `Decrypt`: block transforms (8-byte src/dst, big-endian packing/unpacking).
  - `initCipher`: copies initial PI-derived constants from `const.go`.
- **Dependencies**
  - Imports only `strconv` for error formatting.
  - Relies on `ExpandKey`, `expandKeyWithSalt`, `encryptBlock`, `decryptBlock`, and constant tables (`p/s0/s1/s2/s3`).
- **Integration role**
  - Entry point used by upstream code in vendor tree needing legacy Blowfish or bcrypt-compatible setup.
  - Exposes deprecation/security warning context at package level (legacy-only usage).
- **Risks**
  - `Encrypt`/`Decrypt` do no explicit length/overlap checks; short slices panic by bounds access.
  - Blowfish’s 64-bit block size is vulnerable to Sweet32-style birthday-bound issues for large data volumes.
  - `NewSaltedCipher` behavior differs from strict Blowfish spec key bound (intentional for bcrypt compatibility).
- **Study notes**
  - Constructor split (`NewCipher` vs `NewSaltedCipher`) is the key design decision to support both classic Blowfish and bcrypt workflows.
  - Package comments are security-significant: this implementation is for compatibility, not modern cryptographic design.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/blowfish/const.go`

- **Purpose**
  - Defines immutable initial Blowfish P-array and four S-box tables (PI-derived constants) used to seed each `Cipher`.
- **Important symbols/configuration**
  - `var p [18]uint32`, `var s0/s1/s2/s3 [256]uint32`.
  - Values match Schneier reference constants (`constants.txt`), forming algorithm baseline state before key expansion.
- **Dependencies**
  - Consumed by `initCipher` in `cipher.go`; no imports or executable logic.
- **Integration role**
  - Static data source for deterministic cipher initialization across all instances.
  - Ensures vendor copy is self-contained and does not compute constants at runtime.
- **Risks**
  - Any accidental constant corruption silently breaks interoperability and correctness.
  - Large literal blocks are hard to review manually; integrity should rely on upstream provenance/tests.
- **Study notes**
  - This file is data-only; correctness is binary (exact match required), not behavioral.
  - Useful to verify against upstream `golang.org/x/crypto/blowfish` when auditing vendored drift.

