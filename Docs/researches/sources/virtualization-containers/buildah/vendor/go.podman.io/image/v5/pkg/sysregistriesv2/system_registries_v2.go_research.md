# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/sysregistriesv2/system_registries_v2.go

Source group: `group-027991-d8181f1618f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/sysregistriesv2/shortnames.go`

- **Purpose**: Implements short-name alias handling for container image references, including lookup, validation, parsing, and user-level alias persistence (`short-name-aliases.conf`).
- **Important symbols/config**:
  - `defaultShortNameMode` default is `types.ShortNameModePermissive` (consumed by config loader in sibling file).
  - `userShortNamesFile` = `containers/short-name-aliases.conf`; stored under `/var/cache/...` for root or `$XDG_CACHE_HOME/...` for rootless users.
  - `ResolveShortNameAlias`, `AddShortNameAlias`, `RemoveShortNameAlias` are main public APIs.
  - `shortNameAliasConf` models TOML `aliases` table; `shortNameAliasCache` stores parsed `reference.Named` values plus `configOrigin`.
  - Empty alias value (`""`) is treated specially as a reset/tombstone (`alias.value == nil`).
- **Dependencies**:
  - TOML encode/decode via `BurntSushi/toml`.
  - Reference parsing/normalization via `go.podman.io/image/v5/docker/reference`.
  - File locking via `go.podman.io/storage/pkg/lockfile`.
  - Rootless/cache path discovery via `rootless` + `homedir`.
  - Multi-error reporting via `internal/multierr`.
- **Integration role**:
  - User-maintained alias file is read first, then falls back to assembled `registries.conf` aliases via `getConfig(ctx)` from `system_registries_v2.go`.
  - Locking (`RLock` for reads, `Lock` for writes) protects alias file consistency across concurrent access.
  - Validation is strict: short-name keys cannot include registry/tag/digest; values must include registry and must not include tag/digest.
- **Risks/edge cases**:
  - If caller violates “name-only” precondition, validation errors are returned.
  - Alias file corruption or malformed entries fail load (with aggregated entry errors).
  - Remove operation errors if alias absent in machine-generated file, even if alias exists elsewhere (intentional UX distinction).
  - Locking is per alias file path; cross-process safety depends on all writers honoring same lock convention.
- **Study notes**:
  - Follow `newShortNameAliasCache` for semantics of alias resets and error aggregation.
  - `parseShortNameValue` final normalization step (`ParseNormalizedNamed`) is important for Docker Hub canonicalization behavior.
  - `configOrigin` propagation is UX-critical for actionable pull error messages.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/sysregistriesv2/system_registries_v2.go`

- **Purpose**: Core parser/validator/cache for `registries.conf` v2 and drop-ins; resolves registry matching, mirror pull order, short-name mode, auth helpers, and alias merging.
- **Important symbols/config**:
  - Data types: `Endpoint`, `Registry`, `PullSource`, `V2RegistriesConf`, internal `parsedConfig`.
  - Mirror policy constants: `MirrorAll`, `MirrorByDigestOnly`, `MirrorByTagOnly`.
  - Auth helper default token: `AuthenticationFileHelper = "containers-auth.json"`.
  - Caching globals: `configCache` keyed by `configWrapper`, protected by `configMutex`; reset via `InvalidateCache`.
  - `TryUpdatingCache`/`getConfig` load and merge main + drop-in configs.
  - `FindRegistry` uses longest-prefix match via `refMatchingPrefix`.
- **Dependencies**:
  - TOML decode (`BurntSushi/toml`), logging (`logrus`).
  - Path/config discovery via `go.podman.io/storage/pkg/configfile`.
  - Domain validation with `reference.DomainRegexp` + delayed regexp wrapper.
  - Rootless UID via `unshare` for user-specific config search paths.
  - Uses alias-cache machinery from `shortnames.go`.
- **Integration role**:
  - Central source of truth for runtime registry behavior used by pull resolution and short-name workflows.
  - `loadConfigFile` validates each file, then `parsedConfig.updateWithConfigurationFrom` merges in deterministic order (sorted prefixes).
  - Registry entries and alias entries are mergeable across drop-ins; later files override for scalar/list fields when present.
  - Exposes high-level APIs used by consumers: `GetRegistries`, `UnqualifiedSearchRegistries`, `GetShortNameMode`, `CredentialHelpers`, `AdditionalLayerStoreAuthHelper`, `FindRegistry`.
- **Risks/edge cases**:
  - Known FIXME behavior around prefix matching: `example.com:5000` may match `example.com` unintentionally.
  - Wildcard prefix handling has split validation paths (some checks in `loadConfigFile`, some in post-processing), raising maintenance risk.
  - V1 config presence is now a hard error (`registries.conf must be in v2 format`).
  - Cache key intentionally ignores some runtime env changes; callers changing env at runtime must call `InvalidateCache`.
  - Duplicate prefixes are silently deduplicated by keeping first encountered after processing, potentially masking config intent.
- **Study notes**:
  - Read `postProcessRegistries()` carefully: it enforces most structural invariants and conflict checks.
  - `PullSourcesFromReference()` encodes mirror-selection semantics for digest/tag pulls and per-mirror restrictions.
  - `parsedConfig.updateWithConfigurationFrom()` defines authoritative merge behavior across layered config files; this is key for debugging surprising overrides.

