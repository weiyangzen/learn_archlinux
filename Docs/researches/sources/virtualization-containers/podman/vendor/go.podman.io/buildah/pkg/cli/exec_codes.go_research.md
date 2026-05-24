# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/cli/exec_codes.go

Source group: `group-035584-68ba8c8f63fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/cli/build.go`

- **Purpose**: Converts parsed CLI flag structs (`BuildOptions` wrapper around `LayerResults`, `BudResults`, etc.) plus raw args into `define.BuildOptions` used by Buildah’s build pipeline. Also resolves defaults, validates incompatible flags, and prepares temporary resources cleanup list.
- **Important symbols/configuration**:
  - `GenBuildOptions(...)` is the core translator/validator.
  - `MaxPullPushRetries`, `PullPushRetryDelay` define default retry behavior constants.
  - `readBuildArgFile`, `readBuildArg` parse `--build-arg-file` / `--build-arg` and support env lookup semantics.
  - `getContainerfiles` normalizes `-` to `/dev/stdin`.
  - Environment-sensitive defaults and flag-derived behavior: `--layers`, `--pull`, `--timestamp`, `--source-date-epoch`, `--cache-ttl`, `--sbom*`, `--cw`, `--network`, `--isolation`.
- **Dependencies**:
  - Buildah internal types/parsers: `define`, `parse`, `util`, `output`.
  - Registry/auth/image refs: `auth`, `reference`, `types`.
  - CLI/runtime wiring: `cobra`, `logrus`, OCI specs namespace constants.
- **Integration role**:
  - Sits at CLI boundary: takes user-facing flags and produces engine-ready `define.BuildOptions`.
  - Handles side effects needed before engine call: URL context download temp dirs, authfile temp mirroring, symlink resolution, output stream redirection, ignore file parsing.
- **Risks / sharp edges**:
  - Validation coupling is dense; new flags can easily miss compatibility checks.
  - `--cache-from` parse error message formats `iopts.CacheTo` (likely typo), which can mislead debugging.
  - `--sbom-image-output` appears twice in one changed-flag condition (harmless but noisy).
  - `readBuildArgFile` uses `strings.SplitSeq`; this ties compilation/runtime to Go version supporting it.
  - Quieting output when `--output` targets stdout is implicit; can surprise callers expecting progress logs.
- **Study notes**:
  - Read this after `pkg/cli/common.go` to map each `iopts` field to flag definitions.
  - For behavior changes, test matrix should include conflicting flag combinations (`network=none`+DNS flags, `rm/force-rm` with cache/layers, `cache-ttl=0s`, `stage-labels` without `save-stages`).

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/cli/common.go`

- **Purpose**: Defines shared CLI flag result structs and builders for Buildah-related commands (`build`, `from`), plus helper defaults, aliasing, env expansion, and crypto/image-format conversion helpers.
- **Important symbols/configuration**:
  - Result structs: `LayerResults`, `UserNSResults`, `NameSpaceResults`, `BudResults`, `FromAndBudResults`.
  - Flag set constructors: `GetUserNSFlags`, `GetNameSpaceFlags`, `GetLayerFlags`, `GetBudFlags`, `GetFromAndBudFlags`.
  - Completion maps: `Get*Completions` functions for shell completion behavior.
  - Defaults from env/config:
    - `UseLayers()` via `BUILDAH_LAYERS`.
    - `DefaultFormat()` via `BUILDAH_FORMAT`.
    - `DefaultIsolation()` via `BUILDAH_ISOLATION` and `unshare.IsRootless()`.
    - `SourceDateEpoch` default via `internal.SourceDateEpochName`.
  - Helpers: `AliasFlags`, `VerifyFlagsArgsOrder`, `LookupEnvVarReferences`, `DecryptConfig`, `EncryptConfig`, `GetFormat`.
- **Dependencies**:
  - Flag parsing/completion: `pflag`, buildah/common completion packages.
  - Runtime/build config: `go.podman.io/common/pkg/config`, `parse`.
  - Crypto config for image encryption/decryption: `ocicrypt` config/helpers.
  - OCI namespace constants and rootless detection (`specs-go`, `unshare`).
- **Integration role**:
  - Canonical source of CLI schema and defaults reused by vendoring consumers (including Podman paths that use Buildah CLI helpers).
  - Provides data contract consumed later by `GenBuildOptions` (in `build.go`) and similar translators.
- **Risks / sharp edges**:
  - Backward-compat aliases in `AliasFlags` can hide deprecated usage and complicate telemetry/migration.
  - Many hidden/deprecated flags remain registered (`loglevel`, `pull-always`, etc.); maintenance burden and behavior drift risk.
  - `LookupEnvVarReferences` wildcard/prefix expansion may include large env sets unexpectedly if users pass `*` or broad prefixes.
  - `GetFormat` is strict; unknown values hard-fail.
- **Study notes**:
  - Treat this as the authoritative flag inventory.
  - When adding/removing flags, update both flag registration and matching completion map to avoid UX regressions.
  - Cross-check defaults coming from `config.Default()` versus env overrides for precedence correctness.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pkg/cli/exec_codes.go`

- **Purpose**: Centralizes exec-related exit code constants for runtime invocation outcomes.
- **Important symbols/configuration**:
  - `ExecErrorCodeGeneric = 125`
  - `ExecErrorCodeCannotInvoke = 126`
  - `ExecErrorCodeNotFound = 127`
- **Dependencies**: None (constant-only file).
- **Integration role**:
  - Shared semantic contract for commands implementing exec-like behavior, aligning user-visible exit statuses with container runtime conventions.
- **Risks / sharp edges**:
  - If different command paths bypass these constants, exit-code consistency can drift.
- **Study notes**:
  - Verify callers map runtime/process errors to these constants consistently, especially across podman/buildah wrappers and remote execution paths.

