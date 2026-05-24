# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/pbkdf2/pbkdf2.go

Source group: `group-034250-193f566cac59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/pbkdf2/pbkdf2.go`

### Purpose
Thin compatibility wrapper around Go’s standard-library `crypto/pbkdf2` implementation, preserving the historical `golang.org/x/crypto/pbkdf2` API surface for vendored callers.

### Important Symbols / Configuration
- `func Key(password, salt []byte, iter, keyLen int, h func() hash.Hash) []byte`
  - Public API mirrors legacy signature (`password` as `[]byte`, hash constructor callback).
  - Internally calls `pbkdf2.Key(h, string(password), salt, iter, keyLen)`.
  - On error: `panic(err)` with comment indicating likely causes:
    - FIPS 140 enforcement
    - invalid key length
- Package comment explicitly states:
  - RFC 8018 PBKDF2 semantics
  - package is **frozen** and delegates to `crypto/pbkdf2`.

### Dependencies
- `crypto/pbkdf2` (actual KDF logic).
- `hash` (for `func() hash.Hash` type).

### Integration Role
- Vendor-layer shim in Moby tree.
- Lets existing imports of `golang.org/x/crypto/pbkdf2` continue working while behavior follows stdlib implementation and policy checks.

### Risks / Behavior Notes
- Error path is a **panic**, not returned error; callers relying on non-panicking behavior may crash process if inputs/policy are invalid.
- `string(password)` conversion changes type and creates a string value from secret bytes; this may affect secret-lifetime/zeroization expectations compared with pure `[]byte` flow.
- Security properties (algorithm acceptance, restrictions) are inherited from the underlying stdlib package and runtime policy (e.g., FIPS mode).

### Study Notes
- This file contains no PBKDF2 algorithm internals; study `crypto/pbkdf2` for derivation details/performance/security constraints.
- For call-site review, focus on:
  - validating `iter`/`keyLen`,
  - panic safety/recovery strategy,
  - selected hash function strength and compatibility.

