# Research: sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/keywrap/pkcs7/keywrapper_pkcs7.go

Source group: `group-035167-806aa5956280`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/keywrap/pkcs7/keywrapper_pkcs7.go`

### Purpose
Implements an `ocicrypt` `keywrap.KeyWrapper` backend for PKCS#7 envelope encryption/decryption of layer key metadata (`optsData`). It wraps encrypted layer key material for X.509 recipients and unwraps it using provided private keys.

### Important symbols and configuration
- `type pkcs7KeyWrapper struct{}`
  - Concrete wrapper implementing the `keywrap.KeyWrapper` interface.
- `NewKeyWrapper()`
  - Factory returning this backend.
- `GetAnnotationID()`
  - Returns fixed annotation key: `org.opencontainers.image.enc.keys.pkcs7`.
- `WrapKeys(ec, optsData)`
  - Reads recipient cert bytes from `ec.Parameters["x509s"]`.
  - Parses certs via `collectX509s`.
  - Sets `pkcs7.ContentEncryptionAlgorithm = pkcs7.EncryptionAlgorithmAES128GCM`.
  - Calls `pkcs7.Encrypt(optsData, x509Certs)`.
- `UnwrapKey(dc, pkcs7Packet)`
  - Expects:
    - `dc.Parameters["privkeys"]`
    - `dc.Parameters["privkeys-passwords"]` (must match key count)
    - `dc.Parameters["x509s"]` (required for recipient matching/decrypt)
  - Parses packet with `pkcs7.Parse`, then tries all key/cert combinations via `p7.Decrypt(...)`.
- Helper accessors:
  - `GetPrivateKeys`, `getPrivateKeysPasswords`, `NoPossibleKeys`, `collectX509s`.
- PKCS7 limitations surfaced in API:
  - `GetKeyIdsFromPacket(...)` returns `nil, nil`.
  - `GetRecipients(...)` returns placeholder `["[pkcs7]"]`.

### Dependencies
- Internal:
  - `github.com/containers/ocicrypt/config`
  - `github.com/containers/ocicrypt/keywrap`
  - `github.com/containers/ocicrypt/utils` (`ParseCertificate`, `ParsePrivateKey`)
- External:
  - `github.com/smallstep/pkcs7`
- Crypto/X509:
  - Go `crypto`, `crypto/x509`.

### Integration role
This file is the PKCS#7-specific plug-in in ocicrypt’s key-wrapping layer. It maps ocicrypt parameter maps (`map[string][][]byte`) to cert/key parsing and PKCS#7 operations, and provides the annotation identifier used in image encryption metadata.

### Risks / edge cases
- Global mutable state: `pkcs7.ContentEncryptionAlgorithm` is package-level; changing it in `WrapKeys` can create cross-call or concurrency side effects.
- Strict parameter coupling:
  - Missing `privkeys` or `x509s` hard-fails in decrypt path.
  - Password array length mismatch hard-fails.
- Decrypt loop swallows per-attempt decrypt errors (`continue`), returning only final generic failure; debugging failed key selection may be difficult.
- `GetKeyIdsFromPacket`/`GetRecipients` are effectively non-informative for PKCS7 packets (by design here).
- Minor maintenance signal: `NewKeyWrapper` comment says “using jwe” though this file is PKCS7.

### Study notes
- Parameter contract is implicit and key names are hardcoded (`"x509s"`, `"privkeys"`, `"privkeys-passwords"`); callers must match exactly.
- Decryption requires both private keys and recipient certs, not just private keys.
- Behavior with no recipients in `WrapKeys`: returns `(nil, nil)` intentionally (“no recipients is not an error”).

