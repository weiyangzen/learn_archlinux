# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lint/global_configurations.go

Source group: `group-034075-d790257257c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lint/base.go`
- **Purpose:** Core lint execution model for certificates and CRLs: interfaces, shared metadata, effective-date gating, and execution pipeline.
- **Important symbols/configuration:** `CertificateLintInterface`, `RevocationListLintInterface`, `Configurable`, `LintMetadata`, `CertificateLint`, `RevocationListLint`, deprecated `Lint`; status flow uses `NA`/`NE`/`Fatal`; `checkEffective()` enforces `[effective, ineffective)`.
- **Dependencies:** `time`, `github.com/zmap/zcrypto/x509`, `github.com/zmap/zlint/v3/util` (`IsServerAuthCert`, `OnOrAfter`), local `Configuration`.
- **Integration role:** Called by registry-run paths; executes `MaybeConfigure -> CheckApplies -> CheckEffective -> Execute`; CABF BR lints are skipped for non-server-auth certs.
- **Risks:** `Lint func() ...` must not return `nil` at runtime (not rechecked here); deprecated `Lint` compatibility layer increases API surface and maintenance burden.
- **Study notes:** Good reference for exact lint lifecycle and semantic difference between `NA` (not applicable) and `NE` (not yet effective / out of effective window).

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lint/configuration.go`
- **Purpose:** TOML-backed lint configuration loading and injection, including per-lint namespace config and recursive global-config resolution.
- **Important symbols/configuration:** `Configuration{tree *toml.Tree}`, `NewConfig*` constructors, `MaybeConfigure`, `Configure`, `deserializeConfigInto`, `resolveHigherScopedReferences`, `stripGlobalsFromExample`, `initializePtr`.
- **Dependencies:** `github.com/pelletier/go-toml`, `reflect`, `io/os/strings/errors/fmt`.
- **Integration role:** Used during lint execution (`MaybeConfigure`) and example-config generation (`stripGlobalsFromExample` path used by registry defaults).
- **Risks:** Heavy reflection can hide type errors until runtime; recursion traverses settable fields only (private/unsettable fields skipped); malformed section types can panic if TOML subtree type assumptions break.
- **Study notes:** Higher-scope config injection is marker-interface driven (`GlobalConfiguration`) and recursive, so embedding config structs inside lint config structs is the key extensibility mechanism.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lint/global_configurations.go`
- **Purpose:** Declares built-in global configuration namespaces and the marker interface for “higher scoped” config blocks.
- **Important symbols/configuration:** Empty structs (`Global`, `RFC5280Config`, `RFC5480Config`, etc.), `GlobalConfiguration` interface with package-private `namespace()`, `defaultGlobals` list.
- **Dependencies:** Internal only (no imports); consumed by configuration/registry code.
- **Integration role:** `defaultGlobals` feeds default config serialization; `namespace()` strings map to TOML sections.
- **Risks:** `defaultGlobals` has duplicate `CABFBaselineRequirementsConfig` and appears to omit `EtsiEsiConfig` despite type definition; this can skew generated example/default configs.
- **Study notes:** Package-private method on a public interface intentionally prevents external accidental implementation.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lint/lint_lookup.go`
- **Purpose:** Lookup/index layer for registered lints (names, sources, by-name, by-source, full list) for certificate and CRL lint types.
- **Important symbols/configuration:** `linterLookup`, `linterLookupImpl`, `CertificateLinterLookup`, `RevocationListLinterLookup`, `register(...)`, `new*Lookup()`.
- **Dependencies:** `sync.RWMutex`, `sort`.
- **Integration role:** Backing store used by registry for registration, filtering, and query operations.
- **Risks:** `register` methods acquire `RLock` but mutate maps/slices (`append`, map assignment, `sort.Strings`), which is incorrect synchronization and a potential data race/concurrency bug.
- **Study notes:** API exposes internal slices/maps directly by reference semantics (no defensive copy), so callers should treat returned slices as read-only.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lint/profile.go`
- **Purpose:** Simple named grouping of lint names (“profiles”) for bulk include behavior.
- **Important symbols/configuration:** `Profile` struct (`Name`, `Description`, `Citation`, `Source`, `LintNames`), global `profiles` map, `RegisterProfile`, `GetProfile`, `AllProfiles`.
- **Dependencies:** None beyond language/runtime.
- **Integration role:** Used by filter options (`AddProfile`) to expand profile into lint include list.
- **Risks:** Global map has no locking; concurrent profile registration/reads can race in multi-goroutine contexts.
- **Study notes:** Profile membership is string-based; no validation at registration time that listed lint names actually exist.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lint/registration.go`
- **Purpose:** Central registry implementation: registration, filtering, serialization, global singleton access, and default-config export.
- **Important symbols/configuration:** `FilterOptions`, `Registry` interface, `registryImpl`, error types (`errNilLint`, `errEmptyName`, `errDuplicateName`), `Filter`, `DefaultConfiguration`, `Register*`, `GlobalRegistry`.
- **Dependencies:** `encoding/json`, `regexp`, `sort`, `strings`, `github.com/pelletier/go-toml`, local lookup/config/profile/base types.
- **Integration role:** Main orchestration layer consumed by callers running ZLint; exposes both deprecated and current APIs (certificate + CRL lint tracks).
- **Risks:** `Sources()` concatenates source lists from both lookups without deduplication; filter precedence is strict and can surprise users; global singleton with panic-on-bad-registration favors fail-fast but can crash embedding apps.
- **Study notes:** Filter order is explicit (`ExcludeSources > IncludeSources > NameFilter > ExcludeNames > IncludeNames`); `NameFilter` is mutually exclusive with include/exclude-name lists and enforced.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lint/result.go`
- **Purpose:** Defines lint result status enum and JSON/string conversions.
- **Important symbols/configuration:** `LintStatus` constants (`NA`, `NE`, `Pass`, `Notice`, `Warn`, `Error`, `Fatal`), `StatusLabelToLintStatus`, `LintResult{Status, Details}`, marshal/unmarshal/string methods.
- **Dependencies:** `encoding/json`, `fmt`, `strings`.
- **Integration role:** Uniform result contract across all lint executions and output formats.
- **Risks:** Unknown status string during JSON unmarshal fails hard; `String()` default returns empty string for invalid enum value, which can propagate ambiguous output if value is corrupted.
- **Study notes:** `Notice` string renders as `"info"` (not `"notice"`), important for downstream parsers/UI mappings.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lint/source.go`
- **Purpose:** Enumerates lint source taxonomies and parsing/sorting helpers.
- **Important symbols/configuration:** `LintSource` constants, `UnmarshalJSON`, `FromString`, `SourceList` (`Len/Swap/Less/FromString`).
- **Dependencies:** `encoding/json`, `fmt`, `strings`.
- **Integration role:** Used in lint metadata, registry filters (`IncludeSources`/`ExcludeSources`), and CLI/config parsing paths.
- **Risks:** `UnmarshalJSON` accepts only a subset of declared constants in switch (e.g., constants like `RFC3279`/`RFC8813` exist but are not accepted there), which can reject otherwise defined source values.
- **Study notes:** `FromString` is case-sensitive and trims whitespace; unknown values become `UnknownLintSource`, with `SourceList.FromString` returning an error on first unknown token.

