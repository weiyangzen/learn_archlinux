# Research: sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/config/constructors.go

Source group: `group-037256-dc8d2578459c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/config/config.go`

**Purpose**
Defines the core config data model for ocicrypt encryption/decryption inputs and utility builders/mergers for composing `CryptoConfig` objects across multiple key sources.

**Important symbols/configuration**
- `EncryptConfig`
  - `Parameters map[string][][]byte`: encryption-oriented key material/settings.
  - Embedded `DecryptConfig DecryptConfig`: decrypt params attached for rewrapping/add-recipient flows.
- `DecryptConfig`
  - `Parameters map[string][][]byte`: decryption key material/settings.
- `CryptoConfig`
  - Wrapper with pointers: `EncryptConfig *EncryptConfig`, `DecryptConfig *DecryptConfig`.
- Initializers:
  - `InitDecryption(dcparameters)` builds decrypt-only config.
  - `InitEncryption(parameters, dcparameters)` builds encrypt config and optionally attached decrypt params.
- Composition helpers:
  - `CombineCryptoConfigs(ccs []CryptoConfig)` merges all parameter maps by key, concatenating value slices.
  - `(*EncryptConfig).AttachDecryptConfig(dc)` merges decrypt params into `EncryptConfig.DecryptConfig`.
  - `addToMap(orig, add)` internal merge primitive.

**Dependencies**
- No external imports; pure in-package data-structure logic.

**Integration role**
Acts as the canonical interchange shape for higher-level encrypt/decrypt code paths. Other constructors (in `constructors.go`) populate these maps with scheme-specific keys; downstream crypto handlers consume by agreed string keys.

**Risks**
- Stringly-typed map keys (`"pubkeys"`, `"x509s"`, etc.) have no compile-time safety.
- `addToMap` appends slices directly; caller-provided underlying byte slices are not deep-copied.
- `CombineCryptoConfigs` always returns non-nil `EncryptConfig` and `DecryptConfig` pointers, even if empty; callers must not equate non-nil with configured.
- No validation of required key combinations at this layer.

**Study notes**
- Track expected key namespace contract across the package (which key names map to which crypto backend).
- Check consumers for assumptions about empty vs nil maps/pointers.
- Verify whether duplicate entries after merge are acceptable or need deduplication upstream.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/config/constructors.go`

**Purpose**
Provides scheme-specific constructor functions that translate user/input materials (JWE, PKCS7, GPG, PKCS11, keyprovider, private keys) into normalized `CryptoConfig` map entries.

**Important symbols/configuration**
- Encryption constructors:
  - `EncryptWithJwe(pubKeys)` -> `"pubkeys"`.
  - `EncryptWithPkcs7(x509s)` -> `"x509s"`.
  - `EncryptWithGpg(recipients, pubRing)` -> `"gpg-recipients"`, `"gpg-pubkeyringfile"`.
  - `EncryptWithPkcs11(pkcs11Config, pkcs11Pubkeys, pkcs11Yamls)` -> `"pkcs11-pubkeys"` / `"pkcs11-yamls"` and attached decrypt `"pkcs11-config"` YAML.
  - `EncryptWithKeyProvider(keyProviders)` parses `name:value` or `name` (`"Enabled"` fallback).
- Decryption constructors:
  - `DecryptWithKeyProvider(keyProviders)` -> decrypt map entries from same `name:value` parser.
  - `DecryptWithPrivKeys(privKeys, passwords)` -> `"privkeys"`, `"privkeys-passwords"` with length check.
  - `DecryptWithX509s(x509s)` -> `"x509s"`.
  - `DecryptWithGpgPrivKeys(keys, pwds)` -> `"gpg-privatekeys"`, `"gpg-privatekeys-passwords"`.
  - `DecryptWithPkcs11Yaml(pkcs11Config, pkcs11Yamls)` -> `"pkcs11-yamls"`, `"pkcs11-config"`.

**Dependencies**
- Stdlib: `errors`, `fmt`, `strings`.
- External:
  - `github.com/containers/ocicrypt/crypto/pkcs11` (`Pkcs11Config` type).
  - `gopkg.in/yaml.v3` (marshal PKCS11 config).

**Integration role**
This file is the primary adapter from CLI/API inputs into internal config maps used by ocicrypt runtime. It enforces minimal shape checks (e.g., private-key/password cardinality) and serializes PKCS11 config for downstream consumers expecting YAML bytes.

**Risks**
- `DecryptWithGpgPrivKeys` lacks key/password length parity validation (unlike `DecryptWithPrivKeys`).
- `DecryptWithPkcs11Yaml` does not nil-check `pkcs11Config` before marshal; behavior depends on YAML marshaler and downstream requirements.
- Keyprovider parsing uses first `:` only; malformed provider strings may silently become unexpected keys/values.
- Repeated constructor pattern returns both `EncryptConfig` and `DecryptConfig` pointers; easy for callers to misuse “empty encrypt map” as meaningful config.
- String key contract remains implicit and fragile across package boundaries.

**Study notes**
- Cross-check where each map key is consumed to confirm required/optional fields.
- Verify PKCS11 decrypt/encrypt flows require both `"pkcs11-yamls"` and `"pkcs11-config"` consistently.
- Consider centralizing key constants and shared validation to reduce drift between constructors.

