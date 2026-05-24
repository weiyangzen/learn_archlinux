# Research: sources/virtualization-containers/moby/vendor/github.com/fernet/fernet-go/generate.json

Source group: `group-033310-6c0e99f8006c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/fernet/fernet-go/License`
- **Purpose:** MIT license text for vendored `fernet-go`.
- **Important symbols/config:** Legal grant includes use/copy/modify/distribute/sublicense/sell; requires preserving copyright + permission notice.
- **Dependencies:** None (legal metadata file).
- **Integration role:** Governs reuse of this vendored crypto helper inside Moby’s source tree.
- **Risks:** Compliance risk if notice is removed from redistributed binaries/source bundles.
- **Study notes:** Standard permissive MIT; warranty/liability disclaimer is explicit.

### `sources/virtualization-containers/moby/vendor/github.com/fernet/fernet-go/Readme`
- **Purpose:** High-level package description and interoperability statement.
- **Important symbols/config:** Fernet uses 256-bit key, time-bound token semantics, compatibility with `github.com/fernet/spec`, `go get` install path.
- **Dependencies:** References external Fernet spec and GoDoc.
- **Integration role:** Developer-facing orientation for the vendored library.
- **Risks:** Mentions legacy `go get` workflow and `godoc.org` link; documentation may be historically dated.
- **Study notes:** Confirms this implementation is intended to exchange tokens with other Fernet implementations.

### `sources/virtualization-containers/moby/vendor/github.com/fernet/fernet-go/fernet.go`
- **Purpose:** Core Fernet token creation and verification (encrypt-then-MAC) implementation.
- **Important symbols/config:**
  - Constants define token layout: `version=0x80`, timestamp/IV/payload offsets, `overhead`, `maxClockSkew=60s`.
  - `gen` builds binary token: version + UNIX ts + IV + AES-CBC(PKCS7 payload) + HMAC-SHA256.
  - `verify` checks version, TTL/clock skew, HMAC (`subtle.ConstantTimeCompare`), CBC decrypt, PKCS7 unpad.
  - Public API: `EncryptAndSignAtTime`, `EncryptAndSign`, `VerifyAndDecrypt`.
  - Base64 URL encoding via package-global `encoding`.
- **Dependencies:** `crypto/aes`, `cipher`, `hmac`, `sha256`, `rand`, `subtle`, `encoding/base64`, `encoding/binary`, `time`, `io`; internal `Key` split (`signBytes`/`cryptBytes`).
- **Integration role:** Security-critical primitive used by callers needing authenticated encrypted tokens with optional TTL and key rotation (`[]*Key` verify loop).
- **Risks:**
  - `VerifyAndDecrypt` ignores base64 decode error (`n, _ := encoding.Decode`), relying on downstream structural checks.
  - `ttl <= 0` disables age expiry by design; misuse can unintentionally accept old tokens.
  - Uses CBC+HMAC per Fernet spec (correct for spec), but modern systems often prefer AEAD for new designs.
- **Study notes:** Token verification tries keys in order; supports rotation semantics (new key first, old keys retained for validation).

### `sources/virtualization-containers/moby/vendor/github.com/fernet/fernet-go/generate.json`
- **Purpose:** Test vector for deterministic token generation.
- **Important symbols/config:** Fixed `now`, fixed IV bytes `[0..15]`, known `secret`, expected `token` for plaintext `"hello"`.
- **Dependencies:** Consumed by test harness (not shown here) validating spec-conformant encoding/encryption/MAC.
- **Integration role:** Regression guard to ensure implementation matches canonical Fernet output.
- **Risks:** If code changes token format/padding/time handling, this vector will fail immediately.
- **Study notes:** Deterministic IV/time are only for tests; production path uses random IV.

### `sources/virtualization-containers/moby/vendor/github.com/fernet/fernet-go/invalid.json`
- **Purpose:** Negative test vectors for malformed/invalid tokens.
- **Important symbols/config:** Cases include bad MAC, short token, invalid base64, block-size mismatch, padding error, future timestamp skew, expired TTL, IV tamper, very short payload.
- **Dependencies:** Test harness should assert all cases fail verification.
- **Integration role:** Hardens parser/validator behavior against malformed and adversarial input.
- **Risks:** Coverage is strong for structural errors, but still bounded by listed cases; future parser changes could reintroduce edge bugs if not expanded.
- **Study notes:** Explicitly captures both cryptographic integrity failures and temporal policy failures.

### `sources/virtualization-containers/moby/vendor/github.com/fernet/fernet-go/key.go`
- **Purpose:** Fernet key type and key encoding/decoding utilities.
- **Important symbols/config:**
  - `type Key [32]byte`; first 16 bytes signing key, last 16 bytes AES key (`signBytes`, `cryptBytes`).
  - `Generate` fills key with `crypto/rand`.
  - `Encode` outputs URL-safe base64.
  - `DecodeKey` accepts hex, standard base64, or URL-safe base64; enforces exact 32-byte decoded length (`errKeyLen`).
  - `DecodeKeys` requires at least one key (`errNoKeys`); `MustDecodeKeys` panics on error.
- **Dependencies:** `crypto/rand`, `encoding/base64`, `encoding/hex`, `io`, `errors`; package-global `encoding` from `fernet.go`.
- **Integration role:** Input boundary for key material and rotation lists used by encrypt/verify paths.
- **Risks:** `MustDecodeKeys` panic is unsafe in untrusted/runtime-config paths; best for static initialization only.
- **Study notes:** Multi-format decode eases interop/migration from systems storing keys in different encodings.

### `sources/virtualization-containers/moby/vendor/github.com/fernet/fernet-go/verify.json`
- **Purpose:** Positive verification test vectors.
- **Important symbols/config:** Same token/key validates with `ttl_sec=60` and with `ttl_sec=-1` (non-expiring mode).
- **Dependencies:** Test harness should set `now` exactly and compare decrypted `src` to `"hello"`.
- **Integration role:** Confirms acceptance path for valid token and intended TTL semantics.
- **Risks:** Demonstrates that negative TTL bypasses expiration checks; callers must set policy intentionally.
- **Study notes:** Complements `invalid.json` by asserting both bounded and unbounded TTL acceptance behavior.

