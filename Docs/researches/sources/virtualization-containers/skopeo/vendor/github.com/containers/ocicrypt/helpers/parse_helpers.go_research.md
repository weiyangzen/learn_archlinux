# Research: sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/helpers/parse_helpers.go

Source group: `group-037260-3c49200b5b42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/helpers/parse_helpers.go`

### Purpose
Parses CLI-style recipient/key/password inputs and builds `ocicrypt` `CryptoConfig` objects for encryption/decryption. It is a translation layer from user-provided strings (`pgp:...`, `jwe:...`, `provider:...`, `file=...`, etc.) into typed crypto config fragments combined by `encconfig`.

### Important symbols / configuration
- `processRecipientKeys(recipients []string)`
  - Dispatches by protocol prefix: `pgp`, `jwe`, `pkcs7`, `pkcs11`, `provider`.
  - Reads referenced files and validates content type (`IsPublicKey`, `IsCertificate`, `IsPkcs11PublicKey`).
- `processx509Certs(keys []string)`
  - Scans key arguments for cert files (using `strings.Split(key, ":")[0]`) and collects valid x509 cert bytes.
- `processPwdString(pwdString string)`
  - Supports password sources: `file=`, `pass=`, `fd=`, or raw string.
- `processPrivateKeyFiles(keyFilesAndPwds []string)`
  - Parses `<keyfile>[:password-spec]` and classifies content as:
    - private keys + passwords
    - GPG secret keyring + passwords
    - PKCS#11 YAML
    - key provider entries (`provider:...`)
- `CreateDecryptCryptoConfig(keys, decRecipients)`
  - Builds decryption config pieces via:
    - `DecryptWithGpgPrivKeys`
    - `DecryptWithX509s`
    - `DecryptWithPrivKeys`
    - `DecryptWithPkcs11Yaml` (with user PKCS#11 config)
    - `DecryptWithKeyProvider`
  - Combines via `CombineCryptoConfigs`.
- `CreateCryptoConfig(recipients, keys)`
  - Optionally includes decrypt config (from `keys`) and encrypt config (from `recipients`), then combines.
  - GPG encryption path depends on `ocicrypt.NewGPGClient("", "")`.

### Dependencies
- Standard libs: `os`, `strings`, `strconv`, `fmt`, `errors`.
- `github.com/containers/ocicrypt` (GPG client)
- `github.com/containers/ocicrypt/config` (`CryptoConfig` creation/combination)
- `github.com/containers/ocicrypt/config/pkcs11config` (user PKCS#11 config lookup)
- `github.com/containers/ocicrypt/crypto/pkcs11` (config type)
- `github.com/containers/ocicrypt/utils` (key/cert type detection, password error detection)

### Integration role
This file is the key input-normalization and config-assembly helper for `skopeo`’s vendored `ocicrypt` flow. It connects user-facing argument formats to backend encryption/decryption engines without doing cryptography itself.

### Risks / edge cases
- Colon-based parsing is simplistic:
  - `strings.Split(..., ":")` can mis-handle values containing additional `:` (e.g., paths/passwords with colons).
- `processPwdString(fd=...)` reads only 64 bytes; long passwords may be truncated.
- `processPwdString(fd=...)` closes the FD via `defer f.Close()`, which may be surprising if caller expects FD reuse.
- `processx509Certs` silently skips missing/non-cert files; may hide user mistakes.
- GPG recipients are effectively ignored if GPG client init fails (`gpgInstalled == false`) rather than surfacing an explicit error.

### Study notes
- Understand expected CLI formats first; most behavior is format-driven.
- Follow the “classify bytes then call `encconfig.*` builder” pattern: parsing and crypto config assembly are cleanly separated.
- If modifying parsing behavior, prioritize compatibility and error clarity since this sits directly on user input.

