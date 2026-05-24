# Research: sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/algorithm/cipher.go

Source group: `group-032948-a9ab8f31313a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/algorithm/aead.go`
- **Purpose:** Defines OpenPGP AEAD mode IDs and mode-specific behavior (tag length, nonce length, AEAD constructor).
- **Important symbols/config:**
  - `type AEADMode uint8`
  - Constants: `AEADModeEAX=1`, `AEADModeOCB=2`, `AEADModeGCM=3`
  - Methods: `TagLength()`, `NonceLength()`, `New(block cipher.Block) cipher.AEAD`
- **Dependencies:** Go `crypto/cipher`, ProtonMail `eax` and `ocb` implementations.
- **Integration role:** Central adapter from OpenPGP AEAD mode ID to concrete AEAD primitive and parameters needed by packet encryption/decryption logic.
- **Risks:**
  - `New` panics on constructor error instead of returning error.
  - Unknown mode returns `0` lengths; if unchecked upstream, can cause invalid nonce/tag handling.
- **Study notes:** All supported modes currently use 16-byte tags; nonce sizes differ (`EAX 16`, `OCB 15`, `GCM 12`), which is critical for interoperability.

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/algorithm/cipher.go`
- **Purpose:** Encapsulates OpenPGP symmetric ciphers and maps RFC IDs to key/block sizing and block constructors.
- **Important symbols/config:**
  - `type Cipher` interface (`Id`, `KeySize`, `BlockSize`, `New`)
  - `type CipherFunction uint8`
  - Constants: `TripleDES(2)`, `CAST5(3)`, `AES128(7)`, `AES192(8)`, `AES256(9)`
  - `var CipherById map[uint8]Cipher`
- **Dependencies:** Go `crypto/aes`, `crypto/des`, `crypto/cipher`; `golang.org/x/crypto/cast5`.
- **Integration role:** Registry/abstraction used by OpenPGP packet code to resolve cipher IDs and instantiate block ciphers from session keys.
- **Risks:**
  - `New` panics on invalid key length/constructor errors.
  - Unknown IDs/functions return size `0`, requiring strict caller validation.
  - Includes legacy algorithms (`TripleDES`, `CAST5`) that may be policy-restricted elsewhere.
- **Study notes:** `AES192` and `TripleDES` both report 24-byte keys but differ in block size (`16` vs `8`), so callers must not infer block size from key size.

### `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/internal/algorithm/hash.go`
- **Purpose:** Maps OpenPGP hash IDs to Go `crypto.Hash`, with conversion helpers in both directions and optional SHA-1 compatibility paths.
- **Important symbols/config:**
  - `type Hash` interface (ID, availability, constructor, size, string name)
  - Exported vars: `SHA1`, `SHA256`, `SHA384`, `SHA512`, `SHA224`, `SHA3_256`, `SHA3_512`
  - `HashById` map intentionally excludes SHA-1 by default
  - Conversion helpers: `HashIdToHash`, `HashIdToHashWithSha1`, `HashIdToString`, `HashToHashId`, `HashToHashIdWithSha1`
- **Dependencies:** Go `crypto`, `hash`, `fmt`.
- **Integration role:** Policy and interoperability boundary for selecting/validating digest algorithms in signatures and related OpenPGP operations.
- **Risks:**
  - `cryptoHash.String()` panics for unknown IDs.
  - Bidirectional conversion iterates `HashById`; behavior depends on map contents (SHA-1 only via explicit `WithSha1` helpers).
  - Potential caller confusion between strict vs compatibility helpers can accidentally allow/deny SHA-1.
- **Study notes:** Design suggests a default security posture of SHA-1 exclusion, with explicit opt-in compatibility functions for legacy data.

