## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/curve25519/curve25519.go`

### Purpose
Provides the legacy `golang.org/x/crypto/curve25519` API surface while delegating actual X25519 operations to Go’s standard `crypto/ecdh` implementation. It implements RFC 7748-style Curve25519 scalar multiplication and preserves compatibility behaviors for older callers.

### Important symbols / configuration
- `ScalarMult(dst, scalar, point *[32]byte)`
  - Deprecated compatibility API.
  - Calls internal `x25519`; if low-order-point error occurs, it **zeros `dst`** (legacy behavior).
- `ScalarBaseMult(dst, scalar *[32]byte)`
  - Computes public key from private scalar using `ecdh.X25519().NewPrivateKey(...).PublicKey()`.
  - Panics on invalid scalar (should be unreachable for 32-byte input after clamping rules in implementation).
- `ScalarSize`, `PointSize` = `32`
  - Fixed-size constants for X25519 inputs.
- `Basepoint []byte`
  - Exported canonical generator, initialized from `basePoint = [32]byte{9}` in `init()`.
- `X25519(scalar, point []byte) ([]byte, error)`
  - Preferred API; returns error on invalid inputs / low-order shared secret cases.
  - Uses stack-local `[32]byte` for potential allocation optimization.
- `x25519(dst *[32]byte, scalar, point []byte) ([]byte, error)`
  - Core wrapper path: `NewPublicKey` -> `NewPrivateKey` -> `priv.ECDH(pub)` -> copy to `dst`.

### Dependencies
- Direct import: `crypto/ecdh`.
- No local package dependencies in this file.
- Behavior and validation rules are inherited from `crypto/ecdh`’s X25519 implementation.

### Integration role in vendored Buildah tree
- Lives under vendor path; acts as compatibility shim for code still importing `golang.org/x/crypto/curve25519`.
- Ensures old call patterns (`ScalarMult`, fixed `[32]byte` APIs) remain available while runtime cryptography is standardized via Go stdlib.

### Risks / edge cases
- `ScalarMult` silently converts low-order-point failures to all-zero output; callers may miss misuse unless they moved to `X25519`.
- `X25519` special-case optimization note depends on using the exact `Basepoint` slice object, not merely equal bytes.
- `ScalarBaseMult` panic path, while unlikely, is still a hard-fail behavior.
- Exported `Basepoint` is a mutable `[]byte` view; callers could mutate it and affect subsequent use if reused directly.

### Study notes
- This package is explicitly marked “frozen”; expect no new features.
- Modern call sites should prefer:
  - `X25519` over `ScalarMult` (error-aware handling),
  - direct `crypto/ecdh` usage when possible.
- Key compatibility detail: low-order handling differs between deprecated and preferred APIs.
