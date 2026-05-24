# Research: sources/virtualization-containers/moby/vendor/golang.org/x/mod/sumdb/note/note.go

Source group: `group-034261-156a350905e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/mod/sumdb/note/note.go`

### Purpose
Implements Go sumdb “signed note” primitives: key encoding/decoding, signature generation, signature verification, note parsing, and canonical re-serialization. It is the trust boundary for accepting transparency-log text only when signed by known keys.

### Important Symbols / Configuration
- `Verifier` / `Signer` interfaces: abstract key operations (`Name`, `KeyHash`, `Verify`/`Sign`).
- `NewVerifier(vkey)`:
  - Parses `<name>+<hash>+<keydata>`.
  - Validates `name` (`isValidName`) and recomputes hash via `keyHash`.
  - Supports only `algEd25519 = 1`.
- `NewSigner(skey)`:
  - Parses `PRIVATE+KEY+<name>+<hash>+<keydata>`.
  - Derives Ed25519 private/public from seed, then verifies declared hash matches derived pubkey.
- `GenerateKey(rand, name)` and `NewEd25519VerifierKey(...)`: key material helpers.
- `Verifiers` + `VerifierList(...)`: lookup abstraction; map key is `(name,hash)`.
  - `UnknownVerifierError` => signature preserved as unverified.
  - `ambiguousVerifierError` => hard error.
- `Note` / `Signature`: structured representation (`Sigs` vs `UnverifiedSigs`).
- `Open(msg, known)`:
  - Enforces UTF-8 and control-char policy.
  - Requires `text\n\nsignatures...` format and em-dash prefix `— `.
  - Caps signatures at 100.
  - Returns `UnverifiedNoteError` if none verified.
- `Sign(n, signers...)`:
  - Requires `n.Text` newline-terminated.
  - Emits existing signatures unless replaced by same `(name,hash)`.
  - Appends new signatures last.

### Dependencies
- Crypto: `crypto/ed25519`, `crypto/sha256`.
- Encoding/parsing: `encoding/base64`, `encoding/binary`, `strconv`, `strings`, `bytes`, `unicode`, `unicode/utf8`.
- I/O/random source: `io` (for key generation).

### Integration Role
Vendored utility used by Go module checksum/transparency logic to authenticate note payloads from log servers. Other components provide trusted verifier lists; this package enforces signature correctness and canonical signed-note wire format.

### Risks / Edge Cases
- Algorithm agility is limited (only Ed25519); future algorithms require client rollout.
- `isValidName` disallows spaces/`+`; malformed or unexpected naming conventions fail hard.
- `Open` rejects any invalid signature from a known key (strict fail-fast), even if other signatures are valid.
- Signature dedup rules:
  - Verified: dedup by `(name,hash)`.
  - Unverified: dedup by exact signature line string.
- Hard cap `>100` signatures prevents abuse but may reject pathological multi-signed notes.
- Error string mismatch: `errSignerID` text is `"malformed verifier id"` (likely cosmetic copy/paste issue).

### Study Notes
- Key hash is first 4 bytes of SHA-256 over `name + "\n" + encoded_pubkey` (big-endian uint32); this binds key identity to server name.
- Wire signature payload is `hash(4 bytes) || raw_signature`, then base64.
- `Open(nil-verifiers)` intentionally behaves as empty trust set (returns unverified note error, not panic).
- `Sign` preserves unknown/unverified signatures unless superseded, enabling note re-signing without discarding third-party attestations.

