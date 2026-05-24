# Research: sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/keywrap/jwe/keywrapper_jwe.go

Source group: `group-027650-487b3791c9da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/keywrap/jwe/keywrapper_jwe.go`

### Purpose
Implements an `ocicrypt` key-wrapper backend for JWE (JSON Web Encryption): it wraps layer encryption metadata (`optsData`) to one or more recipients and unwraps it with private keys during decryption.

### Important symbols and configuration
- `type jweKeyWrapper struct{}`
  - Concrete implementation of `keywrap.KeyWrapper`.
- `GetAnnotationID() string`
  - Returns OCI annotation key: `org.opencontainers.image.enc.keys.jwe`.
- `NewKeyWrapper() keywrap.KeyWrapper`
  - Factory returning this wrapper.
- `WrapKeys(ec *config.EncryptConfig, optsData []byte) ([]byte, error)`
  - Reads recipients from `ec.Parameters["pubkeys"]`.
  - Builds JWE recipients via `addPubKeys`.
  - Encrypts with `jose.NewMultiEncrypter(jose.A256GCM, ...)`.
  - Returns full JWE JSON serialization.
  - Special behavior: no pubkeys => returns `(nil, nil)` (not treated as error).
- `UnwrapKey(dc *config.DecryptConfig, jweString []byte) ([]byte, error)`
  - Parses JWE with allowlists:
    - Key algs: `RSA_OAEP`, `RSA_OAEP_256`, `ECDH_ES_A128KW/A192KW/A256KW`.
    - Content enc: RFC7518 5.1 set (CBC-HS + GCM variants).
  - Uses `dc.Parameters["privkeys"]` and optional `["privkeys-passwords"]`.
  - Iterates keys, parses via `utils.ParsePrivateKey`, tries `jwe.DecryptMulti`.
- `NoPossibleKeys`, `GetPrivateKeys`, `getPrivateKeysPasswords`
  - Parameter access helpers.
- `GetKeyIdsFromPacket`
  - Stub: returns `nil, nil`.
- `GetRecipients`
  - Stub-like constant recipient marker: `["[jwe]"]`.
- `addPubKeys(...)`
  - Parses each public key.
  - Default alg `RSA_OAEP`.
  - ECDSA keys mapped to `ECDH_ES_A256KW`.
  - `jose.JSONWebKey` may override algorithm, but only from explicit allowlist.

### Dependencies
- Internal:
  - `github.com/containers/ocicrypt/config`
  - `github.com/containers/ocicrypt/keywrap`
  - `github.com/containers/ocicrypt/utils` (key parsing)
- External:
  - `github.com/go-jose/go-jose/v4` (JWE construction/parsing/decryption)
- Crypto stdlib:
  - `crypto/ecdsa` (type-switch for algorithm selection)

### Integration role
This file is the JWE implementation plug-in under `ocicrypt/keywrap`. Other parts of the encryption pipeline can select wrapper behavior by annotation ID and invoke common `KeyWrapper` methods without knowing JWE internals.

### Risks / edge cases
- `WrapKeys` returning `(nil, nil)` on no recipients can silently skip JWE wrapping if caller does not validate output.
- `UnwrapKey` parse error drops underlying cause (`errors.New("jose.ParseEncrypted failed")`), reducing diagnosability.
- Password/key count mismatch is hard-fail (good for correctness, may be operationally brittle).
- `GetKeyIdsFromPacket` and `GetRecipients` are placeholders; metadata introspection is minimal.
- Algorithm acceptance is strict for key wrapping (good), but content encryption accepts broad RFC set; policy hardening may be desired in stricter environments.

### Study notes
- Data contract is map-based parameter passing (`pubkeys`, `privkeys`, `privkeys-passwords`), so upstream config construction is critical.
- Algorithm control path is split:
  - Encrypt side: inferred from key type / optional JWK `alg`.
  - Decrypt side: parse-time allowlists + trial decryption per private key.
- Good next inspection points: wrapper registry/selection logic and callers handling `(nil, nil)` from `WrapKeys`.

