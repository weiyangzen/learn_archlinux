# Research: sources/virtualization-containers/moby/vendor/golang.org/x/crypto/hkdf/hkdf.go

Source group: `group-034244-d389202497c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/crypto/hkdf/hkdf.go`

### Purpose
Implements RFC 5869 HKDF in vendored `x/crypto/hkdf` form, exposing:
- `Extract`: derive pseudorandom key (PRK) from `secret` + optional `salt`.
- `Expand`: stream output keying material from PRK + optional `info`.
- `New`: convenience `Extract` + `Expand` pipeline.

Notably, this version preserves the older `io.Reader`-based expansion API (`Expand`/`New` return `io.Reader`).

### Important symbols and behavior
- `Extract(hash func() hash.Hash, secret, salt []byte) []byte`
  - Delegates to stdlib `crypto/hkdf.Extract`.
  - Panics on error (comment indicates only hash/FIPS-related error path is expected under this API style).
- `type hkdfReader`
  - Internal stateful expander with:
    - `expander hash.Hash` (HMAC keyed by PRK),
    - `size` (hash output length),
    - `info`, `counter`, `prev`, `buf`.
- `(*hkdfReader).Read(p []byte) (int, error)`
  - Enforces HKDF 255-block output cap (`errors.New("hkdf: entropy limit reached")`).
  - Supports partial reads by buffering leftover bytes.
  - Iteratively computes `T(n) = HMAC(PRK, T(n-1) | info | counter)`.
- `Expand(hash, pseudorandomKey, info) io.Reader`
  - Builds HMAC expander and starts counter at `1`.
- `New(hash, secret, salt, info) io.Reader`
  - Convenience wrapper using `Extract` output as PRK.

### Dependencies
- Standard library:
  - `crypto/hkdf` (only for extraction),
  - `crypto/hmac`,
  - `hash`, `io`, `errors`.
- No external runtime deps beyond Go stdlib in this file.

### Integration role in repository
As vendored crypto utility code, this file provides deterministic key-derivation primitives for components needing derived subkeys from shared secret material. The `io.Reader` API allows callers to read variable-length key material incrementally without managing HKDF block iteration directly.

### Risks / sharp edges
- `Extract` can `panic` on error, so callers do not get recoverable error handling.
- Output limit is strict (max `255 * HashLen` bytes); exceeding requested length fails at read time.
- `Expand` assumes caller-provided PRK quality; weak/non-uniform PRK weakens derived keys.
- Statefulness of `hkdfReader` means concurrent reads on one reader instance are unsafe unless externally synchronized.
- Vendored behavior may diverge from newer stdlib ergonomics (`[]byte`-returning expand APIs), which can confuse maintainers.

### Study notes
- This is a compatibility bridge: stdlib `Extract` + custom reader-style `Expand`.
- The comments indicate FIPS-related rationale for avoiding stdlib `Expand`.
- Review RFC 5869 sections on extraction necessity and output bounds to validate correct caller usage patterns.

