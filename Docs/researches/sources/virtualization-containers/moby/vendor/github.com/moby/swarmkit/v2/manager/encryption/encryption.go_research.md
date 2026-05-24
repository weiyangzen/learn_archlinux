# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/encryption/encryption.go

Source group: `group-033803-7f63e5c3dad7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/encryption/encryption.go`

- **Purpose**: Core abstraction layer for SwarmKit record encryption/decryption; defines common interfaces, serialization helpers, key formatting, and default algorithm selection.
- **Important symbols/configuration**:
  - `Decrypter`, `Encrypter` interfaces over `api.MaybeEncryptedRecord`.
  - `NoopCrypter` (`MaybeEncryptedRecord_NotEncrypted`) for pass-through plaintext handling.
  - `MultiDecrypter` maps `Algorithm -> []Decrypter` to support key rotation and mixed historical data.
  - `Decrypt([]byte, Decrypter)` and `Encrypt([]byte, Encrypter)` marshal/unmarshal protobuf `MaybeEncryptedRecord`.
  - `Defaults(key, fips)` chooses:
    - FIPS mode: Fernet only.
    - Non-FIPS: NACL for encryption, and multi-decrypt via NACL + Fernet.
  - `GenerateSecretKey()` returns random `naclSecretboxKeySize` bytes.
  - Human key format: prefix `SWMKEY-1-` + base64 raw encoding.
- **Dependencies**:
  - `github.com/moby/swarmkit/v2/api` for wire record schema and enum algorithms.
  - `github.com/gogo/protobuf/proto` for marshaling.
  - `github.com/pkg/errors` for wrapped errors.
  - stdlib crypto/rand, base64, strings.
- **Integration role**:
  - Central entrypoint used by higher-level manager/raft code to persist encrypted blobs in a single protobuf envelope.
  - Enables rolling algorithm/key transitions without immediate full data rewrite.
- **Risks / caveats**:
  - `NewMultiDecrypter` silently ignores decrypters that are neither `MultiDecrypter` nor `specificDecrypter`.
  - No deduplication in `MultiDecrypter`; repeated decrypters can cause redundant attempts.
  - `GenerateSecretKey` panics on RNG failure (availability-hard failure).
  - `NewFernet`/`NewNACLSecretbox` callers can pass wrong-length keys; `copy` behavior is silent (truncate/zero-pad), shifting failure to runtime decrypt checks.
  - `ErrCannotDecrypt` flattens root causes into message text.
- **Study notes**:
  - Confirm where `Defaults(..., fips=true)` is enforced in daemon config path.
  - Trace all producers/consumers of `MaybeEncryptedRecord` to verify algorithm-mismatch handling.
  - Check tests for key rotation paths using `MultiDecrypter`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/encryption/fernet.go`

- **Purpose**: Fernet-based `Encrypter`/`Decrypter` implementation for `MaybeEncryptedRecord`.
- **Important symbols/configuration**:
  - `Fernet` struct holds a single `fernet.Key`.
  - `Algorithm()` reports `MaybeEncryptedRecord_FernetAES128CBC`.
  - `Encrypt` uses `fernet.EncryptAndSign`; stores ciphertext in `Data` (no `Nonce` field used).
  - `Decrypt` enforces algorithm match, then `VerifyAndDecrypt(record.Data, -1, keys)` where `-1` disables TTL/expiry checks.
- **Dependencies**:
  - `github.com/fernet/fernet-go`.
  - `github.com/moby/swarmkit/v2/api`.
- **Integration role**:
  - Provides FIPS-compatible/default fallback decrypt path in mixed environments.
  - Used directly by `Defaults` and indirectly by `MultiDecrypter`.
- **Risks / caveats**:
  - TTL disabled by design; tokens never expire in this storage use case.
  - Key length is not explicitly validated on construction (`copy` semantics).
  - Decrypt failure returns generic “no decryption key...” even if data corruption is the cause.
- **Study notes**:
  - Verify whether compliance expectations around Fernet token timestamps are documented elsewhere.
  - Compare failure telemetry granularity vs NACL path for operational debugging.

### `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/encryption/nacl.go`

- **Purpose**: Default NACL Secretbox implementation (`XSalsa20-Poly1305`) for authenticated encryption of records.
- **Important symbols/configuration**:
  - Constants: `naclSecretboxKeySize=32`, `naclSecretboxNonceSize=24`.
  - `NACLSecretbox` stores fixed-size key array.
  - `Encrypt` generates random 24-byte nonce via `crypto/rand`; writes ciphertext to `Data`, nonce to `Nonce`.
  - `Decrypt` checks algorithm and nonce length; uses `secretbox.Open`.
- **Dependencies**:
  - `golang.org/x/crypto/nacl/secretbox`.
  - stdlib `crypto/rand`, `io`.
  - `github.com/moby/swarmkit/v2/api`.
- **Integration role**:
  - Primary non-FIPS encryption algorithm selected by `Defaults`.
  - Carries nonce explicitly in protobuf record for deterministic decrypt.
- **Risks / caveats**:
  - Constructor does not enforce key length; malformed input can produce unusable key material.
  - RNG failure aborts encryption operation.
  - Nonce length mismatch is a hard error; any serialization/transport corruption is fatal to decrypt.
- **Study notes**:
  - Validate upstream key derivation/provisioning always yields full 32-byte keys.
  - Review rotation workflow to ensure NACL old/new keys are both registered in `MultiDecrypter` during transition.

