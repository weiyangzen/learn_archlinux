# Research: sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/config/constructors.go

Source group: `group-028816-57457e852026`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/config/config.go`

- **Purpose**
  - Defines the core in-memory config model for ocicrypt encryption/decryption inputs.
  - Provides helpers to initialize, merge, and attach crypto parameter bundles.

- **Important symbols / configuration**
  - `EncryptConfig`: `Parameters map[string][][]byte` for encryption inputs (`gpg-recipients`, `gpg-pubkeyringfile`, `pubkeys`, `x509s`), plus embedded `DecryptConfig` for “re-encrypt/add-recipient” flows.
  - `DecryptConfig`: `Parameters map[string][][]byte` for decryption inputs (`privkeys`, `x509s`, `gpg-privatekeys`).
  - `CryptoConfig`: wrapper with optional `*EncryptConfig` and `*DecryptConfig`.
  - `InitDecryption`, `InitEncryption`: constructors from raw parameter maps.
  - `CombineCryptoConfigs`: merges many `CryptoConfig`s into one by key-wise concatenation.
  - `AttachDecryptConfig`: merges decrypt params into an `EncryptConfig`’s embedded decrypt section.
  - `addToMap`: internal merge primitive (`append` by key).

- **Dependencies**
  - No external imports; pure data-structure utility layer.

- **Integration role**
  - Acts as the normalization/join layer between CLI/runtime key-material collection and lower crypto handlers.
  - Enables combining multiple key sources/providers into one execution config.

- **Risks / edge cases**
  - **Stringly-typed keys**: no constants or schema validation; typos silently create unused entries.
  - **Aliasing/mutation risk**: maps/slices are merged by reference+append, not deep-copied.
  - `CombineCryptoConfigs` always returns non-nil `EncryptConfig`/`DecryptConfig`, even when effectively empty; callers must not treat non-nil as “has data”.
  - `AttachDecryptConfig` assumes `ec` non-nil; nil receiver would panic.

- **Study notes**
  - Track expected parameter-key vocabulary across the codebase; behavior depends entirely on these map keys.
  - If extending formats/providers, this file is the central place where merge semantics are defined.

---

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/config/constructors.go`

- **Purpose**
  - Provides format/provider-specific `CryptoConfig` constructors for common encryption/decryption scenarios (JWE, PKCS7, GPG, PKCS11, keyprovider).

- **Important symbols / configuration**
  - Encryption constructors:
    - `EncryptWithJwe` → `pubkeys`
    - `EncryptWithPkcs7` → `x509s`
    - `EncryptWithGpg` → `gpg-recipients`, `gpg-pubkeyringfile`
    - `EncryptWithPkcs11` → `pkcs11-yamls`, `pkcs11-pubkeys`; may also inject decrypt-side `pkcs11-config`
    - `EncryptWithKeyProvider` → dynamic map keys from `name[:value]` parsing
  - Decryption constructors:
    - `DecryptWithKeyProvider` (same `name[:value]` parsing into decrypt map)
    - `DecryptWithPrivKeys` → validates equal lengths for `privkeys` and `privkeys-passwords`
    - `DecryptWithX509s` → `x509s`
    - `DecryptWithGpgPrivKeys` → `gpg-privatekeys`, `gpg-privatekeys-passwords`
    - `DecryptWithPkcs11Yaml` → `pkcs11-yamls`, `pkcs11-config` (YAML-marshaled runtime config)

- **Dependencies**
  - Standard lib: `errors`, `fmt`, `strings`
  - External:
    - `github.com/containers/ocicrypt/crypto/pkcs11` for `Pkcs11Config`
    - `gopkg.in/yaml.v3` for marshaling PKCS11 config into bytes

- **Integration role**
  - Converts user/runtime key material into the shared map-based schema expected by ocicrypt internals.
  - Encapsulates provider-specific encoding conventions so upper layers can call a typed constructor.

- **Risks / edge cases**
  - Key-provider parsing uses first `:` with no escaping/quoting rules; values containing `:` may be ambiguous.
  - No whitespace normalization or duplicate-key conflict policy beyond append.
  - `DecryptWithGpgPrivKeys` does not enforce key/password length parity (unlike `DecryptWithPrivKeys`).
  - PKCS11 constructors rely on YAML serialization success and config validity; malformed configs fail late here.
  - Constructors return both encrypt and decrypt pointers; consumers must use the correct side intentionally.

- **Study notes**
  - Map-key contract is the real API boundary; verify downstream consumers for each key name before refactors.
  - PKCS11 flow is the richest path (cross-feeding decrypt config during encrypt); worth tracing end-to-end first when learning this package.

