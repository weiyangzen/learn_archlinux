# Research: sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/helpers/parse_helpers.go

Source group: `group-027648-b9c2990a1c2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/helpers/parse_helpers.go`

**Purpose**
- Parses CLI-style recipient/key/password inputs and builds `encconfig.CryptoConfig` objects for encryption/decryption flows in `ocicrypt`.
- Acts as normalization/glue between raw user input strings and algorithm-specific config constructors.

**Important symbols / configuration paths**
- `processRecipientKeys(recipients []string)`: dispatches `protocol:value` recipients into:
  - PGP IDs (`pgp`)
  - JWE public keys from file (`jwe`)
  - PKCS7 x509 certs from file (`pkcs7`)
  - PKCS11 pubkey or PKCS11 YAML (`pkcs11`)
  - External key provider references (`provider`)
- `processx509Certs(keys []string)`: opportunistically extracts x509 cert files from `keys` list.
- `processPwdString(pwdString string)`: supports password input formats:
  - `file=...`, `pass=...`, `fd=...`, or raw password literal.
- `processPrivateKeyFiles(keyFilesAndPwds []string)`: classifies private material into:
  - GPG secret keyring + passwords
  - generic private keys + passwords
  - PKCS11 YAML private descriptors
  - provider entries (`provider:...`)
- `CreateDecryptCryptoConfig(keys, decRecipients)`: composes decryption config from parsed keys/recipients.
- `CreateCryptoConfig(recipients, keys)`: builds encryption config, optionally attaches decrypt config when keys are present.

**Dependencies**
- Standard lib: `os`, `strings`, `strconv`, `errors`, `fmt`.
- `ocicrypt` GPG client creation (`NewGPGClient`, pubring read).
- `encconfig` constructors/combiners:
  - decrypt: GPG/X509/private key/PKCS11/provider
  - encrypt: GPG/PKCS7/JWE/PKCS11/provider
- `pkcs11config.GetUserPkcs11Config()` and `pkcs11.Pkcs11Config`.
- `encutils` type detection and password-error checks (`IsPublicKey`, `IsCertificate`, `IsPrivateKey`, etc.).

**Integration role**
- Central parser/adapter for command-facing key inputs in vendored Buildah/containers encryption path.
- Ensures mixed key mechanisms can coexist by combining multiple partial configs via `CombineCryptoConfigs`.
- Supports “encrypt + attach decrypt metadata” behavior (`AttachDecryptConfig`) to enable later decryption access.

**Risks / edge cases**
- `strings.Split(..., ":")` in `processPrivateKeyFiles` may mis-handle passwords containing `:` (only `len==2` treated as password).
- `processx509Certs` silently skips missing/non-cert files; can mask user mistakes.
- File descriptor password path reads fixed 64 bytes; longer secrets truncate.
- GPG recipients are ignored if GPG client init fails (`gpgInstalled == false`) without explicit error unless later paths fail.
- Generic error messages (“protocol not recognized”, “not a public key”) may limit diagnostics for malformed input.

**Study notes**
- Pay attention to protocol prefixes and where they differ: recipients use `provider:`, keyfiles use `provider:` too but parsed in a separate branch.
- Decrypt config can be sourced from both `decRecipients` (x509 path) and `keys` (all private material).
- PKCS11 handling distinguishes YAML descriptors vs raw public keys and requires user PKCS11 config before crypto config creation.

