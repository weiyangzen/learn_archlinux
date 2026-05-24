# Research: sources/virtualization-containers/containerd/plugins/cri/runtime/plugin_test.go

Source group: `group-028562-4d8bbf8d754d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/plugins/cri/runtime/load_test.go`
- **Purpose**: Unit test for `loadBaseOCISpecs`, validating that a configured base OCI spec file is loaded, cached by filename, and decoded correctly.
- **Important symbols/config**:
  - `TestLoadBaseOCISpec`
  - Constructs `criconfig.Config{Runtimes: map[string]criconfig.Runtime{"runc": {BaseRuntimeSpec: ...}}}`
  - Uses temporary file + JSON-encoded `oci.Spec{Version, Hostname}`.
- **Dependencies**:
  - Stdlib: `os`, `filepath`, `encoding/json`, `testing`
  - Test libs: `testify/assert`, `testify/require`
  - Containerd types: `criconfig`, `oci.Spec`
- **Integration role**: Guards runtime plugin startup behavior indirectly; startup preloads base OCI specs via `loadBaseOCISpecs`, and this test confirms happy-path preload semantics.
- **Risks/edge cases not covered**:
  - Invalid JSON, missing file, permission errors.
  - Duplicate `BaseRuntimeSpec` values across multiple runtimes.
  - Empty `BaseRuntimeSpec` entries.
- **Study notes**:
  - Map key asserted is the **filename path**, not runtime name.
  - Test checks decode fidelity only for selected fields (`Version`, `Hostname`).

### `sources/virtualization-containers/containerd/plugins/cri/runtime/plugin.go`
- **Purpose**: Defines and initializes the CRI runtime service plugin, including config validation, state directory setup, OCI base spec preload, klog level bridging, and legacy config migration.
- **Important symbols/config**:
  - `init()` registers plugin: type `plugins.CRIServicePlugin`, id `"runtime"`, requires `plugins.WarningPlugin`.
  - `initCRIRuntime(ic *plugin.InitContext)`:
    - Sets exported metadata (`CRIVersion`, default platform).
    - Validates `RuntimeConfig` via `criconfig.ValidateRuntimeConfig`; emits warnings through warning service.
    - Computes backward-compatible `RootDir`/`StateDir` under `io.containerd.grpc.v1.cri`.
    - Ensures `stateDir` exists and enforces `0700`.
    - Calls `setGLogLevel()` and `loadBaseOCISpecs`.
    - Returns `*runtime` with cached config + base specs.
  - `runtime` struct + methods:
    - `Config() criconfig.Config`
    - `LoadOCISpec(filename)` returns cached spec or `errdefs.ErrNotFound`.
  - OCI loading helpers:
    - `loadBaseOCISpecs(config)` deduplicates by spec file path.
    - `loadOCISpec(filename)` opens + JSON-decodes `oci.Spec`.
  - Migration:
    - `configMigration(...)` and `migrateConfig(dst, src)` move legacy `grpc.cri` config into `cri.runtime`.
    - Explicit skip lists for fields moved to image/grpc service plugins.
    - CNI migration: `bin_dir` -> `bin_dirs` (if not already set).
    - Runtime migration: `sandbox_mode` -> `sandboxer`.
- **Dependencies**:
  - Containerd plugin framework (`plugin`, `registry`, `plugins`, warning service).
  - CRI config/constants (`criconfig`, `constants`).
  - Logging (`containerd/log`, `k8s.io/klog/v2`), OCI spec type, platform/image-spec metadata.
  - Errors/version (`errdefs`, `version`).
- **Integration role**:
  - Entry point for CRI runtime service lifecycle in containerd plugin system.
  - Bridges old config schema to current plugin split architecture.
  - Prepares shared runtime-level dependencies consumed by runtime/image/podsandbox services.
- **Risks/constraints**:
  - `migrateConfig` uses unchecked type assertions (`v.(string)`, map assertions) and may panic on malformed config types.
  - `LoadOCISpec` serves only preloaded specs; no lazy load fallback (noted by TODO).
  - Global klog flag manipulation can have process-wide side effects.
  - Logged startup config may expose sensitive values depending on config content.
- **Study notes**:
  - Backward-compat dir naming intentionally preserves legacy CRI plugin paths.
  - Config merge policy is mostly “copy if destination key absent,” so destination takes precedence.
  - `configMigration` only runs when `configVersion < version.ConfigVersion`.

### `sources/virtualization-containers/containerd/plugins/cri/runtime/plugin_test.go`
- **Purpose**: Validates legacy CRI config migration behavior from `grpc.cri` to `cri.runtime`.
- **Important symbols/config**:
  - `TestCRIRuntimePluginConfigMigration`
  - Input includes:
    - retained fields (`enable_selinux`, `max_container_log_line_size`)
    - removed/moved fields (`max_concurrent_downloads`, `disable_tcp_service`)
    - nested migration cases (`containerd.runtimes.runc.sandbox_mode`, `cni.bin_dir`)
  - Asserts:
    - expected retained fields copied
    - moved fields excluded
    - `sandbox_mode` renamed to `sandboxer`
    - `bin_dir` converted to `bin_dirs: []string{...}`
- **Dependencies**:
  - `testing`, `context`
  - `testify/assert`, `testify/require`
  - `plugins` for plugin key names
- **Integration role**:
  - Regression safety for `migrateConfig` rules during config-version upgrades.
  - Protects key compatibility guarantees for existing deployments.
- **Risks/coverage gaps**:
  - No tests for malformed type inputs that could panic.
  - No precedence tests where destination already has keys (merge conflict behavior).
  - No tests for skip paths under `containerd` image-related keys.
- **Study notes**:
  - Test calls `configMigration(..., 2, ...)`, implying migration path relevance for older config versions.
  - Verifies migration output at plugin key `cri.runtime` specifically, not only transformed subtrees.

