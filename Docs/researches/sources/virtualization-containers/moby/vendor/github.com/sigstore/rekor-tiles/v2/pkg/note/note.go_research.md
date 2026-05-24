# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor-tiles/v2/pkg/note/note.go

Source group: `group-033931-0fa0c6d52c65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor-tiles/v2/pkg/note/note.go`

**Purpose**
- Bridges `sigstore` signing/verification interfaces to `golang.org/x/mod/sumdb/note` interfaces used by signed-note checkpoints.
- Computes note key IDs (`KeyHash`) for supported public key types (ECDSA, Ed25519, RSA), including compatibility behavior for note-format expectations.

**Important Symbols / Configuration**
- Constants:
  - `algEd25519 = 1`: signature type byte used in conformant Ed25519 key hashing.
  - `algUndef = 255`, `rsaID = "PKIX-RSA-PKCS#1v1.5"`: used to construct RSA signature-type prefix.
- Types:
  - `noteSigner`: implements `note.Signer` (`Name`, `KeyHash`, `Sign`).
  - `noteVerifier`: implements `note.Verifier` (`Name`, `KeyHash`, `Verify`).
- Validation:
  - `isValidName(name)` enforces non-empty UTF-8 origin with no whitespace and no `+`, matching note/checkpoint origin constraints.
- Hashing/key ID:
  - `genConformantKeyHash(name, sigType, key)` builds SHA-256 over `name + "\n" + sigType + key`; returns 4-byte truncated ID and full hash.
  - `ed25519KeyHash` and `rsaKeyHash` use conformant path above.
  - `ecdsaKeyHash` is intentionally special-case: SHA-256 of PKIX public key bytes only (not the generic signed-note composition), noted as non-conformant vs other types.
  - `KeyHash(origin, key)` dispatches by key type and errors on unsupported keys.
- Adapters:
  - `NewNoteSigner(ctx, origin, signer)` wraps `signature.Signer` and signs via `SignMessage(..., options.WithContext(ctx))`.
  - `NewNoteVerifier(origin, verifier)` wraps `signature.Verifier`, verifying with `VerifySignature(sigReader, msgReader)`.

**Dependencies**
- Crypto/key material: `crypto`, `ecdsa`, `ed25519`, `rsa`, `x509`, `sha256`, `binary`.
- I/O wrappers: `bytes`.
- Validation helpers: `strings`, `unicode`, `utf8`.
- External APIs:
  - `github.com/sigstore/sigstore/pkg/signature`
  - `github.com/sigstore/sigstore/pkg/signature/options`
  - `golang.org/x/mod/sumdb/note`

**Integration Role**
- Vendor utility in Rekor tiles path for producing and consuming signed-note-compatible checkpoint signatures while reusing Sigstore key/signing backends.
- Provides stable key-hash identity (`KeyHash`) that must match between signer and verifier creation for a given `origin` + public key.

**Risks / Edge Cases**
- Origin mismatch or invalid origin format breaks interoperability (`invalid name`).
- Key ID is origin-bound for Ed25519/RSA paths; changing origin changes key hash even with same key.
- ECDSA hash path differs from generic note signature-type composition; cross-implementation compatibility must honor this behavior.
- Unsupported key types fail fast in `KeyHash`.
- `NewNoteSigner` captures context into signing closure; canceled/expired context will affect subsequent signing calls.

**Study Notes**
- Compare this hashing behavior against C2SP signed-note/tlog-checkpoint specs, especially ECDSA exception comments.
- Verify how upstream `sumdb/note` expects `KeyHash` for mixed algorithm deployments.
- When debugging verification failures, check three first: exact `origin`, public key type/encoding, and signature input ordering (`sig`, `msg`).

