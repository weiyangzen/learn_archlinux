# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/pbkdf2/pbkdf2.go

Source group: `group-028078-2b7359901046`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/pbkdf2/pbkdf2.go`

**Purpose**
- Provides the legacy `golang.org/x/crypto/pbkdf2` API surface while delegating actual work to stdlib `crypto/pbkdf2`.
- Declared as a frozen compatibility wrapper (no new features).

**Important symbols / configuration**
- `func Key(password, salt []byte, iter, keyLen int, h func() hash.Hash) []byte`
  - Old-style API: returns only `[]byte` (no error).
  - Internally calls `crypto/pbkdf2.Key(...)` and handles returned error by `panic`.
- Package-level behavior note in comments: wrapper around stdlib and frozen.

**Dependencies**
- `crypto/pbkdf2` (actual derivation implementation).
- `hash` (hash constructor type for HMAC PRF selection, e.g. SHA-256 constructor).

**Integration role**
- Acts as a vendored compatibility shim for code importing `golang.org/x/crypto/pbkdf2` inside Buildah’s dependency tree.
- Lets existing callers keep old call sites unchanged while using newer stdlib implementation underneath.

**Risks / edge cases**
- Panics on error (`FIPS 140 enforcement` or invalid key length), which can crash callers if not recovered.
- Converts `password []byte` to `string` before calling stdlib; this may create an additional immutable copy, increasing password lifetime in memory.
- API shape hides recoverable errors, unlike the stdlib call.

**Study notes**
- PBKDF2 is per RFC 8018 (PKCS #5 v2.1), HMAC-based with caller-provided hash.
- For new code, prefer direct `crypto/pbkdf2` usage to handle errors explicitly and avoid panic-based control flow.

