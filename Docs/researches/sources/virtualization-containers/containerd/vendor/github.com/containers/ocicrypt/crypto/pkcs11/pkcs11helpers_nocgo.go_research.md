# Research: sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/crypto/pkcs11/pkcs11helpers_nocgo.go

Source group: `group-028818-d84c39fa4d10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/crypto/pkcs11/common.go`
- **Purpose:** Defines PKCS#11 YAML data models and parsing helpers for key files/config files, plus default module-directory discovery for common Linux layouts.
- **Important symbols/configuration:**
  - `Pkcs11KeyFile` and `Pkcs11KeyFileObject`: key file schema (`pkcs11.uri`) plus optional module env vars (`module.env`) attached to parsed URI.
  - `ParsePkcs11Uri`, `ParsePkcs11KeyFile`: strict parse path that validates URI and transfers env map into URI object.
  - `IsPkcs11PrivateKey` / `IsPkcs11PublicKey`: both currently just “can parse pkcs11 key file”.
  - `Pkcs11Config`: `module-directories` and `allowed-module-paths`.
  - `GetDefaultModuleDirectories` / `GetDefaultModuleDirectoriesYaml`: distro/arch-sensitive search defaults.
- **Dependencies:** `github.com/stefanberger/go-pkcs11uri`, `gopkg.in/yaml.v3`, local `getHostAndOsType()` from `utils.go`.
- **Integration role:** Entry point for loading PKCS#11 key/config material used later by runtime crypto operations (`pkcs11helpers.go`).
- **Risks:**
  - Private/public key detectors are equivalent; semantic mismatch can hide malformed intent.
  - YAML comment shows list-like example while struct expects mapping; doc drift risk.
  - Default module paths are Linux-centric and may miss custom installations.
- **Study notes:** Track how `module.env` is security-governing input because it influences dynamic module behavior at operation time.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/crypto/pkcs11/pkcs11helpers.go`
- **Purpose:** cgo-enabled PKCS#11 RSA-OAEP encryption/decryption implementation, including token login/session handling and multi-recipient blob format.
- **Important symbols/configuration:**
  - Build-gated by `//go:build cgo`.
  - OAEP controls: `OCICRYPT_OAEP_HASHALG` (`sha256` default, optional `sha1` for compatibility/SoftHSM).
  - Session/login path: `pkcs11UriGetLoginParameters` → `pkcs11UriLogin` → `pkcs11OpenSession`.
  - Object lookup: `findObject` using `CKA_CLASS`, optional `CKA_LABEL`, `CKA_ID`.
  - Data format: `Pkcs11Blob{Version, Recipients[]}` and `Pkcs11Recipient{Version, Blob, Hash}` JSON.
  - Main API: `EncryptMultiple(pubKeys, data)` and `Decrypt(privKeyObjs, blob)`.
- **Dependencies:** `github.com/miekg/pkcs11`, `github.com/stefanberger/go-pkcs11uri`, Go crypto stdlib (`rsa`, `sha1`, `sha256`), `encoding/json/base64`, local env helpers (`setEnvVars`/`restoreEnv`).
- **Integration role:** Core runtime for container image key wrapping/unwrapping against HSM/token-backed keys and plain RSA public keys, producing annotation-friendly JSON payloads.
- **Risks:**
  - Uses process environment mutation for module behavior; concurrency and side-effect sensitive (mitigated by global lock in utils, but still process-global).
  - `Initialize` error path assumes type assertion to `pkcs11.Error`; non-matching error types could panic.
  - Token matching uses exact `ti.Label` equality; whitespace/padding conventions in tokens can cause misses.
  - Trial-decrypt accumulates detailed errors/URIs; useful for debugging but may expose sensitive operational details in logs.
  - Legacy hash compatibility (`sha1` empty/default on decrypt) preserves backward compatibility but prolongs weak-hash support.
- **Study notes:** Version fields are fixed at `0`; future format changes need explicit forward/backward handling across both encrypt and decrypt paths.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/crypto/pkcs11/pkcs11helpers_nocgo.go`
- **Purpose:** Non-cgo fallback that keeps API shape but disables PKCS#11 operations.
- **Important symbols/configuration:**
  - Build-gated by `//go:build !cgo`.
  - `EncryptMultiple` and `Decrypt` always return `"ocicrypt pkcs11 not supported on this build"`.
- **Dependencies:** Only `fmt`.
- **Integration role:** Compile-time compatibility shim so callers can build without cgo while receiving deterministic runtime errors.
- **Risks:** Feature appears available at compile/API level but fails at runtime; upstream callers must detect and handle this path explicitly.
- **Study notes:** Useful checkpoint for portability testing; ensure higher layers surface actionable diagnostics when PKCS#11 is requested on !cgo builds.

### `sources/virtualization-containers/containerd/vendor/github.com/containers/ocicrypt/crypto/pkcs11/utils.go`
- **Purpose:** Utility layer for temporary process environment overrides (with locking) and GOOS/GOARCH-to-library-path tuple derivation.
- **Important symbols/configuration:**
  - `envLock` global mutex serializes env modifications.
  - `setEnvVars(env)` snapshots current env, applies overrides, returns snapshot for rollback.
  - `restoreEnv(envs)` restores exact previous environment and unlocks.
  - `getHostAndOsType()` maps Linux arches to Debian-style triplets (`x86_64-linux-gnu`, etc.).
- **Dependencies:** `os`, `runtime`, `strings`, `sync`, `fmt`.
- **Integration role:** Critical support for PKCS#11 module loading where module behavior depends on environment variables; also supports default module directory generation.
- **Risks:**
  - Environment is process-global; lock prevents same-function races but cannot prevent external goroutines reading intermediate env states.
  - `restoreEnv` ignores `Setenv/Unsetenv` errors during rollback.
  - Condition `len(envs) >= 0` is always true; harmless but signals minor code-quality issue.
- **Study notes:** This lock-based env transaction pattern is central to correctness under concurrent encrypt/decrypt operations; worth reviewing alongside any other package touching `os.Environ()`/`Setenv()`.

