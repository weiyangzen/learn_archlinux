### FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/crypto/curve25519/curve25519.go`

**Purpose**
- Provides the legacy `golang.org/x/crypto/curve25519` API on top of Go’s `crypto/ecdh.X25519()` implementation.
- Implements RFC 7748 X25519 scalar multiplication behavior while preserving older compatibility semantics.
- Package is explicitly frozen (no new features expected).

**Important symbols / configuration**
- `X25519(scalar, point []byte) ([]byte, error)`: primary API; validates inputs via `ecdh.X25519` key constructors and returns errors.
- `ScalarMult(dst, scalar, point *[32]byte)`: deprecated API; on low-order-point failure it writes all-zero output instead of returning error.
- `ScalarBaseMult(dst, scalar *[32]byte)`: computes public key from scalar using base point; panics on unexpected private-key construction error.
- `ScalarSize`, `PointSize`: both `32`.
- `Basepoint []byte`: exported canonical generator (`[32]byte{9}` slice).

**Dependencies**
- Only `crypto/ecdh` from standard library.
- Internal flow: `NewPublicKey(point)` + `NewPrivateKey(scalar)` + `priv.ECDH(pub)`.

**Integration role**
- Compatibility shim for code expecting old `curve25519` package signatures while delegating cryptographic core to maintained stdlib.
- Supports vendored consumers (here under Podman vendor tree) without needing call-site rewrites to `crypto/ecdh`.

**Risks / edge cases**
- `ScalarMult` hides errors and silently returns all-zero output for low-order points; callers that don’t reject all-zero shared secrets can weaken protocol safety.
- `Basepoint` is an exported mutable slice; accidental mutation by callers can alter behavior and disable identity-based basepoint optimization.
- `ScalarBaseMult` panics on constructor error (defensive, but panic surface remains).
- Input validation relies on `crypto/ecdh`; non-32-byte inputs return errors in `X25519`.

**Study notes**
- `X25519` uses a local `[32]byte` destination to help compiler inlining/escape behavior (explicit performance intent in comment).
- Fast path note is identity-based: optimization may apply only when `point is Basepoint` (same slice), not merely equal contents.
- This file is mostly API translation + legacy behavior preservation, not field arithmetic implementation.
