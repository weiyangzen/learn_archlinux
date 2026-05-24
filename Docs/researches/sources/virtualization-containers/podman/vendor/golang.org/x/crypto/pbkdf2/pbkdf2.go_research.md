# Research: sources/virtualization-containers/podman/vendor/golang.org/x/crypto/pbkdf2/pbkdf2.go

Source group: `group-035808-299fdb9995e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/pbkdf2/pbkdf2.go`

### Purpose
This file provides a compatibility wrapper for PBKDF2 key derivation in `golang.org/x/crypto/pbkdf2`, delegating actual work to the standard-library-style `crypto/pbkdf2` implementation. It preserves the historical API shape (`password []byte`, `h func() hash.Hash`).

### Important symbols / configuration
- `func Key(password, salt []byte, iter, keyLen int, h func() hash.Hash) []byte`
- Calls: `pbkdf2.Key(h, string(password), salt, iter, keyLen)`
- Error handling: panics on returned error (`FIPS 140 enforcement, or an invalid key length`), rather than returning an error.

### Dependencies
- `crypto/pbkdf2` for actual KDF logic.
- `hash` for hash constructor type (`func() hash.Hash`).

### Integration role
- Vendor-layer shim for callers in Podman dependency tree that still import `golang.org/x/crypto/pbkdf2`.
- Bridges old import path/API to current implementation while keeping behavior stable.
- Marked frozen in comments, signaling no new features and low churn expectation.

### Risks / caveats
- Panic-on-error behavior can crash caller paths if invalid parameters or policy restrictions are hit.
- `string(password)` conversion creates a string copy of secret material; this can extend in-memory lifetime and reduces control over zeroization.
- Wrapper behavior depends on upstream `crypto/pbkdf2` policy checks (including possible FIPS-mode constraints).

### Study notes
- For call-site auditing, verify `iter > 0`, sensible `keyLen`, and strong hash choice to avoid runtime panic and weak derivation settings.
- If hardening is needed, consider catching/avoiding panic at boundaries by validating inputs before invoking this API.


