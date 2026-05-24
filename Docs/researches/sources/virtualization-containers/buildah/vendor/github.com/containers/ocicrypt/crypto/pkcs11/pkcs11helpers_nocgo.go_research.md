# Research: sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/crypto/pkcs11/pkcs11helpers_nocgo.go

Source group: `group-027647-9e71baff35ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/crypto/pkcs11/common.go`
- **Purpose:** Defines PKCS#11 YAML data models and parsing helpers for key files/config files, plus default module search directories for Linux distributions.
- **Important symbols/configuration:**
- `Pkcs11KeyFile` maps YAML fields `pkcs11.uri` and `module.env`.
- `Pkcs11KeyFileObject` wraps parsed `*pkcs11uri.Pkcs11URI`.
- `ParsePkcs11Uri`, `ParsePkcs11KeyFile` validate and convert YAML/URI; `module.env` is attached via `SetEnvMap`.
- `IsPkcs11PrivateKey` and `IsPkcs11PublicKey` both currently do identical parse-based validation.
- `Pkcs11Config` supports `module-directories` and `allowed-module-paths`.
- `GetDefaultModuleDirectories` includes distro-specific defaults and runtime-derived Debian-style triplet path.
- **Dependencies:** `github.com/stefanberger/go-pkcs11uri`, `gopkg.in/yaml.v3`, internal `getHostAndOsType` from `utils.go`.
- **Integration role:** Entry-point parsing layer used before crypto/session operations; feeds URI+env into helper logic in `pkcs11helpers.go`.
- **Risks:**
- YAML comment example (`pkcs11: - uri`) does not match struct shape (`pkcs11.uri`), which can mislead operators.
- Private/public key detectors are identical, so type distinction is deferred and not enforced here.
- Defaults may miss non-listed module locations in custom environments.
- **Study notes:** Track how `AllowedModulePaths` is enforced elsewhere; this file only parses it.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/crypto/pkcs11/pkcs11helpers.go`
- **Purpose:** cgo-enabled PKCS#11 crypto runtime: login/session handling, object lookup, RSA-OAEP encrypt/decrypt, and multi-recipient JSON blob packing.
- **Important symbols/configuration:**
- Build tag `//go:build cgo` gates real PKCS#11 support.
- OAEP behavior controlled by `OCICRYPT_OAEP_HASHALG` (`sha256` default; optional `sha1` for compatibility/SoftHSM).
- `pkcs11UriGetLoginParameters` requires PIN for private-key ops, extracts module and optional `slot-id`.
- `pkcs11UriLogin` supports explicit `slot-id` or token-label matching across slots.
- `findObject` searches by PKCS#11 class plus optional `CKA_LABEL`/`CKA_ID`.
- `EncryptMultiple` emits `Pkcs11Blob{Version:0, Recipients[]}` JSON with base64 ciphertext and hash metadata.
- `Decrypt` iterates recipients and keys with version checks and aggregated error reporting.
- **Dependencies:** `github.com/miekg/pkcs11`, `github.com/stefanberger/go-pkcs11uri`, Go `crypto/rsa`/`sha1`/`sha256`, `encoding/json`, `encoding/base64`, env helpers from `utils.go`.
- **Integration role:** Core implementation used by ocicrypt PKCS#11 key wrapping/unwrapping paths; consumes parsed key objects from `common.go`.
- **Risks:**
- Type assertion `err.(pkcs11.Error)` after `Initialize()` can panic if error is a different concrete type.
- `findObject` hard-fails when multiple matches exist; operationally sensitive to token key labeling discipline.
- Error accumulation in `Decrypt` may expose URI details/PIN-adjacent context in logs if surfaced.
- SHA-1 fallback remains for compatibility; security posture depends on deployment policy.
- **Study notes:** Follow call sites for `EncryptMultiple`/`Decrypt` to see annotation schema usage and error propagation strategy.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/crypto/pkcs11/pkcs11helpers_nocgo.go`
- **Purpose:** Non-cgo stub implementation that disables PKCS#11 operations cleanly at runtime.
- **Important symbols/configuration:**
- Build tag `//go:build !cgo`.
- `EncryptMultiple` and `Decrypt` always return `ocicrypt pkcs11 not supported on this build`.
- **Dependencies:** Only `fmt`.
- **Integration role:** Preserves API compatibility while making capability explicit on builds without cgo/PKCS#11 dynamic linking.
- **Risks:**
- Feature silently unavailable unless callers surface this error clearly to users.
- Behavior divergence across build environments can surprise downstream integrators.
- **Study notes:** Confirm CI/build matrix covers both cgo and non-cgo variants.

### `sources/virtualization-containers/buildah/vendor/github.com/containers/ocicrypt/crypto/pkcs11/utils.go`
- **Purpose:** Environment variable scoping/restoration helpers and GOOS/GOARCH-to-library-path tuple mapping.
- **Important symbols/configuration:**
- Global `envLock` serializes env mutation.
- `setEnvVars` snapshots `os.Environ()`, sets module-specific env vars, and requires paired `restoreEnv`.
- `restoreEnv` reconciles current vs target env and unlocks mutex.
- `getHostAndOsType` maps Linux arches to Debian-style tuple pieces (`x86_64-linux-gnu`, etc.).
- **Dependencies:** `os`, `runtime`, `strings`, `sync`, `fmt`.
- **Integration role:** Critical support for per-key/module env injection used in encrypt/decrypt flows and default module directory generation.
- **Risks:**
- Process-wide env mutation is inherently global; long critical sections can block concurrent operations.
- If callers forget `restoreEnv`, lock remains held and env remains modified (current helpers rely on `defer` in callers).
- Condition `len(envs) >= 0` is always true; harmless but indicates minor logic smell.
- **Study notes:** This lock-based design is safe for serialized PKCS#11 calls but can be throughput bottleneck under concurrency.

