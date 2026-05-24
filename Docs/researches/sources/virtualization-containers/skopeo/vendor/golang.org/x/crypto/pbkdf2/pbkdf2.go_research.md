# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/pbkdf2/pbkdf2.go

Source group: `group-037607-c01930da4a73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/crypto/pbkdf2/pbkdf2.go`

**Purpose**
- Provides `golang.org/x/crypto/pbkdf2` API compatibility by wrapping the standard library `crypto/pbkdf2` implementation.
- Exposes PBKDF2 (RFC 8018 / PKCS #5 v2.1) key derivation with the legacy function signature expected by downstream code.

**Important symbols / configuration**
- `func Key(password, salt []byte, iter, keyLen int, h func() hash.Hash) []byte`
  - Inputs: password bytes, salt, iteration count, desired key length, hash constructor.
  - Internally calls `pbkdf2.Key(h, string(password), salt, iter, keyLen)`.
  - On error, `panic(err)` with comment noting FIPS 140 enforcement or invalid key length.
- Package comment explicitly marks this package as **frozen** (no new features).

**Dependencies**
- `crypto/pbkdf2` (actual KDF implementation).
- `hash` (for `h func() hash.Hash` type).

**Integration role**
- Vendored shim layer in Skopeo’s dependency tree, preserving old import path behavior while delegating cryptographic logic to Go stdlib.
- Minimizes divergence from upstream crypto logic and centralizes policy/error behavior in stdlib.

**Risks / caveats**
- `panic` on error can crash callers if they pass invalid parameters or run under restrictive crypto policy (FIPS enforcement); no error-return path in this wrapper.
- `string(password)` creates an immutable string copy, which can increase sensitive-data lifetime in memory.
- Security quality depends on caller choices (`iter`, `keyLen`, hash function); weak settings remain possible.

**Study notes**
- This file contains no PBKDF2 algorithm internals; those are in `crypto/pbkdf2`.
- Main research interest here is API-compatibility and failure semantics (`panic` vs returned error).

