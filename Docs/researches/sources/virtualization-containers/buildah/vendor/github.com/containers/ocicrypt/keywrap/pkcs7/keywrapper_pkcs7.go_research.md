# Research: sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/keywrap/pkcs7/keywrapper_pkcs7.go

Source group: `group-027654-ddfae100575a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/keywrap/pkcs7/keywrapper_pkcs7.go`

**Purpose**
- Implements an `ocicrypt` `keywrap.KeyWrapper` using PKCS#7 envelopes to wrap/unwrap per-layer encryption metadata (`optsData`).
- Provides annotation ID `org.opencontainers.image.enc.keys.pkcs7` so higher layers can route encrypted key material to this wrapper.

**Important symbols / configuration**
- `type pkcs7KeyWrapper struct{}`: concrete wrapper implementation.
- `NewKeyWrapper()`: factory used by keywrap registration paths.
- `GetAnnotationID()`: protocol selector for OCI annotations.
- `WrapKeys(ec, optsData)`:
  - Reads recipient cert blobs from `ec.Parameters["x509s"]`.
  - Parses certs via `collectX509s`.
  - Sets global `pkcs7.ContentEncryptionAlgorithm = pkcs7.EncryptionAlgorithmAES128GCM`.
  - Encrypts `optsData` with `pkcs7.Encrypt`.
  - Returns `nil, nil` when no recipients (explicitly treated as non-error).
- `UnwrapKey(dc, pkcs7Packet)`:
  - Requires `dc.Parameters["privkeys"]`, matching-length `["privkeys-passwords"]`, and `["x509s"]`.
  - Parses packet via `pkcs7.Parse`, then tries all private-key/certificate combinations until decrypt succeeds.
- Helper accessors:
  - `GetPrivateKeys`, `getPrivateKeysPasswords`, `NoPossibleKeys`.
- Metadata/introspection limits:
  - `GetKeyIdsFromPacket` returns `nil, nil` (unsupported for PKCS7 here).
  - `GetRecipients` returns placeholder `["[pkcs7]"]`.

**Dependencies**
- Internal:
  - `github.com/containers/ocicrypt/config` (`EncryptConfig`, `DecryptConfig` parameter maps).
  - `github.com/containers/ocicrypt/keywrap` (`KeyWrapper` interface contract).
  - `github.com/containers/ocicrypt/utils` (certificate/private key parsing with context label `"PKCS7"`).
- External:
  - `github.com/smallstep/pkcs7` for envelope parse/encrypt/decrypt primitives.
  - Go `crypto`, `crypto/x509`, `errors`, `fmt`.

**Integration role**
- This file is the PKCS7 backend in ocicrypt’s multi-wrapper architecture (parallel to JWE/PGP wrappers).
- Consumes caller-populated parameter maps (`x509s`, `privkeys`, `privkeys-passwords`) and converts them to parsed key material for packet ops.
- Serves as the bridge between OCI annotation-driven decryption flow and concrete PKCS7 cryptography.

**Risks / edge cases**
- Global mutable setting: `pkcs7.ContentEncryptionAlgorithm` is package-global; concurrent use by other code could cause algorithm selection races/side effects.
- Parameter contract is strict but map-key/stringly typed; missing/mismatched arrays cause runtime errors.
- Decryption loops `keys × certs`; can be inefficient for large sets.
- Errors from unsuccessful key/cert pairs are swallowed (`continue`), reducing diagnosability.
- `WrapKeys` returning `nil, nil` for no recipients may propagate silently depending on upstream handling.
- Recipient/key-ID introspection is intentionally unsupported, reducing observability/debug tooling.

**Study notes**
- Confirm where this wrapper is registered and how `EncryptConfig/DecryptConfig.Parameters` are populated upstream.
- Review `utils.ParseCertificate` and `utils.ParsePrivateKey` accepted formats (PEM/DER, encrypted key handling).
- Check thread-safety expectations around global PKCS7 algorithm setting in the broader process.
- Compare behavior with other keywrappers for consistency in empty-recipient and error-reporting semantics.

