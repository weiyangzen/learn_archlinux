# Research: sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/config/constructors.go

Source group: `group-035157-9e66e7ced8f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/config/config.go`

**Purpose**
- Defines the core in-memory config model used by ocicrypt for image encryption/decryption inputs.
- Provides helpers to initialize, merge, and attach encryption/decryption parameter bundles.

**Important symbols / configuration**
- `EncryptConfig`
  - `Parameters map[string][][]byte` for encryption inputs (comment documents expected keys like `gpg-recipients`, `gpg-pubkeyringfile`, `pubkeys`, `x509s`).
  - Embedded `DecryptConfig` field for “add recipient to already-encrypted image” workflows.
- `DecryptConfig`
  - `Parameters map[string][][]byte` for decryption inputs (commented keys include `privkeys`, `x509s`, `gpg-privatekeys`).
- `CryptoConfig`
  - Wrapper with pointers: `EncryptConfig *EncryptConfig`, `DecryptConfig *DecryptConfig`.
- Constructors/helpers:
  - `InitDecryption(...)`
  - `InitEncryption(parameters, dcparameters ...)`
  - `CombineCryptoConfigs([]CryptoConfig)` merges maps across bundles.
  - `(*EncryptConfig).AttachDecryptConfig(dc *DecryptConfig)` merges decrypt params into `EncryptConfig.DecryptConfig`.
  - `addToMap(orig, add map[string][][]byte)` append-merge per key.

**Dependencies**
- No external imports; pure data-structure and merge logic.

**Integration role**
- Foundational config layer consumed by higher-level constructor helpers and crypto execution paths.
- Standardizes key-value payload shape (`map[string][][]byte`) across diverse key schemes (GPG/JWE/X509/PKCS11/keyprovider).

**Risks / edge cases**
- Key names are stringly-typed; typo/mismatch risks are not compile-time detectable.
- `addToMap` appends slices without deduplication or validation; duplicate entries may accumulate.
- No nil-map guard inside `addToMap`; callers must ensure destination maps are initialized.
- `CombineCryptoConfigs` always returns non-nil `EncryptConfig` and `DecryptConfig` pointers even if inputs are empty, which may affect “is configured?” checks elsewhere.

**Study notes**
- Track where each map key is interpreted to understand end-to-end behavior.
- Verify whether callers rely on pointer nil-ness vs empty maps when deciding encryption/decryption paths.


### FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/config/constructors.go`

**Purpose**
- Provides typed constructor functions that translate user/input material into `CryptoConfig` maps expected by the rest of ocicrypt.
- Encapsulates per-scheme parameter-key conventions.

**Important symbols / configuration**
- Encryption constructors:
  - `EncryptWithJwe(pubKeys)` -> `ep["pubkeys"]`
  - `EncryptWithPkcs7(x509s)` -> `ep["x509s"]`
  - `EncryptWithGpg(gpgRecipients, gpgPubRingFile)` -> `ep["gpg-recipients"]`, `ep["gpg-pubkeyringfile"]`
  - `EncryptWithPkcs11(pkcs11Config, pkcs11Pubkeys, pkcs11Yamls)` -> `ep["pkcs11-yamls"]`, `ep["pkcs11-pubkeys"]`, optional `dc["pkcs11-config"]`
  - `EncryptWithKeyProvider(keyProviders)` parses `name:value` into `ep[name]=value`, else `Enabled`
- Decryption constructors:
  - `DecryptWithKeyProvider(...)` same parse strategy into decrypt map.
  - `DecryptWithPrivKeys(privKeys, privKeysPasswords)` validates equal lengths.
  - `DecryptWithX509s(x509s)` -> `dc["x509s"]`
  - `DecryptWithGpgPrivKeys(gpgPrivKeys, gpgPrivKeysPwds)` -> `gpg-privatekeys`, `gpg-privatekeys-passwords`
  - `DecryptWithPkcs11Yaml(pkcs11Config, pkcs11Yamls)` -> `pkcs11-yamls`, `pkcs11-config`
- All return a `CryptoConfig` with both `EncryptConfig` and `DecryptConfig` pointers populated (often empty map on one side).

**Dependencies**
- Standard: `errors`, `fmt`, `strings`
- External:
  - `github.com/containers/ocicrypt/crypto/pkcs11` (`Pkcs11Config`)
  - `gopkg.in/yaml.v3` for marshaling PKCS11 config into YAML bytes.

**Integration role**
- API surface likely used by CLI/options parsing layers to produce canonical cryptographic config bundles.
- Bridges typed inputs (certs, key files, provider strings) to shared map-based config model in `config.go`.

**Risks / edge cases**
- `DecryptWithPkcs11Yaml` does not nil-check `pkcs11Config`; marshaling nil may produce unintended YAML instead of explicit error.
- `EncryptWithPkcs11` only requires `pkcs11Config` when `pkcs11Yamls` is non-empty; valid but subtle behavior.
- Key provider parsing splits at first `:` only; additional colons remain in value (likely intentional but worth noting).
- Stringly-typed map keys remain a central fragility; no schema validation here.
- Password/key pairing validation exists for `DecryptWithPrivKeys` but not for `DecryptWithGpgPrivKeys` length parity.

**Study notes**
- Compare map keys here against downstream decryptor/encryptor key lookups to confirm exact contract.
- Check how “empty-but-present” configs are treated by callers, since constructors always allocate both config pointers.

