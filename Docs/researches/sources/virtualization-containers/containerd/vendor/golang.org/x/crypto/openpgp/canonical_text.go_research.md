# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/canonical_text.go

Source group: `group-029109-cd02df85bcd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/canonical_text.go`
- **Purpose:** Wraps a `hash.Hash` so text-mode signatures hash canonical CRLF line endings per OpenPGP text-signature rules.
- **Important symbols/config:** `NewCanonicalTextHash`, `canonicalTextHash.Write`, state field `s` (`0` normal, `1` after `\r`), shared `newline = []byte{'\r','\n'}`.
- **Dependencies:** Go `hash` interface only; behavior is consumed by `hashForSignature(..., SigTypeText)` in `read.go`/`write.go`.
- **Integration role:** Ensures signer and verifier normalize `\n` to `\r\n` consistently for `SigTypeText`.
- **Risks:** The state machine is subtle across chunked writes; correctness depends on preserving `s` between `Write` calls. It normalizes lone `\n` but preserves existing `\r\n`.
- **Study notes:** Verify with split-buffer test cases (`"\r"` in one write, `"\n"` in next) and mixed line endings.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/keys.go`
- **Purpose:** Core key/entity model and keyring parsing/selection for OpenPGP identities, subkeys, key generation, serialization, and identity certification.
- **Important symbols/config:** `Entity`, `Identity`, `Subkey`, `Key`, `KeyRing`, `EntityList`; selection logic in `encryptionKey`, `signingKey`; parsing in `ReadArmoredKeyRing`/`ReadKeyRing`/`ReadEntity`; creation via `NewEntity`; persistence via `Serialize`/`SerializePrivate`; external certification via `SignIdentity`.
- **Dependencies:** `packet` (all PGP packet types/signature verification/serialization), `armor`, `errors`, `crypto/rsa`, `time`, `io`.
- **Integration role:** Supplies recipient/signer key material to message read/write paths and builds trusted entity structures from wire keyrings.
- **Risks:**  
  - `primaryIdentity()` iterates a map; fallback “first identity” is non-deterministic if no primary flag.  
  - Key-usage fallback logic intentionally trusts missing flags; with operator precedence, some checks are bypassed when `FlagsValid == false`.  
  - `ReadKeyRing` skips unsupported/structural failures to continue parsing, which improves robustness but can hide partial data quality issues.
- **Study notes:** Focus on packet ordering assumptions (`UserId` then sigs, subkey then binding/revocation sig) and revocation handling (`shouldReplaceSubkeySig`, primary revocation verification).

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/read.go`
- **Purpose:** Parses encrypted/signed OpenPGP messages, decrypts (public-key or passphrase), and verifies inline or detached signatures.
- **Important symbols/config:** `MessageDetails`, `PromptFunction`, `ReadMessage`, `readSignedMessage`, `hashForSignature`, `signatureCheckReader`, `checkReader`, `CheckDetachedSignature`, `CheckArmoredDetachedSignature`.
- **Dependencies:** `packet` reader/packet types, `armor`, `errors`, `crypto` hash registry, `io`, `strconv`.
- **Integration role:** Main inbound pipeline: packet scan → key/passphrase resolution → decrypted stream pushback → literal-data reader that performs deferred signature/MDC validation at EOF.
- **Risks:**  
  - `UnverifiedBody` must be read to EOF before trusting content; callers that stop early may skip signature/MDC failure.  
  - Prompt callback may be invoked repeatedly until success/error (potential UX/control-flow trap).  
  - Unsupported nested one-pass signatures (`!IsLast`) return error.
- **Study notes:** Track the deferred-validation pattern carefully: verification result is populated during final read, not at `ReadMessage` return time.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/crypto/openpgp/write.go`
- **Purpose:** Produces OpenPGP signatures and encrypted payloads (binary/text detached signatures, symmetric encryption, public-key encryption, optional signing).
- **Important symbols/config:** `DetachSign*`/`ArmoredDetachSign*`, `SymmetricallyEncrypt`, `Encrypt`, `Sign`, `writeAndSign`, `signatureWriter`, `FileHints`, `intersectPreferences`.
- **Dependencies:** `packet` serialization APIs, `armor`, `errors`, `s2k` hash-ID mapping, `crypto`, `hash`, `io`, `time`, `strconv`.
- **Integration role:** Main outbound pipeline: choose recipient-compatible cipher/hash preferences, emit encrypted session keys, wrap literal data, optionally emit one-pass signature + trailing signature packet.
- **Risks:**  
  - `intersectPreferences` mutates input slice in place; safe here but easy to misuse if reused elsewhere.  
  - Algorithm negotiation prefers list order (e.g., AES128 before AES256 unless config override matches candidate).  
  - Signature is finalized on `Close`; failing to close writer yields incomplete/invalid output.
- **Study notes:** Understand preference intersection flow (`preferredSymmetric`/`preferredHash`) and how config overrides are applied only if still inside negotiated candidates.

