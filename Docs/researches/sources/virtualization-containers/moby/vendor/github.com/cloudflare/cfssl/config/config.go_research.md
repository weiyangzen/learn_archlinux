# Research: sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/config/config.go

Source group: `group-033073-1e55aa15ad9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cloudflare/cfssl/config/config.go`

**Purpose**
- Core CFSSL signing-policy config loader/validator for JSON config files.
- Converts raw JSON fields into operational runtime state (durations, auth providers, remotes, lint registry, regex/whitelists).
- Enforces profile validity for local signing vs remote signing modes.

**Important symbols and configuration**
- `SigningProfile`: primary policy unit; mixes JSON-facing fields (`expiry`, `remote`, `auth_key`, lint exclusions, cert policy OIDs, etc.) and derived runtime fields (`Expiry`, `Provider`, `RemoteServer`, `LintRegistry`, compiled regex, TLS material).
- `populate(cfg *Config)`: central normalization/validation pass.
  - Parses `ExpiryString`/`BackdateString`.
  - Validates `NotBefore`/`NotAfter` ordering.
  - Resolves `remote` / `auth_remote.remote` via `cfg.Remotes`.
  - Resolves auth keys into `auth.Provider` (`Provider`, `PrevProvider`, `RemoteProvider`).
  - Compiles `NameWhitelistString`.
  - Builds `ExtensionWhitelist` from `AllowedExtensions`.
  - Initializes and filters ZLint registry via `LintErrLevel`, `ExcludeLints`, `ExcludeLintSources`.
- `validProfile(isDefault bool)`: profile-level admissibility checks by mode:
  - local default requires nonzero expiry,
  - local non-default requires usable key usages,
  - remote/auth-remote require resolved remote and appropriate auth provider state,
  - `LintErrLevel` must be in `[0,8)`.
- `LoadConfig` / `LoadFile`: entry points; unmarshal, populate default and named profiles, then `Valid()`.
- `OID` + `parseObjectIdentifier`: custom JSON marshal/unmarshal for certificate-policy/extension OIDs.
- `Usages()`, `KeyUsage`, `ExtKeyUsage`: string-to-x509 usage translation.

**Dependencies**
- CFSSL internal:
  - `auth` for HMAC auth providers,
  - `helpers` for certificate/key and CA pool loading + `OneYear`,
  - `errors` wrapper (`cferr`) for typed policy errors,
  - `log` for diagnostics,
  - `ocsp/config` embedded in top-level `Config`.
- Go stdlib: `crypto/x509`, `crypto/tls`, `encoding/json`, `regexp`, `time`, etc.
- ZLint v3:
  - blank import registers lints globally,
  - uses `lint.GlobalRegistry()` and `FilterOptions`.

**Integration role in repository**
- Vendor copy used by Moby’s CFSSL dependency path; acts as authoritative policy gate before any signer (local or remote) is used.
- Bridges static JSON config to signer runtime behavior (auth, remote endpoint, lint enforcement, CA constraints, extension policy).

**Risks / edge cases**
- `parseObjectIdentifier` regex is not anchored; may accept strings with valid prefix plus trailing junk.
- In `populate`, `NotAfter.Before(NotBefore)` returns wrapped error using `err` variable that may be nil at that point (weak error specificity).
- Remote profiles can include local-only fields; only warning (`warnSkippedSettings`), not hard failure, so misconfig may go unnoticed.
- Usage strings are case/wording dependent on map keys; unknown values silently collected and only rejected when all are unknown in non-default local profiles.
- Lint behavior depends on numeric `LintErrLevel`; mis-set values invalidate profile entirely.

**Study notes**
- Read flow in order: `LoadConfig` → `populate` → `Valid`/`validProfile`; this is the config lifecycle.
- Distinguish three modes early when tracing behavior:
  - local (`remote` empty, `auth_remote` empty),
  - remote (`remote` set),
  - authenticated remote (`auth_remote.remote` + `auth_remote.auth_key`).
- For policy debugging, inspect derived fields post-populate (`RemoteServer`, `Provider*`, `Expiry`, `LintRegistry`) rather than raw JSON alone.

