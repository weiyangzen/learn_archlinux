# Research: sources/virtualization-containers/podman/pkg/domain/infra/abi/containers_runlabel_test.go

Source group: `group-034705-8daa6e8a20af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/apply.go`
- **Purpose & integration:** Implements `ContainerEngine.KubeApply` for posting supported Kubernetes objects (`Service`, `PersistentVolumeClaim`, `Pod`) directly to a cluster API server from YAML input.
- **Key symbols/config/deps:** `splitMultiDocYAML`, `sortKubeKinds`, `getClusterInfo`, `setUpClusterClient`, `createObject`; uses `entities.ApplyOptions` (`Namespace`, `Kubeconfig`, `CACertFile`), `net/http`, `crypto/tls/x509`, `sigs.k8s.io/yaml`.
- **Risks:** Heavy reliance on first kubeconfig entries (`Clusters[0]`, `AuthInfos[0]`) without length checks; `"insecure"` string sentinel in `CACertFile` toggles TLS verification off; no context propagation into HTTP requests; unsupported kinds fail whole apply.
- **Study notes:** Compare behavior with `play.go`/`generate.go` helpers (shared YAML split/sort). Validate kubeconfig shape assumptions and error UX for partial multi-doc failure.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/archive.go`
- **Purpose & integration:** Thin ABI wrappers for archive copy operations into/out of containers.
- **Key symbols/config/deps:** `ContainerCopyFromArchive`, `ContainerCopyToArchive`; resolves container via `Libpod.LookupContainer`; delegates to libpod copy methods; uses `entities.CopyOptions` fields (`Chown`, `NoOverwriteDirNonDir`, `Rename`).
- **Risks:** No extra validation or retries at ABI layer; behavior entirely depends on libpod implementation.
- **Study notes:** Useful reference for minimal “lookup + delegate” ABI pattern.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/artifact.go`
- **Purpose & integration:** Full artifact lifecycle ABI for inspect/list/pull/push/add/remove/extract operations via Podman artifact store.
- **Key symbols/config/deps:** `ArtifactInspect/List/Pull/Rm/Push/Add/Extract/ExtractTarStream`; `libartifact` refs (`NewArtifactReference`, `NewArtifactStorageReference`), `libimage.CopyOptions`, `types.AddOptions`/`ExtractOptions`; retry-delay parsing, auth/signing options plumbing.
- **Risks:** Many option mappings are manual and verbose (easy drift); `ArtifactRm` mixes `--all` and explicit artifacts semantics; replace logic in `ArtifactAdd` logs removal failure at debug level, which can mask setup issues.
- **Study notes:** Good file for understanding artifact-vs-image option parity and digest-centric reporting patterns.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/auto-update.go`
- **Purpose & integration:** ABI passthrough for auto-update execution.
- **Key symbols/config/deps:** `ContainerEngine.AutoUpdate` directly calls `autoupdate.AutoUpdate(ctx, ic.Libpod, options)`.
- **Risks:** No ABI-side filtering/guardrails; all policy enforcement is downstream.
- **Study notes:** Baseline for command families intentionally implemented outside ABI.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/config.go`
- **Purpose & integration:** Helper to decode image commit override config JSON.
- **Key symbols/config/deps:** `DecodeOverrideConfig(reader)` decodes into `manifest.Schema2Config`, suppressing `io.EOF`.
- **Risks:** Accepts partial/empty input quietly; caller must decide whether empty config is valid.
- **Study notes:** Used by `ContainerCommit` in `containers.go`.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/config_test.go`
- **Purpose & integration:** Unit tests for `DecodeOverrideConfig`.
- **Key symbols/config/deps:** Validates nil reader, empty object, field decode (`User`), and malformed JSON error; uses `testify/assert`.
- **Risks:** Focused scope; does not test unknown fields or nested config structures.
- **Study notes:** Confirms intended “EOF is non-fatal” behavior contract.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/containers.go`
- **Purpose & integration:** Core container ABI implementation (lookup/filter selection, lifecycle ops, exec/attach, run/create/commit/export, checkpoint/restore, logs/stats, mount/unmount, clone/update, etc.).
- **Key symbols/config/deps:** `getContainers` selector pipeline, `containerStopImpl` shared stop logic, `ContainerRun`, `ContainerStart`, `ContainerRm`, `ContainerExec*`, `ContainerRestore`; deep dependencies on `libpod`, `specgen/generate`, `terminal`, `parallelctr`, checkpoint/CRIU, filters, rootless/unshare.
- **Risks:** High complexity and broad side effects; concurrent map handling in removal path is subtle; many race-tolerant branches (removed containers, state changes) can hide intermittent failures; platform-dependent FD checks (`processFileDescriptorsPath`) affect exec options.
- **Study notes:** Central file for command semantics; trace call graph from CLI entities to libpod actions and error normalization patterns (`define.Err*`, idempotency behavior, `--all` special-casing).

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/containers_freebsd.go`
- **Purpose & integration:** FreeBSD-specific FD directory path constant for exec preserve-FD validation.
- **Key symbols/config/deps:** `processFileDescriptorsPath = "/dev/fd"`.
- **Risks:** Behavior divergence from Linux `/proc/self/fd`; assumes stable FreeBSD fd layout.
- **Study notes:** Paired with `containers_linux.go` via build tags.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/containers_linux.go`
- **Purpose & integration:** Linux-specific FD directory path constant.
- **Key symbols/config/deps:** `processFileDescriptorsPath = "/proc/self/fd"`.
- **Risks:** None beyond procfs availability assumptions.
- **Study notes:** Used by `checkExecPreserveFDs`.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/containers_runlabel.go`
- **Purpose & integration:** Implements `podman container runlabel`: pull image, resolve runlabel, template/expand command, optionally execute with stdio.
- **Key symbols/config/deps:** `ContainerRunlabel`, `generateRunlabelCommand`, `generateCommand`, `replaceName`, `replaceImage`, `substituteCommand`; deps on `libimage`, `config.PullPolicy*`, `shlex`, env parsing (`envLib.ParseSlice`), and `utils.ExecCmdWithStdStreams`.
- **Risks:** Command string expansion is security-sensitive; placeholder replacement rules are permissive and string-based; `--replace` depends on parsing `--name` in generated args.
- **Study notes:** Good target for testing command templating edge cases and environment interpolation behavior.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/containers_runlabel_test.go`
- **Purpose & integration:** Unit tests for token substitution helpers.
- **Key symbols/config/deps:** `TestReplaceName`, `TestReplaceImage`.
- **Risks:** Does not cover `generateRunlabelCommand`/`substituteCommand` path resolution or shlex parse failures.
- **Study notes:** Confirms exact replacement semantics for `NAME`/`IMAGE` variants.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/containers_stat.go`
- **Purpose & integration:** ABI wrapper for path stat inside container filesystem.
- **Key symbols/config/deps:** `ContainerStat`; calls `container.Stat(ctx, containerPath)` and wraps into `entities.ContainerStatReport`.
- **Risks:** Returns `(nil, err)` if info is nil; callers must handle nil report robustly.
- **Study notes:** Another lookup-delegate pattern with minimal transformation.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/events.go`
- **Purpose & integration:** Exposes event stream/read API through ABI.
- **Key symbols/config/deps:** `Events` maps `entities.EventsOptions` into `events.ReadOptions`, then calls `ic.Libpod.Events`.
- **Risks:** Backpressure/cancellation behavior entirely downstream; ABI does no validation.
- **Study notes:** Simple field-plumbing example.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/farm.go`
- **Purpose & integration:** Provides local “farm node” identity/capability info for build-farm workflows.
- **Key symbols/config/deps:** `FarmNodeName`, `FarmNodeDriver`, `fetchInfo`, `FarmNodeInspect`; uses `buildah/parse.DefaultPlatform`, `libimage/platform.Normalize`, `emulation.Registered`.
- **Risks:** Platform parsing assumes `os/arch[/variant]` shape; caching via `ir.platforms.Do` means values are snapshot-like.
- **Study notes:** Shows how Podman exposes native vs emulated platform support for scheduling decisions.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/generate.go`
- **Purpose & integration:** Implements generation commands: systemd units, spec JSON, kube YAML from containers/pods/volumes.
- **Key symbols/config/deps:** `GenerateSystemd`, `GenerateSpec`, `GenerateKube`, helpers `getKubePods`, `getKubePVCs`, `generateKubeOutput`; depends on `libpod` kube generators and `specgen/generate`.
- **Risks:** Kind detection by error-string matching in lookups (`"no such ..."`) is brittle; output order and warnings are important for downstream apply behavior.
- **Study notes:** Closely related to `play.go`/`apply.go`; compare supported K8s kinds and conversion fidelity.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/healthcheck.go`
- **Purpose & integration:** Runs container healthcheck and returns summarized status.
- **Key symbols/config/deps:** `HealthCheckRun` -> `Libpod.HealthCheck`, wraps status into `define.HealthCheckResults`.
- **Risks:** Returns only status string, not probe logs/details.
- **Study notes:** Minimal API surface for healthcheck trigger.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/images.go`
- **Purpose & integration:** Main image ABI: exists/prune/history/mount/pull/push/tag/load/save/import/search/build/tree/remove/sign/scp transfer.
- **Key symbols/config/deps:** Extensive use of `libimage` runtime/options; `removeErrorsToExitCode`; push fallback to manifest push; SCP transfer helpers (`Transfer`, `transferRootless`, `transferRootful`, `execTransferPodman`).
- **Risks:** Large manual option wiring (compression/signing/TLS/retry) is drift-prone; rootless/rootful transfer paths invoke external commands and credential switching (high operational risk); prune loop convergence logic is subtle.
- **Study notes:** Critical reference for image CLI semantics and exit-code mapping compatibility with Docker/Podman docs.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/images_list.go`
- **Purpose & integration:** Implements image listing and summary conversion.
- **Key symbols/config/deps:** `List` builds `libimage.ListImagesOptions`, enforces non-intermediate default, maps `libimage.Image` to `entities.ImageSummary`, optional extended attributes.
- **Risks:** Multiple per-image calls (`Labels`, `Containers`, `Size`) increase failure points and cost; partial removal races handled by skipping `image unknown`.
- **Study notes:** Good place to inspect output-field provenance and performance hotspots for large image stores.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/images_test.go`
- **Purpose & integration:** Sanity test for history layer conversion helper.
- **Key symbols/config/deps:** `TestToDomainHistoryLayer`.
- **Risks:** Very narrow coverage.
- **Study notes:** Verifies nil-safe conversion intent for history timestamps indirectly.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/manifest.go`
- **Purpose & integration:** Manifest list/index lifecycle: create/exists/inspect/add/annotate/add-artifact/remove/push/clear.
- **Key symbols/config/deps:** `ManifestCreate`, `ManifestInspect` + `remoteManifestInspect`, `ManifestAdd`, `ManifestAnnotate`, `ManifestAddArtifact`, `ManifestPush`, `digestFromDigestOrManifestListMember`; deps on `libimage`, image transports, manifest parsing, shortnames resolution.
- **Risks:** Local-vs-remote inspect behavior is nuanced; annotation merge semantics (`mergeAnnotations`) can surprise users; image/member digest resolution accepts multiple input styles, increasing ambiguity.
- **Study notes:** Key file for multi-arch and artifact-index behavior; compare push flags with `images.go` push path.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/network.go`
- **Purpose & integration:** Network ABI for list/inspect/create/remove/connect/disconnect/reload/prune/update/exists and helper status aggregation.
- **Key symbols/config/deps:** `NetworkList` with special dangling filter handling, `NetworkRm` force-removal logic (containers/pods), `createDanglingFilterFunc`, `GetContainerNetStatuses`; deps on libnetwork types/util and libpod events.
- **Risks:** `NetworkRm` iterates all containers per target network (costly, race-prone); force removal has broad destructive scope; dangling semantics are custom and depend on container network status consistency.
- **Study notes:** Understand custom filter function behavior before changing prune/list semantics.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/play.go`
- **Purpose & integration:** Implements `play kube` and `play kube down`: parse/sort multi-doc YAML, create Podman pods/containers/volumes/secrets from K8s objects, optional service container + sd-notify orchestration.
- **Key symbols/config/deps:** `PlayKube`, `playKubePod/Deployment/DaemonSet/Job`, `playKubePVC`, `playKubeSecret`, YAML helpers (`splitMultiDocYAML`, `getKubeKind`, `sortKubeKinds`), image build/pull helpers, `openPathSafely`; heavy deps on `kube.ToSpecGen`, `generate`, libpod, secrets, SELinux, notifyproxy.
- **Risks:** Very high complexity and branching; partial-failure cleanup is best-effort; many annotation-driven behaviors (userns, volumes-from, sdnotify, automount) can create surprising side effects; security-sensitive file extraction/import and symlink-safe writes must remain correct.
- **Study notes:** This is the highest-value file for end-to-end kube compatibility in local Podman. Trace lifecycle from doc parse to report aggregation and teardown.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/play_linux.go`
- **Purpose & integration:** Linux implementation of secure symlink-aware file open helper for configmap/secret volume writes.
- **Key symbols/config/deps:** `openSymlinkPath` using `pathrs-lite` (`OpenatInRoot`, `Reopen`).
- **Risks:** Security-critical path traversal defense; regressions can permit root escape writes.
- **Study notes:** Must be reviewed with `play_utils.go` openat flow.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/play_test.go`
- **Purpose & integration:** Tests YAML/configmap parsing helpers in play kube path.
- **Key symbols/config/deps:** `TestReadConfigMapFromFile`, `TestGetKubeKind`, `TestSplitMultiDocYAML`.
- **Risks:** Does not cover full `PlayKube` orchestration or annotation behaviors.
- **Study notes:** Captures expected errors and list-expansion semantics for helper layer.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/play_unsupported.go`
- **Purpose & integration:** FreeBSD fallback for symlink-safe open helper.
- **Key symbols/config/deps:** `openSymlinkPath` returns unsupported error.
- **Risks:** Feature gap on FreeBSD for symlink-following create path; callers must handle error.
- **Study notes:** Platform behavior diverges materially from Linux.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/play_utils.go`
- **Purpose & integration:** Utility helpers for play kube annotation parsing and safe file creation.
- **Key symbols/config/deps:** `getSdNotifyMode` (annotation + validation), `openPathSafely` (`openat` with `O_NOFOLLOW`, fallback to `openSymlinkPath`).
- **Risks:** Security-critical path handling; typo in comment indicates historical fragility; strict single-component name rule may reject unexpected keys.
- **Study notes:** Core hardening layer protecting configmap/secret materialization.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/play_utils_test.go`
- **Purpose & integration:** Unit tests for sd-notify annotation lookup/validation.
- **Key symbols/config/deps:** `TestGetSdNotifyMode` using multiple annotation key patterns.
- **Risks:** No tests for `openPathSafely` security behavior.
- **Study notes:** Confirms container-specific annotation override semantics.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/pods.go`
- **Purpose & integration:** Pod ABI lifecycle and inspection surface (exists/start/stop/restart/kill/pause/unpause/rm/prune/clone/top/logs/ps/inspect/create).
- **Key symbols/config/deps:** `getPodsByContext`, `Pod*` methods, `listPodReportFromPod`; relies on libpod pod APIs and pod/container filter generators.
- **Risks:** `getPodsByContext` may return partial pods with first lookup error; many operations accumulate per-container errors but continue, so callers must inspect reports carefully.
- **Study notes:** Mirrors container-file patterns at pod granularity; useful for understanding partial-failure reporting model.

## `sources/virtualization-containers/podman/pkg/domain/infra/abi/pods_stats.go`
- **Purpose & integration:** Pod stats reporting and formatting utilities.
- **Key symbols/config/deps:** `PodStats`, `podsToStatsReport`, helpers `combineHumanValues`, `combineBytesValues`, `floatToPercentString`, `pidsToString`; uses `docker/go-units`.
- **Risks:** Report output is string-formatted early (less structured for machine consumers); pod/container ID truncation to 12 chars may complicate disambiguation.
- **Study notes:** Good reference for UI-facing stat formatting conventions in ABI layer.

