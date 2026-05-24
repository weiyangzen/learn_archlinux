# Research: sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/crypto/pkcs11/pkcs11helpers_nocgo.go

Source group: `group-037259-5363a82b7504`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/crypto/pkcs11/common.go`

- **Purpose**: Defines YAML-backed PKCS#11 key/config schemas and parsing helpers; bridges string URI/config input into typed PKCS#11 objects used by crypto operations.
- **Important symbols/configuration**:
  - `Pkcs11KeyFile` and `Pkcs11KeyFileObject`: key-file schema plus parsed `*pkcs11uri.Pkcs11URI`.
  - `ParsePkcs11Uri`, `ParsePkcs11KeyFile`: central validation/parsing entrypoints.
  - `Pkcs11Config`: supports `module-directories` and `allowed-module-paths`.
  - `GetDefaultModuleDirectories` / `GetDefaultModuleDirectoriesYaml`: distro/arch-aware module search defaults.
  - `IsPkcs11PrivateKey` and `IsPkcs11PublicKey`: both currently just parse-check wrappers (same behavior).
- **Dependencies**: `go-pkcs11uri` for URI parsing/env storage, `yaml.v3` for file parsing, local `getHostAndOsType`.
- **Integration role**: Upstream callers can detect/parse PKCS#11 key descriptors and config files before invoking encrypt/decrypt helpers in other files.
- **Risks**:
  - Public/private key detection helpers are identical, so they do not semantically distinguish key type.
  - YAML shape in comments (`pkcs11: - uri`) does not match struct (`pkcs11: { uri: ... }`), which can confuse users.
  - Arch-derived default directory may be broad and include non-PKCS#11 libs unless filtered elsewhere.
- **Study notes**: Track where `AllowedModulePaths` is enforced; this file only parses it, not applies policy.

### `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/crypto/pkcs11/pkcs11helpers.go`

- **Purpose**: CGO-enabled PKCS#11 runtime: session/login, key discovery, RSA-OAEP encrypt/decrypt, and multi-recipient JSON envelope handling.
- **Important symbols/configuration**:
  - Build tag `//go:build cgo` gates real implementation.
  - OAEP globals: `OAEPLabel`, `OAEPSha1Params`, `OAEPSha256Params`.
  - `OCICRYPT_OAEP_HASHALG` env var controls encryption hash (`sha256` default, `sha1` compatibility mode).
  - Session/auth flow: `pkcs11UriGetLoginParameters` → `pkcs11UriLogin` → `pkcs11OpenSession` / `pkcs11Logout`.
  - Object lookup: `pkcs11UriGetKeyIdAndLabel`, `findObject` (by `CKA_CLASS`, optional `CKA_LABEL`/`CKA_ID`).
  - Envelope types: `Pkcs11Blob`, `Pkcs11Recipient`; versions fixed at `0`.
  - Public API: `EncryptMultiple(pubKeys []interface{}, data []byte)` and `Decrypt(privKeyObjs, blob)`.
- **Dependencies**: `github.com/miekg/pkcs11` (PKCS#11 API), `go-pkcs11uri`, Go `crypto/rsa` + OAEP hashes, `encoding/json/base64`, local env helpers (`setEnvVars`/`restoreEnv`).
- **Integration role**: Implements the concrete PKCS#11 backend for ocicrypt recipient wrapping/unwrapping, including mixed recipient support (`*rsa.PublicKey` and PKCS#11 URI-backed keys).
- **Risks**:
  - `err.(pkcs11.Error)` type assertion in `pkcs11UriLogin` can panic if `Initialize()` returns non-`pkcs11.Error`.
  - `findObject` errors if multiple keys match; ambiguous token metadata can break decryption.
  - Uses process environment mutation for module-specific vars; safe only via global lock discipline in this package.
  - Error aggregation in `Decrypt` may include URI details in returned errors (potentially sensitive metadata).
  - Mixed SHA1/SHA256 compatibility logic is intentional but can lead to interoperability confusion if env/defaults differ.
- **Study notes**: Confirm expected URI requirements in production (`module`, plus either `slot-id` or `token`, and `id` and/or `object`).

### `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/crypto/pkcs11/pkcs11helpers_nocgo.go`

- **Purpose**: Non-CGO fallback stubs that keep API shape but disable PKCS#11 operations.
- **Important symbols/configuration**:
  - Build tag `//go:build !cgo`.
  - `EncryptMultiple` and `Decrypt` both return `"ocicrypt pkcs11 not supported on this build"`.
- **Dependencies**: only `fmt`.
- **Integration role**: Provides deterministic runtime failure mode on builds without CGO/PKCS#11 support.
- **Risks**:
  - Feature appears available at compile-time API level but fails at runtime; callers must handle these errors explicitly.
- **Study notes**: Check higher layers for capability checks to avoid late failure UX.

### `sources/virtualization-containers/skopeo/vendor/github.com/containers/ocicrypt/crypto/pkcs11/utils.go`

- **Purpose**: Process-wide environment override utilities (with locking) and GOOS/GOARCH normalization for module path generation.
- **Important symbols/configuration**:
  - `envLock`: global mutex guarding env mutation windows.
  - `setEnvVars(env map[string]string)` captures old env and applies overrides.
  - `restoreEnv(oldenv []string)` restores exact prior environment and unlocks.
  - `getHostAndOsType()` maps Linux arches to Debian-style triplet parts (`x86_64-linux-gnu`, etc.).
- **Dependencies**: `os`, `sync`, `runtime`, `strings`.
- **Integration role**: Supports per-key/module env requirements used during PKCS#11 login/encrypt/decrypt, and feeds default module-directory generation in `common.go`.
- **Risks**:
  - Environment is process-global; concurrent non-package env writers can still race semantically.
  - `restoreEnv` ignores `Setenv`/`Unsetenv` errors during restore.
  - Condition `len(envs) >= 0` is always true; harmless but signals minor code-quality issue.
- **Study notes**: Locking contract is strict: every successful `setEnvVars` call must pair with `restoreEnv` (typically via `defer`).

