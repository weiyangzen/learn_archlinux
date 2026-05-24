# Research: sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/crypto/pkcs11/pkcs11helpers_nocgo.go

Source group: `group-035160-54ff93bc3e06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/crypto/pkcs11/common.go`

- **Purpose:** Defines PKCS#11 YAML data models and parsing helpers for key files/config files, plus default PKCS#11 module search paths across Linux distros.
- **Important symbols/configuration:** `Pkcs11KeyFile`, `Pkcs11KeyFileObject`, `ParsePkcs11Uri`, `ParsePkcs11KeyFile`, `IsPkcs11PrivateKey`, `IsPkcs11PublicKey`, `Pkcs11Config`, `GetDefaultModuleDirectories`, `GetDefaultModuleDirectoriesYaml`, `ParsePkcs11ConfigFile`.
- **Dependencies:** `github.com/stefanberger/go-pkcs11uri` for URI parsing/state; `gopkg.in/yaml.v3` for YAML decode; local `getHostAndOsType()` from `utils.go`.
- **Integration role:** Entry point for turning user-provided YAML into a URI object used by crypto operations; attaches module env vars onto URI (`SetEnvMap`) so later login/encryption code can activate module-specific env.
- **Risks:** `IsPkcs11PrivateKey` and `IsPkcs11PublicKey` are identical (both only validate parseability), so semantic key-type distinction is not enforced here; malformed/empty URI errors only surface at parse time; default module directory assumptions are Linux-specific.
- **Study notes:** Track how `Module.Env` propagates into runtime environment in `publicEncryptOAEP/privateDecryptOAEP`; verify expected YAML shape (`pkcs11.uri`, `module.env`) in callers.

---

### `sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/crypto/pkcs11/pkcs11helpers.go`

- **Purpose:** CGO-enabled PKCS#11 encryption/decryption implementation, including URI-based token login, key lookup, OAEP parameter handling, and multi-recipient JSON blob format.
- **Important symbols/configuration:** `OAEPLabel`, `OAEPSha1Params`, `OAEPSha256Params`; `rsaPublicEncryptOAEP`; `pkcs11UriGetLoginParameters`; `pkcs11UriLogin`; `findObject`; `publicEncryptOAEP`; `privateDecryptOAEP`; `Pkcs11Blob`/`Pkcs11Recipient`; `EncryptMultiple`/`Decrypt`.
- **Dependencies:** `github.com/miekg/pkcs11` for token/session/mechanisms; `go-pkcs11uri` for URI attributes/env map; stdlib crypto (`rsa`, `sha1`, `sha256`), `encoding/json`, `encoding/base64`, `os`, `net/url`.
- **Integration role:** Core runtime path for image-layer key wrapping/unwrapping with PKCS#11 recipients; accepts either software RSA public keys or PKCS#11 key-file objects, serializes recipient ciphertexts into annotation-friendly JSON.
- **Risks:** Global env mutation (with lock) can still affect process-wide behavior; login path assumes `err.(pkcs11.Error)` assertion is safe; URI attribute requirements differ by path (`slot-id` vs `token`); key lookup can fail on duplicates (`too many keys`); OAEP hash compatibility is split across env var + recipient metadata (legacy empty hash defaults to SHA-1 on decrypt).
- **Study notes:** Follow exact compatibility rules: encrypt defaults SHA-256 unless `OCICRYPT_OAEP_HASHALG=sha1`; decrypt defaults empty hash to SHA-1 for backward compatibility. Review error aggregation in `Decrypt` for operational diagnostics.

---

### `sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/crypto/pkcs11/pkcs11helpers_nocgo.go`

- **Purpose:** Non-CGO stub implementation that disables PKCS#11 functionality at build time.
- **Important symbols/configuration:** `EncryptMultiple` and `Decrypt` both return fixed “not supported on this build” errors.
- **Dependencies:** Only `fmt`.
- **Integration role:** Satisfies package API when built with `!cgo`, allowing callers to compile while receiving explicit runtime failure for PKCS#11 operations.
- **Risks:** Feature appears available at compile level but fails at use-time; callers must handle this error path clearly.
- **Study notes:** Build tags (`//go:build !cgo`) are the switch point; compare with CGO file to understand capability gating.

---

### `sources/virtualization-containers/podman/vendor/github.com/containers/ocicrypt/crypto/pkcs11/utils.go`

- **Purpose:** Utility helpers for temporary process environment overrides (with locking) and host/OS architecture mapping used for default module directories.
- **Important symbols/configuration:** `envLock`; `setEnvVars`; `restoreEnv`; `arrayToMap`; `getHostAndOsType`.
- **Dependencies:** `os`, `sync`, `runtime`, `strings`, `fmt`.
- **Integration role:** Called by PKCS#11 crypto paths to inject module-specific env vars safely around token operations; provides Debian-style triplet components (`x86_64-linux-gnu`, etc.) for module path generation.
- **Risks:** Environment is process-global, so correctness depends on strict `setEnvVars`/`restoreEnv` pairing; `restoreEnv` ignores `Setenv/Unsetenv` errors; lock held across whole operation can serialize concurrent PKCS#11 calls.
- **Study notes:** The lock strategy prevents concurrent env mutation via this helper, but not external env changes; verify all call sites use `defer restoreEnv(oldenv)` (they do in helper paths shown).

