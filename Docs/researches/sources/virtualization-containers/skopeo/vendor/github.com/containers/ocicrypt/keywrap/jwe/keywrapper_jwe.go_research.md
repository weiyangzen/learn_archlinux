# Research: sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/keywrap/jwe/keywrapper_jwe.go

Source group: `group-037262-6dfb09a3ab5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/keywrap/jwe/keywrapper_jwe.go`

**Purpose**
- Implements an `ocicrypt` key wrapper using JWE for encrypting/decrypting per-layer encryption metadata (`optsData`).
- Exposes wrapper behavior through the `keywrap.KeyWrapper` interface, keyed by annotation ID `org.opencontainers.image.enc.keys.jwe`.

**Important symbols and configuration**
- `type jweKeyWrapper struct{}`
  - Concrete key-wrapper implementation.
- `GetAnnotationID() string`
  - Returns OCI annotation key used to store JWE-wrapped key material.
- `WrapKeys(ec *config.EncryptConfig, optsData []byte) ([]byte, error)`
  - Reads recipients from `ec.Parameters["pubkeys"]`.
  - Builds recipient list via `addPubKeys`.
  - Encrypts with `jose.NewMultiEncrypter(jose.A256GCM, recipients, nil)`.
  - Returns compact result as full JSON serialization (`FullSerialize`).
  - If no recipients are present, returns `(nil, nil)` (explicit non-error no-op).
- `UnwrapKey(dc *config.DecryptConfig, jweString []byte) ([]byte, error)`
  - Parses JWE with allowlists:
    - Key algs: `RSA_OAEP`, `RSA_OAEP_256`, `ECDH_ES_A128KW`, `ECDH_ES_A192KW`, `ECDH_ES_A256KW`
    - Content algs: full RFC7518 §5.1 set (`A128CBC_HS256`…`A256GCM`)
  - Loads keys from `dc.Parameters["privkeys"]`, passwords from `["privkeys-passwords"]`.
  - Tries each private key with `jwe.DecryptMulti`; returns first successful plaintext.
- `addPubKeys(...)`
  - Parses each public key with `utils.ParsePublicKey`.
  - Default alg is `RSA_OAEP`.
  - `*ecdsa.PublicKey` => `ECDH_ES_A256KW`.
  - `*jose.JSONWebKey` can override alg via `key.Algorithm`, but only from explicit allowlist; others rejected.

**Dependencies**
- Internal: `config`, `keywrap`, `utils` from `github.com/containers/ocicrypt/...`.
- External crypto/JWE: `github.com/go-jose/go-jose/v4`.
- Standard: `crypto/ecdsa`, `errors`, `fmt`.

**Integration role**
- This module is the JWE backend plugged into ocicrypt’s generic key-wrapping pipeline.
- It maps generic encrypt/decrypt parameter maps (`Parameters` keys like `pubkeys`, `privkeys`) into JWE recipient/key operations.
- Returned annotation ID links this wrapper’s output to OCI image encryption metadata handling in higher layers.

**Risks / edge cases**
- `WrapKeys` returning `(nil, nil)` on empty recipients may silently skip wrapping if caller doesn’t validate.
- `UnwrapKey` returns generic parse error (`"jose.ParseEncrypted failed"`) without underlying cause, reducing debuggability.
- Password array length must exactly match private key count; strict check can fail mixed-key scenarios.
- `GetKeyIdsFromPacket` is unimplemented (`nil, nil`), so key-ID-based introspection is unavailable.
- `GetRecipients` is placeholder-like (`["[jwe]"]`), not actual recipient extraction.

**Study notes**
- Parameter contract is map-based and string-keyed (`pubkeys`, `privkeys`, `privkeys-passwords`), so caller-side correctness is critical.
- Algorithm allowlisting exists in both parse/decrypt path and JWK handling path, which is important for crypto policy control.
- Multi-recipient encryption + iterative private-key trial suggests compatibility with bundles containing multiple recipient entries without explicit key selection metadata.

