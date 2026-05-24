# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/define/types_unsupported.go

Source group: `group-035563-e0bcd995a4ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/define/build.go`
- **Purpose**: Central build-time configuration model for Buildah image builds; defines `CommonBuildOptions`, `BuildOptions`, and `AdditionalBuildContext`.
- **Important symbols/config**:
  - `AdditionalBuildContext` models `--build-context` sources (`IsURL`, `IsImage`, `Value`, `DownloadedCache`).
  - `CommonBuildOptions` holds runtime/container resource and security knobs (cgroups, CPU/mem, DNS, seccomp/apparmor, mounts, secrets, SSH, hooks).
  - `BuildOptions` is the main aggregate for build behavior: pull/cache policy, outputs, logging streams, namespace/network setup, identity/signing, multi-platform, timestamps/reproducibility, compatibility flags, SBOM settings, retry behavior, and parallelism (`Jobs`, `JobSemaphore`).
- **Dependencies**: Strong coupling to container/image stack types (`go.podman.io/image/v5`, `go.podman.io/common/*`, `storage/archive`), crypt config (`ocicrypt`), and concurrency (`semaphore`).
- **Integration role**: This is the contract passed through build pipeline layers (CLI parsing -> build executor -> commit/push/cache/SBOM subsystems).
- **Risks**:
  - Very large option surface increases invalid-combination risk (e.g., `Platforms` vs `OS/Architecture`, `Jobs` vs `JobSemaphore`, deprecated fields still present).
  - Many pointer/optional bools imply tri-state logic; defaults must be handled consistently.
  - Security-sensitive fields (`Secrets`, `SSHSources`, hooks, capabilities) can be misconfigured silently if validation is weak.
- **Study notes**:
  - Track how defaults are populated before use.
  - Map deprecated fields (`BuildOutput`, CNI fields) to current pathways.
  - Review where `CommonBuildOpts` being “required” is enforced.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/define/isolation.go`
- **Purpose**: Defines process isolation modes for `RUN` handling.
- **Important symbols/config**: `Isolation` enum (`Default`, `OCI`, `Chroot`, `OCIRootless`) and `String()` formatter.
- **Dependencies**: Only `fmt`.
- **Integration role**: Consumed by build execution logic to select runtime strategy.
- **Risks**:
  - `IsolationDefault` stringifies to `"oci"`; callers expecting a distinct `"default"` token may misinterpret.
  - Unknown values only surface as formatted error text, not hard failure here.
- **Study notes**: Verify parsing layer maps CLI/user values to this enum explicitly and validates invalid integers.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/define/mount_freebsd.go`
- **Purpose**: FreeBSD-specific mount constants/default bind options.
- **Important symbols/config**: `TypeBind="nullfs"`, `TempDir="/var/tmp"`, `BindOptions=[]string{}`.
- **Dependencies**: None.
- **Integration role**: Selected by build tags; provides platform-specific defaults for mount setup.
- **Risks**: Empty `BindOptions` differs from Linux behavior; code assuming non-empty options may diverge.
- **Study notes**: Compare mount option consumers across OS-specific files for consistent expectations.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/define/mount_linux.go`
- **Purpose**: Linux-specific mount constants/default bind options.
- **Important symbols/config**: `TypeBind="bind"`, `TempDir="/dev/shm"`, `BindOptions=[]string{"bind"}`.
- **Dependencies**: None.
- **Integration role**: Default mount behavior on Linux build targets.
- **Risks**: `/dev/shm` assumption may fail in constrained environments if absent/size-limited.
- **Study notes**: Inspect callers for fallback behavior when `TempDir` is unusable.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/define/mount_unsupported.go`
- **Purpose**: Fallback mount constants for `darwin || windows || netbsd`.
- **Important symbols/config**: `TypeBind="bind"`, `TempDir="/var/tmp"`, `BindOptions=[]string{""}`.
- **Dependencies**: None.
- **Integration role**: Provides minimally defined values where full mount semantics may be unsupported.
- **Risks**: `BindOptions` containing `""` can propagate malformed option lists unless sanitized.
- **Study notes**: Check downstream filtering of empty mount options.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/define/namespace.go`
- **Purpose**: Namespace configuration model and network namespace policy helpers.
- **Important symbols/config**:
  - `NamespaceOption{Name, Host, Path}` with special note for network namespace `Path` semantics.
  - `NamespaceOptions.Find()` returns the **last** matching entry.
  - `NamespaceOptions.AddOrReplace()` replaces latest same-name entry or appends.
  - `NetworkConfigurationPolicy` enum (`Default`, `Disabled`, `Enabled`) + `String()`.
- **Dependencies**: `fmt`.
- **Integration role**: Used to assemble runtime namespace behavior per build/run step.
- **Risks**:
  - Last-write-wins behavior can hide earlier settings; order sensitivity matters.
  - Overloaded `Path` semantics (filesystem path vs network names list) can cause misinterpretation.
- **Study notes**: Audit namespace option construction order in CLI/config merge paths.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/define/pull.go`
- **Purpose**: Defines image pull policy enum and string mapping.
- **Important symbols/config**:
  - `PullPolicy` enum: `PullIfMissing`, `PullAlways`, `PullIfNewer`, `PullNever`.
  - `String()` returns `"missing"|"always"|"ifnewer"|"never"`.
  - `PolicyMap` maps those strings to enum values.
  - Explicit warning: enum values differ from `containers/common` pull policy enum.
- **Dependencies**: `fmt`.
- **Integration role**: Shared policy type for base image/scanner image retrieval decisions.
- **Risks**:
  - Numeric enum incompatibility with external pull policy type is a sharp edge.
  - Any unmapped string requires external validation before lookup.
- **Study notes**: Trace all conversions between Buildah and containers/common policy types.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/define/types.go`
- **Purpose**: Core shared types/constants/utilities for Buildah define package, including version, format constants, security/SBOM/workload types, and remote-context download helpers.
- **Important symbols/config**:
  - Constants: `Package`, `Version`, runtime/manifest format constants, TEE types (`SEV`, `SNP`), default rlimit.
  - `IDMappingOptions`, `Secret` (+ `ResolveValue()` for `env`/`file`), `ConfidentialWorkloadOptions`, `SBOMScanOptions`, `SBOMMergeStrategy`.
  - URL/context utilities: `TempDirForURL`, `parseGitBuildContext`, `cloneToDirectory`, `downloadToDirectory`, `stdinToDirectory`.
- **Dependencies**:
  - OCI/runtime specs, storage archive/chrootarchive/ioutils, `manifest`, `logrus`, `net/http`, `os/exec`.
- **Integration role**:
  - Serves as foundational type layer consumed by build orchestration.
  - Implements build-context acquisition from git/http/stdin used before Dockerfile execution.
- **Risks**:
  - `downloadToDirectory` does a second `http.Get` on untar failure and may treat arbitrary body as Dockerfile; potential confusing behavior on malformed archives.
  - Git context clone uses shell `git` binary and shallow fetch logic; failure modes depend on external tool availability and ref correctness.
  - `Secret.ResolveValue("env")` returns empty bytes when env missing without error; may mask misconfiguration.
  - URL handling includes `github.com/...` shorthand pinned to `master.tar.gz`, which may not match repos using non-master default branches.
- **Study notes**:
  - Validate cleanup guarantees (`os.RemoveAll`) across all error branches.
  - Review security posture of remote context fetching (integrity/verification expectations likely external).
  - Confirm current branch-default behavior for GitHub shorthand in higher-level docs/tests.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/define/types_unix.go`
- **Purpose**: Unix-target (`darwin || linux`) container device type definition.
- **Important symbols/config**:
  - `BuildahDevice` wraps `config.Device` plus `Source` and `Destination` for renaming/bind-mount use cases.
  - `ContainerDevices` type alias to `[]BuildahDevice`.
- **Dependencies**: `opencontainers/cgroups/devices/config`.
- **Integration role**: Device injection model for build/run configuration on supported Unix platforms.
- **Risks**: Device remap semantics (`Source`/`Destination`) require strict validation elsewhere to avoid unintended host device exposure.
- **Study notes**: Check where this alias is parsed and normalized from CLI/device flags.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/define/types_unsupported.go`
- **Purpose**: Non-`linux/darwin` fallback for container device type.
- **Important symbols/config**: `ContainerDevices = []struct{}` (placeholder, effectively unsupported).
- **Dependencies**: None.
- **Integration role**: Keeps cross-platform compilation working while signaling missing feature implementation.
- **Risks**: Feature parity gaps can be silent if callers don’t gate device-related behavior by platform.
- **Study notes**: Verify platform guards in higher layers emit explicit unsupported-feature errors.

