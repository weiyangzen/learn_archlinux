# Research: sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/keywrap/pkcs11/keywrapper_pkcs11.go

Source group: `group-037265-18c7e6dfe152`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/keywrap/pkcs11/keywrapper_pkcs11.go`

### Purpose
Implements an `ocicrypt` key wrapper for PKCS#11-backed key material. It wraps layer encryption metadata (`optsData`) to PKCS#11 recipients during encrypt, and unwraps it with PKCS#11 private key YAML definitions during decrypt.

### Important symbols and configuration
- `type pkcs11KeyWrapper struct{}`
  - Concrete `keywrap.KeyWrapper` implementation.
- `GetAnnotationID()`
  - Returns annotation key: `org.opencontainers.image.enc.keys.pkcs11`.
- `NewKeyWrapper()`
  - Factory returning this wrapper implementation.
- `WrapKeys(ec *config.EncryptConfig, optsData []byte)`
  - Reads recipients from:
    - `ec.Parameters["pkcs11-pubkeys"]`
    - `ec.Parameters["pkcs11-yamls"]`
  - Uses `addPubKeys(...)` to parse/normalize recipient keys.
  - Calls `pkcs11.EncryptMultiple(...)`.
  - Returns `nil, nil` when no recipients (explicitly non-error).
- `UnwrapKey(dc *config.DecryptConfig, jsonString []byte)`
  - Private keys come only from `dc.Parameters["pkcs11-yamls"]` via `GetPrivateKeys`.
  - Optional PKCS#11 runtime policy from `dc.Parameters["pkcs11-config"]` via `p11confFromParameters`.
  - Parses each private key with `utils.ParsePrivateKey(..., "PKCS11")`, keeps only `*pkcs11.Pkcs11KeyFileObject`.
  - Calls `pkcs11.Decrypt(...)`.
- `NoPossibleKeys`, `GetPrivateKeys`, `GetKeyIdsFromPacket`, `GetRecipients`
  - Capability/helpers for wrapper orchestration; PKCS#11 recipient reporting is placeholder-like (`"[pkcs11]"`).
- `addPubKeys(...)`
  - Parses public key blobs with `utils.ParsePublicKey(..., "PKCS11")`.
  - Applies optional module path restrictions to `Pkcs11KeyFileObject.Uri`.
- `p11confFromParameters(...)`
  - Parses first `pkcs11-config` entry with `pkcs11.ParsePkcs11ConfigFile`.

### Dependencies
- `github.com/containers/ocicrypt/config` for encrypt/decrypt config structs.
- `github.com/containers/ocicrypt/crypto/pkcs11` for PKCS#11 object types and encrypt/decrypt/config parse operations.
- `github.com/containers/ocicrypt/keywrap` for interface contract.
- `github.com/containers/ocicrypt/utils` for generic key parsing.

### Integration role
Bridges high-level OCI image encryption flow and PKCS#11 token-backed keys:
- Uses parameter maps as the API boundary for keys/config.
- Injects module directory/path restrictions into parsed PKCS#11 URIs before crypto operations.
- Handles both recipient collection and decryption key selection within wrapper contract used by image copy/encryption pipelines.

### Risks / edge cases
- `p11confFromParameters` indexes `[0]` when `pkcs11-config` key exists; assumes non-empty slice.
- `UnwrapKey` fails fast on any private key parse error, rather than skipping bad entries.
- Recipient sources include both `"pkcs11-pubkeys"` and `"pkcs11-yamls"` in `WrapKeys`; semantics depend on parser accepting both.
- `GetKeyIdsFromPacket` returns `(nil, nil)` and `GetRecipients` returns constant marker, limiting introspection/debug metadata.
- Error text typo: `"EncryptMulitple"` (non-functional, but noisy for log/search consistency).

### Study notes
- Concurrency detail is intentional: `append([][]byte{}, ...)` clones the slice header/backing array to avoid races in concurrent `WrapKeys` calls.
- PKCS#11 config is optional and only applied when parsed key type is `*Pkcs11KeyFileObject`.
- Decrypt path only considers `"pkcs11-yamls"` as private key inputs; this is the key knob to trace in caller configs.

