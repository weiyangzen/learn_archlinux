### FILE: `sources/virtualization-containers/moby/vendor/github.com/ProtonMail/go-crypto/openpgp/x25519/x25519.go`

**Purpose**
- Implements OpenPGP X25519 PKESK session-key encryption/decryption flow, including key generation/validation, HKDF-based key derivation, AES key-wrap, and wire-field encode/decode helpers.

**Important symbols and configuration**
- `KeySize`: fixed to `x25519lib.Size` (32 bytes).
- `hkdfInfo`: `"OpenPGP X25519"` domain separation label for HKDF.
- `aes128KeySize`: 16-byte KEK derived for AES key wrapping.
- `PublicKey{Point []byte}` / `PrivateKey{PublicKey, Secret []byte}`: lightweight key containers.
- `GenerateKey` + internal `generateKey`: creates keypair, retries if random private scalar is all-zero (max 10 rounds).
- `Validate`: recomputes public key from private and constant-time compares.
- `Encrypt`/`Decrypt`: X25519 shared secret + `applyHKDF` => KEK, then `keywrap.Wrap`/`Unwrap`.
- `EncodeFields`/`DecodeFields` and `EncodedFieldsLength`: packet field framing for v3/v6 differences (`cipherFunction` byte only for non-v6).

**Dependencies**
- `github.com/cloudflare/circl/dh/x25519`: keygen and shared-secret operations.
- `golang.org/x/crypto/hkdf` + `crypto/sha256`: KDF.
- `github.com/ProtonMail/go-crypto/openpgp/aes/keywrap`: AES key wrap/unwrap for session key.
- `github.com/ProtonMail/go-crypto/openpgp/errors`: typed OpenPGP errors.
- `crypto/subtle`: constant-time copy/compare utilities.
- `io`: randomness and stream read/write.

**Integration role**
- This is the X25519 primitive glue used by OpenPGP packet handling: produces/consumes the encrypted session-key fields and bridges asymmetric ECDH to symmetric session-key material for message decryption/encryption.

**Risks / sharp edges**
- Length assumptions on in-memory key fields are not uniformly validated.
- `Validate` and `Decrypt` use `subtle.ConstantTimeCopy` into 32-byte arrays; malformed `Secret` shorter than 32 can panic.
- `Decrypt` does not pre-check `privateKey.PublicKey.Point` length before `applyHKDF`; malformed shorter value can panic.
- `DecodeFields` subtracts 1 from `followingLen` for non-v6 without explicit lower-bound check; malformed length byte can underflow (byte wraparound) and parse invalid packets.
- `applyHKDF` ignores `io.ReadFull` error from HKDF reader (practically unlikely, but error path is discarded).

**Study notes**
- HKDF input is concatenation: `ephemeralPub || recipientPub || sharedSecret`; this binds both public keys into KEK derivation.
- Low-order point checks rely on `x25519lib.Shared` return value and are converted to key-invalid errors.
- v3/v6 framing difference is localized and easy to audit via `EncodeFields`/`DecodeFields`/`EncodedFieldsLength`.
