# Research: sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/keywrap/pkcs7/keywrapper_pkcs7.go

Source group: `group-028824-f1ddf66f2f31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/keywrap/pkcs7/keywrapper_pkcs7.go`

### Purpose
Implements an `ocicrypt` `keywrap.KeyWrapper` backend for PKCS#7 envelope encryption/decryption of layer key metadata (`optsData`). It maps OCI encryption/decryption configs to PKCS#7 operations.

### Important Symbols / Configuration
- `type pkcs7KeyWrapper struct{}`
  - Concrete wrapper implementation.
- `NewKeyWrapper() keywrap.KeyWrapper`
  - Factory used by keywrap registration/callers.
- `GetAnnotationID() string`
  - Returns annotation key: `org.opencontainers.image.enc.keys.pkcs7`.
- `WrapKeys(ec *config.EncryptConfig, optsData []byte) ([]byte, error)`
  - Reads recipient certs from `ec.Parameters["x509s"]`.
  - Sets `pkcs7.ContentEncryptionAlgorithm = pkcs7.EncryptionAlgorithmAES128GCM`.
  - Calls `pkcs7.Encrypt(optsData, x509Certs)`.
- `UnwrapKey(dc *config.DecryptConfig, pkcs7Packet []byte) ([]byte, error)`
  - Requires:
    - `dc.Parameters["privkeys"]`
    - `dc.Parameters["privkeys-passwords"]` (same length as `privkeys`)
    - `dc.Parameters["x509s"]`
  - Parses packet via `pkcs7.Parse`, then tries all private-key/cert pairs with `p7.Decrypt(...)`.
- Helpers:
  - `collectX509s(...)` via `utils.ParseCertificate`.
  - `GetPrivateKeys`, `NoPossibleKeys`, `getPrivateKeysPasswords`.
- Metadata/introspection:
  - `GetKeyIdsFromPacket(...)` returns `nil, nil` (unsupported for PKCS#7).
  - `GetRecipients(...)` returns placeholder `["[pkcs7]"]`.

### Dependencies
- Internal:
  - `github.com/containers/ocicrypt/config`
  - `github.com/containers/ocicrypt/keywrap`
  - `github.com/containers/ocicrypt/utils` (cert/private key parsing)
- External:
  - `github.com/smallstep/pkcs7`
  - Go `crypto`, `x509`, `errors`, `fmt`

### Integration Role
Acts as one selectable key-wrapper backend in container image encryption flow:
- Encrypt path: wraps serialized symmetric-layer options for certificate recipients.
- Decrypt path: unwraps those options using provided private keys/certs.
- Annotation ID ties this wrapper to OCI manifest annotations so runtime tooling can route to PKCS#7 logic.

### Risks / Edge Cases
- Global mutable setting: `pkcs7.ContentEncryptionAlgorithm` is package-level state in dependency; potential cross-call interference/concurrency surprises.
- Strict password-array length check may reject valid unencrypted keys unless caller passes matching empty password entries.
- Decrypt attempts are brute-force over all key/cert pairs; can be slow with many inputs.
- Inner decrypt errors are swallowed (`continue`), reducing diagnosability.
- `GetKeyIdsFromPacket` unsupported, so key-id based optimization/selection is unavailable.
- Requires certs for decrypt path; absence of `x509s` fails even if private key exists.

### Study Notes
- Parameter contract is stringly typed (`map[string][][]byte`); upstream callers must populate exact keys.
- “No recipients” in `WrapKeys` returns `(nil, nil)` intentionally, not an error.
- PKCS#7 recipient reporting is intentionally lossy (`[pkcs7]` placeholder), unlike JWE/PGP-style recipient introspection.

