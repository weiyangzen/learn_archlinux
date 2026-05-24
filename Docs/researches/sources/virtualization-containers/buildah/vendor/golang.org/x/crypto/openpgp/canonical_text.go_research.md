# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/openpgp/canonical_text.go

Source group: `group-028072-24dcd29f14d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/openpgp/canonical_text.go`
- **Purpose:** Wraps a `hash.Hash` so text signatures hash canonical OpenPGP text form (line endings normalized to `\r\n`) per RFC 4880 §5.2.1.
- **Important symbols/config:** `NewCanonicalTextHash`, `canonicalTextHash{h,s}`, `Write` state machine (`s=0` normal, `s=1` after `\r`), shared `newline` constant.
- **Dependencies:** Only Go `hash` package plus caller-provided hash implementation.
- **Integration role:** Used by signature verification/signing paths for text signatures (`SigTypeText`) via `hashForSignature` in `read.go`/`write.go`.
- **Risks:** `Write` forwards data to `cth.h.Write` but ignores returned errors; assumes hash writers are effectively error-free. Stateful normalization across chunked writes is subtle and easy to regress.
- **Study notes:** Verify behavior for `\n`, `\r\n`, trailing `\r`, and split buffers (`...\r` then `\n...`) when modifying.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/openpgp/keys.go`
- **Purpose:** Core OpenPGP key/entity model plus keyring lookup, parsing armored/binary keyrings, key generation, serialization, and identity certification helpers.
- **Important symbols/config:** `Entity`, `Identity`, `Subkey`, `Key`, `KeyRing` interface; selection logic `primaryIdentity`, `encryptionKey`, `signingKey`; parsing flow `ReadArmoredKeyRing` → `ReadKeyRing` → `ReadEntity` with `addUserID`/`addSubkey`; generation `NewEntity`; output `SerializePrivate`/`Serialize`; trust extension `SignIdentity`.
- **Dependencies:** `crypto/rsa`, `io`, `time`; OpenPGP subpackages `armor`, `errors`, `packet`.
- **Integration role:** Supplies key material and policy decisions used by message encrypt/decrypt/sign/verify code (`read.go`, `write.go`), including key-usage filtering and recipient/signer selection.
- **Risks:**  
  - Identity map iteration is non-deterministic; “first identity” fallback is unstable unless a primary ID is marked.  
  - `DecryptionKeys` checks encryption flags but not explicit expiration/revocation in that method.  
  - Unsupported/structural parse errors can be skipped to continue scanning; good for resilience, but may hide malformed keyring issues unless surfaced by caller.
- **Study notes:** Focus on self-signature validation requirements, subkey signature replacement rules (`shouldReplaceSubkeySig`), and how usage flags gate `KeysByIdUsage`.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/openpgp/read.go`
- **Purpose:** High-level read path for encrypted/signed messages and detached signature verification.
- **Important symbols/config:** `MessageDetails` (especially deferred trust fields `SignatureError`, `UnverifiedBody` semantics), `ReadMessage`, `readSignedMessage`, `hashForSignature`, `signatureCheckReader`, `checkReader`, `CheckDetachedSignature`, `CheckArmoredDetachedSignature`.
- **Dependencies:** `crypto`, `hash`, `io`, `strconv`; OpenPGP `armor`, `errors`, `packet`; blank import `crypto/sha256` to ensure availability.
- **Integration role:** Central consumer-side pipeline: parse packet stream, resolve decryption keys/passphrase via `KeyRing` + `PromptFunction`, stream body while verifying signatures and MDC on EOF/close.
- **Risks:**  
  - Caller must read `UnverifiedBody` to EOF to finalize signature/MDC checks; partial reads can lead to trusting unchecked data.  
  - Prompt loop retries indefinitely until success/error from callback.  
  - Package is explicitly deprecated/unmaintained except security fixes, increasing long-term maintenance risk.
- **Study notes:** Track control flow labels (`ParsePackets`, `FindKey`, `FindLiteralData`) and EOF-triggered verification/close behavior; this is where most misuse bugs happen.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/crypto/openpgp/write.go`
- **Purpose:** High-level write path for detached signatures, symmetric encryption, public-key encryption, optional signing, and packet composition.
- **Important symbols/config:** Detached APIs (`DetachSign*`, `ArmoredDetachSign*`), encryption APIs (`SymmetricallyEncrypt`, `Encrypt`), signing API (`Sign`), shared builder `writeAndSign`, preference matcher `intersectPreferences`, stream finalizer `signatureWriter`, utility `noOpCloser`.
- **Dependencies:** `crypto`, `hash`, `io`, `strconv`, `time`; OpenPGP `armor`, `errors`, `packet`, `s2k`.
- **Integration role:** Producer-side counterpart to `read.go`; chooses mutually supported algorithms from recipient preferences, emits key packets + encrypted payload + optional one-pass/signature packets in proper order.
- **Risks:**  
  - `intersectPreferences` mutates slice in place; safe here but fragile if reused incorrectly.  
  - `detachSign` ignores `io.Copy` error when hashing message before signing.  
  - Negotiation failure (`no common algorithms` / unavailable hash implementations) is runtime and recipient-set dependent.
- **Study notes:** Study algorithm negotiation (`candidate*`, defaults, config override) and close-order in `signatureWriter.Close()`; packet sequencing correctness depends on it.

