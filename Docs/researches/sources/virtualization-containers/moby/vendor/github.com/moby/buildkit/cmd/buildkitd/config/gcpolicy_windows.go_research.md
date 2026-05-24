# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cmd/buildkitd/config/gcpolicy_windows.go

Source group: `group-033554-ac744cbe437a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cmd/buildkitd/config/config.go`

- **Purpose**: Defines the full typed schema for `buildkitd` TOML configuration, including daemon-level settings, worker backends (OCI/containerd), networking, GC, frontend toggles, and cache integrations.
- **Important symbols/configuration**:
  - `Config`: top-level config object; includes deprecated `Debug`/`Trace` plus current `Log.Level`.
  - `Workers.{OCI,Containerd}`: backend-specific runtime, snapshotter, security, GC, network, and parallelism controls.
  - `GCConfig` + `GCPolicy`: structured cache GC knobs (`reservedSpace`, `maxUsedSpace`, `minFreeSpace`, policy filters/durations).
  - `Registries map[string]resolverconfig.RegistryConfig`: per-registry resolver/auth/TLS behavior (shape comes from external package).
  - `GRPCConfig`/`TLSConfig`: listener addresses, debug endpoint, uid/gid overrides, TLS cert/key/CA.
  - `CDIConfig`, `OTELConfig`, `DNSConfig`, `HistoryConfig`, `GatewayFrontendConfig`, `CacheConfig.GHA`.
- **Dependencies**:
  - `ghatypes.CacheConfig` (GitHub Actions cache settings).
  - `resolverconfig.RegistryConfig` (registry resolver config model).
  - Internal dependency on `Duration` and `DiskSpace` types (defined in `gcpolicy.go`) via embedded GC/history/system structs.
- **Integration role**: Acts as the canonical decode target for TOML parsing (`load.go`), then consumed by daemon initialization paths to configure listeners, workers, security posture, cache lifecycle, and frontend exposure.
- **Risks / footguns**:
  - Deprecated fields (`debug`, `trace`, `gckeepstorage`, `keepBytes`) may coexist with newer fields; precedence must be understood by callers.
  - Many pointer booleans (`*bool`) encode tri-state semantics (unset vs false), easy to mishandle.
  - Security-sensitive options (`insecure-entitlements`, `network.host`, `apparmor-profile`, `selinux`) can materially weaken isolation if misconfigured.
  - `map[string]any` runtime options (`stargzSnapshotter`, containerd runtime `options`) are flexible but weakly typed.
- **Study notes**:
  - Track where defaults/validation are applied (not in this file).
  - Verify how legacy fields are migrated/normalized before runtime use.
  - Confirm whether mutually exclusive worker modes are enforced elsewhere.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cmd/buildkitd/config/gcpolicy.go`

- **Purpose**: Implements parsing helpers for duration/disk-space TOML values and generates default BuildKit GC policies/capacity limits.
- **Important symbols/configuration**:
  - `Duration.UnmarshalText`: accepts Go duration strings (e.g. `48h`) or integer seconds.
  - `DiskSpace.UnmarshalText`: accepts byte strings via `go-units` (e.g. `10GB`) or percentages (`"20%"`).
  - `DefaultGCPolicy(cfg, dstat)`: builds a 4-stage default policy chain:
    1. prune reproducible sources above 512MB after 48h,
    2. prune unused >60d with capacity constraints,
    3. cap unshared cache,
    4. `All: true` fallback prune.
  - `DetectDefaultGCCap`: derives reserve/free/max limits from disk stats + platform constants.
  - `DiskSpace.AsBytes`: resolves `%` against disk total, with fallback `defaultCap` when total unknown.
  - `GCConfig.IsUnset`: detects absence of new GC sizing fields.
- **Dependencies**:
  - `github.com/docker/go-units` for human-size parsing.
  - `github.com/moby/buildkit/util/disk` for disk capacity (`DiskStat`).
  - `github.com/pkg/errors` for wrapped/typed errors.
- **Integration role**: Supplies runtime-default GC values when config omits explicit thresholds, bridging user TOML into concrete byte-based policy decisions.
- **Risks / footguns**:
  - `AsBytes` rounding uses `(avail/(1<<30)+1)*1e9`, mixing GiB divisor and decimal GB multiplier; resulting cap is approximate and may overshoot expectation.
  - Empty/quoted inputs silently no-op in unmarshaling; upstream validation is needed to catch unintended blanks.
  - Legacy fallback path (`GCKeepStorage -> GCReservedSpace`) only triggers when new fields are all unset.
  - Percentage values are not range-checked here (e.g. >100) in this snippet.
- **Study notes**:
  - Follow call sites to confirm when `DefaultGCPolicy` is invoked vs custom `gcpolicy` override.
  - Check whether higher layers clamp invalid percentages/durations.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cmd/buildkitd/config/gcpolicy_unix.go`

- **Purpose**: Unix-specific compile-time defaults for GC sizing heuristics.
- **Important symbols/configuration**:
  - `DiskSpaceReservePercentage=10`, `DiskSpaceReserveBytes=10GB`.
  - `DiskSpaceFreePercentage=20`.
  - `DiskSpaceMaxPercentage=80`, `DiskSpaceMaxBytes=100GB`.
- **Dependencies**: Selected by build tag `!windows`; consumed by `DetectDefaultGCCap` in `gcpolicy.go`.
- **Integration role**: Sets baseline storage behavior for Linux/Unix daemons when user does not provide explicit GC space thresholds.
- **Risks / footguns**:
  - Static caps may be suboptimal on very small or very large disks.
  - Semantics rely on `DetectDefaultGCCap` min/max logic; tuning requires understanding both files.
- **Study notes**:
  - Compare effective defaults against production disk profiles before relying on implicit behavior.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cmd/buildkitd/config/gcpolicy_windows.go`

- **Purpose**: Windows-specific GC default constants.
- **Important symbols/configuration**:
  - `DiskSpaceReservePercentage=20` (higher than Unix), comments indicate larger Windows image footprint.
  - `DiskSpaceReserveBytes=10GB`, `DiskSpaceFreePercentage=20`, `DiskSpaceMaxPercentage=80`, `DiskSpaceMaxBytes=100GB`.
- **Dependencies**: Selected by build tag `windows`; used by `DetectDefaultGCCap`.
- **Integration role**: Adjusts implicit reserve behavior for Windows workers while keeping other caps aligned with Unix.
- **Risks / footguns**:
  - Only reserve percentage differs; identical max caps may still be aggressive for Windows-heavy layer sizes.
- **Study notes**:
  - Validate whether mixed-platform builders need explicit per-node GC overrides instead of defaults.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cmd/buildkitd/config/load.go`

- **Purpose**: Provides config loading entry points from reader or file path.
- **Important symbols/configuration**:
  - `Load(io.Reader)`: TOML decode into `Config` using `pelletier/go-toml/v2`.
  - `LoadFile(fp string)`: opens file, returns empty `Config{}` if file is missing, otherwise wraps I/O/decode errors.
- **Dependencies**:
  - `github.com/pelletier/go-toml/v2` decoder.
  - `github.com/pkg/errors` for contextual wrapping.
  - Standard `os`, `io`.
- **Integration role**: Front door for daemon startup config ingestion; intentionally tolerates absent config file as “use defaults.”
- **Risks / footguns**:
  - Missing file is non-fatal and indistinguishable from intentionally empty config unless caller logs this.
  - No validation layer here; syntactically valid but semantically unsafe values pass through.
- **Study notes**:
  - Find where post-load normalization/validation occurs to understand effective runtime behavior.
  - Confirm whether callers pass default path(s) and merge env/CLI overrides afterward.

