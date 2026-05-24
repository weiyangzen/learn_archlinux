# Research: sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/keywrap/jwe/keywrapper_jwe.go

Source group: `group-035163-f609f2c2474f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/keywrap/jwe/keywrapper_jwe.go`

**Purpose**
- Implements an `ocicrypt` `KeyWrapper` using JWE (JSON Web Encryption) for encrypting/decrypting per-layer key metadata (`optsData`).
- Bridges ocicrypt config (`EncryptConfig` / `DecryptConfig`) with `go-jose` multi-recipient encryption.

**Important Symbols / Configuration**
- `type jweKeyWrapper struct{}`
- `GetAnnotationID()`: returns OCI annotation key `org.opencontainers.image.enc.keys.jwe`.
- `NewKeyWrapper()`: factory returning this wrapper as `keywrap.KeyWrapper`.
- `WrapKeys(ec, optsData)`:
  - Reads recipients from `ec.Parameters["pubkeys"]`.
  - Builds recipients via `addPubKeys`.
  - Uses `jose.NewMultiEncrypter(jose.A256GCM, recipients, nil)`.
  - Returns `jwe.FullSerialize()` bytes.
  - If no recipients, returns `(nil, nil)` intentionally.
- `UnwrapKey(dc, jweString)`:
  - Parses JWE with explicit allowlists:
    - Key encryption algs: `RSA_OAEP`, `RSA_OAEP_256`, `ECDH_ES_A128KW/A192KW/A256KW`
    - Content encryption algs: CBC-HMAC + GCM variants from RFC 7518 §5.1
  - Loads `privkeys` and `privkeys-passwords` from `dc.Parameters`.
  - Iterates keys, `utils.ParsePrivateKey`, attempts `jwe.DecryptMulti`.
- Parameter accessors:
  - `GetPrivateKeys`: `dcparameters["privkeys"]`
  - `getPrivateKeysPasswords`: `dcparameters["privkeys-passwords"]`
  - `NoPossibleKeys`: true if no private keys.
- Metadata helpers:
  - `GetKeyIdsFromPacket`: stub (`nil, nil`)
  - `GetRecipients`: placeholder `["[jwe]"]`
- `addPubKeys(...)`:
  - Parses each pubkey using `utils.ParsePublicKey`.
  - Default alg `RSA_OAEP`.
  - `*ecdsa.PublicKey` -> `ECDH_ES_A256KW`.
  - `*jose.JSONWebKey` may override alg, but only from explicit allowlist; others rejected.

**Dependencies**
- Internal: `config`, `keywrap`, `utils` from `github.com/containers/ocicrypt/...`
- External crypto/JWE: `github.com/go-jose/go-jose/v4`
- Standard lib: `crypto/ecdsa`, `errors`, `fmt`

**Integration Role**
- One keywrap backend among ocicrypt mechanisms, selected via annotation ID.
- Consumes caller-provided key material from config parameter maps; outputs serialized JWE blob stored/transported in image encryption metadata.

**Risks / Edge Cases**
- `WrapKeys` returning `(nil, nil)` for no pubkeys can be easy to mis-handle by callers if they expect non-nil packet.
- Error on parse is flattened to `"jose.ParseEncrypted failed"` (drops underlying cause), reducing debuggability.
- Private key/password arrays must be same length; strict check can fail configs with missing password entries.
- `GetKeyIdsFromPacket` and `GetRecipients` are non-informative stubs, limiting introspection tooling.
- Algorithm handling depends on parsed key type; JWK `Algorithm` field controls behavior and is validated against allowlist.

**Study Notes**
- Compare this JWE wrapper behavior with other keywrap backends in `ocicrypt` for consistent error handling and metadata extraction.
- Trace how `ec.Parameters` / `dc.Parameters` are populated upstream to understand expected key formats and password semantics.
- `DecryptMulti` loop indicates multi-recipient support on decrypt side; first successful key wins.

