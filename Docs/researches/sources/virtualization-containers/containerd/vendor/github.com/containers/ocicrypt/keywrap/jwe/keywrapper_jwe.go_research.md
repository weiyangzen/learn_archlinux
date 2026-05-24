# Research: sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/keywrap/jwe/keywrapper_jwe.go

Source group: `group-028820-41b89a4a53cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/keywrap/jwe/keywrapper_jwe.go`

**Purpose**
- Implements an `ocicrypt` `keywrap.KeyWrapper` using JWE for wrapping/unwrapping per-layer encryption metadata (`optsData`).
- Provides annotation identity `org.opencontainers.image.enc.keys.jwe` for OCI image encryption metadata routing.

**Important symbols / configuration**
- `type jweKeyWrapper struct{}`: concrete wrapper implementation.
- `GetAnnotationID()`: fixed annotation key for this wrapper.
- `WrapKeys(ec *config.EncryptConfig, optsData []byte) ([]byte, error)`:
  - Reads recipients from `ec.Parameters["pubkeys"]`.
  - Builds JWE recipients via `addPubKeys`.
  - Uses `jose.NewMultiEncrypter(jose.A256GCM, recipients, nil)`.
  - Returns `FullSerialize()` JWE JSON bytes.
  - Returns `(nil, nil)` when no recipients exist (explicit non-error no-op).
- `UnwrapKey(dc *config.DecryptConfig, jweString []byte) ([]byte, error)`:
  - Parses JWE with allowlists:
    - Key algs: `RSA_OAEP`, `RSA_OAEP_256`, `ECDH_ES_A128KW`, `ECDH_ES_A192KW`, `ECDH_ES_A256KW`.
    - Content enc: RFC7518 Section 5.1 set (`A128/192/256CBC_HS*`, `A128/192/256GCM`).
  - Reads private keys from `dc.Parameters["privkeys"]` and passwords from `["privkeys-passwords"]`.
  - Tries each key using `utils.ParsePrivateKey(..., "JWE")` + `jwe.DecryptMulti`.
- `addPubKeys(...)`:
  - Parses each pubkey via `utils.ParsePublicKey(..., "JWE")`.
  - Default alg `RSA_OAEP`; ECDSA pubkey -> `ECDH_ES_A256KW`.
  - If key is `*jose.JSONWebKey` with `Algorithm`, enforces supported algorithm allowlist.

**Dependencies**
- Internal: `github.com/containers/ocicrypt/config`, `keywrap`, `utils`.
- External crypto/JWE: `github.com/go-jose/go-jose/v4`.
- Go crypto type checks: `crypto/ecdsa`.

**Integration role**
- Acts as one pluggable key-wrapper backend in ocicrypt/containerd vendor tree.
- Consumes encrypt/decrypt parameter maps (`pubkeys`, `privkeys`, `privkeys-passwords`) established by higher-level image encryption flows.
- Produces/consumes serialized JWE blobs carried in OCI encryption annotations.

**Risks / edge cases**
- `WrapKeys` returning `(nil, nil)` for no recipients may silently skip JWE wrapping if caller does not validate output.
- `UnwrapKey` error from parse is normalized to `"jose.ParseEncrypted failed"` (drops underlying cause, harder diagnostics).
- Password/key length mismatch is strict and fails early.
- `DecryptMulti` attempts keys sequentially; large key sets may incur latency.
- `GetKeyIdsFromPacket` is stubbed (`nil, nil`), so no key-ID extraction support.
- `GetRecipients` returns placeholder `"[jwe]"`, not actual recipient details.

**Study notes**
- Security posture is primarily allowlist-based for algorithms; `addPubKeys` also blocks unsupported `JWK.Algorithm`.
- Content encryption for wrapping output is fixed to `A256GCM` at creation time, while unwrap accepts broader RFC7518 set for compatibility.
- Parameter naming in maps is contract-critical; missing/mistyped keys lead to decryption unavailability.

