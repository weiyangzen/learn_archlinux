# Research: sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/keywrap/pkcs7/keywrapper_pkcs7.go

Source group: `group-037266-2c1f7f7d37e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/keywrap/pkcs7/keywrapper_pkcs7.go`

**Purpose**
- Implements an `ocicrypt` `keywrap.KeyWrapper` using PKCS#7 to encrypt/decrypt the per-layer symmetric metadata (`optsData`) for OCI image layer encryption workflows.
- Exposes PKCS#7-specific annotation ID: `org.opencontainers.image.enc.keys.pkcs7`.

**Important Symbols / Configuration**
- `type pkcs7KeyWrapper struct{}`
- `NewKeyWrapper() keywrap.KeyWrapper`: constructor.
- `GetAnnotationID() string`: returns PKCS#7 annotation key.
- `WrapKeys(ec, optsData)`: reads recipient certs from `ec.Parameters["x509s"]`, sets `pkcs7.ContentEncryptionAlgorithm = pkcs7.EncryptionAlgorithmAES128GCM`, then `pkcs7.Encrypt`.
- `collectX509s(x509s [][]byte)`: parses cert blobs via `utils.ParseCertificate(..., "PKCS7")`.
- `UnwrapKey(dc, pkcs7Packet)`: requires:
  - `dc.Parameters["privkeys"]`
  - `dc.Parameters["privkeys-passwords"]` (must match key count exactly)
  - `dc.Parameters["x509s"]`
  Then parses packet and tries decrypt across all private-key/cert combinations.
- `GetKeyIdsFromPacket(...)`: returns `nil, nil` (unsupported for PKCS#7 here).
- `GetRecipients(...)`: returns placeholder `["[pkcs7]"]`.

**Dependencies**
- Standard library: `crypto`, `crypto/x509`, `errors`, `fmt`.
- Internal ocicrypt:
  - `config` for `EncryptConfig`/`DecryptConfig`.
  - `keywrap` interface.
  - `utils.ParseCertificate` / `utils.ParsePrivateKey`.
- External: `github.com/smallstep/pkcs7` for PKCS#7 parse/encrypt/decrypt.

**Integration Role**
- Vendor plugin-style key wrapper used by ocicrypt/skopeo encryption stack.
- Operates through shared parameter maps (`map[string][][]byte`) with expected keys (`x509s`, `privkeys`, `privkeys-passwords`).
- Acts as one wrapper backend selected by annotation ID in encrypted image metadata.

**Risks / Edge Cases**
- Global mutable setting: `pkcs7.ContentEncryptionAlgorithm` is package-level state; concurrent use by other code paths could cause unintended algorithm coupling.
- Password handling is strict: empty `privkeys-passwords` fails unless length equals `privkeys`; unencrypted keys still require aligned empty entries.
- `WrapKeys` silently returns `(nil, nil)` when no recipient certs are provided, which may hide misconfiguration upstream.
- `UnwrapKey` stops on first key-parse error (returns immediately) rather than trying remaining keys.
- Brute-force key/cert nested loop may be costly with large key/cert sets.
- Recipient/key ID introspection is effectively unavailable (`GetKeyIdsFromPacket` unsupported, recipients placeholder-only).

**Study Notes**
- Parameter contract is implicit in map keys; worth tracing where these keys are populated in higher layers.
- Compare this PKCS#7 flow with other wrappers (e.g., JWE/PGP) to understand feature gaps (recipient listing, key IDs).
- Investigate thread-safety implications of setting `pkcs7.ContentEncryptionAlgorithm` globally in shared processes.

