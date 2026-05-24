# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/errors/errors.go

Source group: `group-032947-1e4538d30c93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/errors/errors.go`

**Purpose**
- Central error-definition module for vendored OpenPGP code (`go-crypto/openpgp`).
- Provides typed errors and sentinel values for parsing, decryption, signature validation, key status, packet handling, AEAD, malformed messages, and key-selection failures.

**Important symbols / behavior**
- `HandleSensitiveParsingError(err, decrypted bool)`:
  - Security-critical normalization path.
  - If `decrypted == true`, converts most parsing failures into generic `ErrDecryptSessionKeyParsing` to reduce oracle-attack signal leakage.
  - Preserves existing `DecryptWithSessionKeyError` (pointer or value).
- Decryption/authentication sentinels:
  - `ErrDecryptSessionKeyParsing`, `ErrAEADTagVerification`, `ErrMDCHashMismatch`, `ErrMDCMissing`.
- Signature/key lifecycle sentinels:
  - `ErrSignatureExpired`, `ErrSignatureOlderThanKey`, `ErrKeyExpired`, `ErrKeyIncorrect`, `ErrUnknownIssuer`, `ErrKeyRevoked`.
- Packet/protocol typed errors:
  - `StructuralError`, `UnsupportedError`, `InvalidArgumentError`, `SignatureError`,
  - `UnknownPacketTypeError`, `CriticalUnknownPacketTypeError`,
  - `AEADError`, `ErrDummyPrivateKey`, `ErrMalformedMessage`, `ErrMessageTooLarge`.
- Structured error with context:
  - `ErrEncryptionKeySelection` (includes primary key ID and optional selected encryption key ID + underlying errors).

**Dependencies**
- Only Go stdlib: `fmt` (formatted composed messages), `strconv` (packet type int-to-string conversion).

**Integration role**
- Shared contract for upstream OpenPGP parsing/decryption/verification paths.
- Enables callers to branch on specific conditions via type/sentinel checks while keeping user-visible error text consistent.
- Encapsulates security policy around decrypted-stream parse errors in one place.

**Risks / edge cases**
- Some code may rely on exact error strings instead of `errors.Is`/type assertions, making behavior brittle.
- Sentinel values stored as `error` interface with unexported concrete types can complicate wrapped-error matching unless callers keep direct equality/type checks in mind.
- Oracle-mitigation behavior depends on correct `decrypted` flag propagation; wrong flag can leak detail or hide useful diagnostics.

**Study notes**
- Map where `HandleSensitiveParsingError` is invoked; that is the key point for SEIPDv1-side-channel hardening.
- Check whether surrounding packages wrap these errors with `%w`; if yes, validate matching strategy (`errors.Is` vs type assertion).
- For `ErrEncryptionKeySelection`, trace v2 API call sites to see how much structured context is surfaced/logged.

