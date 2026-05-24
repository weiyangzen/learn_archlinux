# Research: sources/virtualization-containers/moby/daemon/internal/builder-next/executor_windows.go

Source group: `group-032433-4b06d1c25fb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/builder-next/builder.go`
- **Purpose:** Main BuildKit-facing builder service used by daemon build backend: lifecycle (`New`, `Close`, `RegisterGRPC`), build execution (`Build`), cache introspection (`DiskUsage`), prune (`Prune`), and cancellation (`Cancel`).
- **Important symbols/config:**
  - `Opt` wires daemon services (session manager, image/exporter hooks, network, DNS, snapshotter/containerd toggles, CDI cache).
  - `Builder` holds `control.Controller`, request-body transport shim, in-flight job map, and `singleflight` dedupe for disk-usage calls.
  - `Build` translates Docker API options into BuildKit `SolveRequest` frontend attrs/exporters/entitlements.
  - `buildJob` + `WaitUpload`/`SetUpload` implement `upload-request:` handshake for remote context streaming.
  - `toBuildkitPruneInfo` normalizes prune filters, including `until` vs deprecated `unused-for`.
- **Dependencies:** BuildKit control API/client/session/entitlements; Docker daemon build types; exporter adapters; gRPC metadata/protobuf; `singleflight`; timestamp parsing.
- **Integration role:** This is the adapter layer between Docker daemon build API and BuildKit controller semantics (options mapping, progress/AUX stream emission, exporter response mapping back to daemon result).
- **Risks/edge cases:**
  - Only one output is supported (`multiple outputs not supported`).
  - Status stream uses `context.TODO()` intentionally; status RPC may outlive canceled solve request.
  - `buildJob.waitCh` rendezvous can block if upload/build side never arrives within timeout.
  - Filter handling is strict; multiple values for most keys fail with typed invalid-parameter errors.
  - `cacheFields` includes unsupported fields marked `false` but still part of validation map flow (easy to misread without checking downstream behavior).
- **Study notes:** Track how AUX keys (`moby.buildkit.trace`, `moby.image.id`) are consumed by higher-level progress UX; verify behavior for retrying context fetches (request map entries are one-shot).

### `sources/virtualization-containers/moby/daemon/internal/builder-next/controller.go`
- **Purpose:** Constructs `control.Controller` with two backend modes: containerd snapshotter path (`UseSnapshotter`) or legacy graphdriver path.
- **Important symbols/config:**
  - `newController` dispatches to `newSnapshotterController` vs `newGraphDriverController`.
  - `getTraceExporter` composes BuildKit trace exporters (`detect.Recorder` + auto-detected exporter).
  - `getGCPolicy` + `parseGCPolicy` convert daemon GC config into BuildKit prune policies.
  - `getEntitlements` sets defaults (network host + device enabled by default; insecure only if explicitly true).
  - `getLabels` injects host-gateway IP label for worker compatibility.
- **Dependencies:** BuildKit worker/controller/solver/cache/remotecache/frontends; containerd metadata/content/snapshot APIs; moby worker/exporter/image adapters; daemon config/filters/buildbackend.
- **Integration role:** This is the core composition root for BuildKit-in-Docker, deciding worker type, cache import/export formats, content store plumbing, history DB, trace collector, and GC hooks.
- **Risks/edge cases:**
  - Global `pb.Caps` mutation in graphdriver mode disables capabilities process-wide for that controller path.
  - Temporary lease cleanup loop ignores delete errors (`lm.Delete` return value not checked).
  - Different cache importer/exporter capability sets between snapshotter and graphdriver modes can surprise users.
  - File permission differences (`history*.db`, `containerdmeta.db`) may matter in hardened environments.
- **Study notes:** Compare feature parity between the two controller branches; many behavioral differences (caps, cache backends, exporter support) originate here.

### `sources/virtualization-containers/moby/daemon/internal/builder-next/executor.go`
- **Purpose:** Shared network/DNS support for executors, including libnetwork-backed namespace provider (`bridgeProvider`/`lnInterface`) and DNS conversion helpers.
- **Important symbols/config:**
  - `bridgeProvider.New` resolves daemon network (`networkName`) and creates async `lnInterface`.
  - `lnInterface.init` creates endpoint + sandbox + join, with per-sandbox hosts/resolv.conf paths under executor root.
  - `getDNSConfig` converts daemon DNS settings into BuildKit OCI DNS config.
  - `ipAddresses` filters invalid `netip.Addr`.
- **Dependencies:** `libnetwork`, BuildKit `network.Namespace`, OCI DNS config, identity generation.
- **Integration role:** Supplies per-build network namespace wiring used by platform-specific executor implementations.
- **Risks/edge cases:**
  - `Close` does async sandbox cleanup and returns immediately; cleanup errors are only logged.
  - `init` uses `context.TODO()` throughout, so no caller-driven cancellation.
  - `Sample` is stubbed (no real network metrics).
- **Study notes:** Networking behavior for build steps depends heavily on this async init/close lifecycle; inspect callers for assumptions about immediate teardown.

### `sources/virtualization-containers/moby/daemon/internal/builder-next/executor_linux.go`
- **Purpose:** Linux executor implementation using BuildKit `runcexecutor` with bridge/host/none network modes.
- **Important symbols/config:**
  - `newExecutor` builds network provider map and clears stale `net` state dirs on startup.
  - Identity-mapping workaround: pass `nil` when mapping is empty to avoid known BuildKit breakage.
  - Supports `DOCKER_BUILDKIT_RUNC_COMMAND` override and `DOCKER_RAMDISK` no-pivot behavior.
  - `lnInterface.Set` injects OCI `Prestart` hook for `libnetwork-setkey` namespace attachment.
- **Dependencies:** BuildKit runcexecutor/resource monitor; OCI runtime spec; daemon string ID truncation; libnetwork controller metadata.
- **Integration role:** Primary Linux runtime path for executing build steps in graphdriver and snapshotter workflows.
- **Risks/edge cases:**
  - OCI `prestart` hook usage is compatibility-sensitive (deprecated in spec but still widely implemented).
  - `Set` overwrites `s.Hooks` instead of appending, which can drop pre-existing hooks.
  - Net-state cleanup failures are non-fatal (logged only).
- **Study notes:** Hook-based network attach is a critical low-level mechanism; failures here surface as build container networking errors rather than explicit daemon config errors.

### `sources/virtualization-containers/moby/daemon/internal/builder-next/executor_nolinux.go`
- **Purpose:** Non-Linux stub executor behavior for builds when Linux runtime path is unavailable.
- **Important symbols/config:**
  - `stubExecutor.Run`/`Exec` always return “not implemented for <GOOS>”.
  - `newExecutorGD` returns stub for graphdriver path on non-Linux.
- **Dependencies:** BuildKit executor interfaces only.
- **Integration role:** Compile-time fallback for unsupported platforms; allows build graph to compile while making runtime limitation explicit.
- **Risks/edge cases:** Runtime failures are deferred until execution call sites; platform support assumptions must be checked earlier in UX/API layers.
- **Study notes:** Distinguish from Windows-specific implementation (`executor_windows.go`), which provides a real executor.

### `sources/virtualization-containers/moby/daemon/internal/builder-next/executor_opts.go`
- **Purpose:** Central option struct (`executorOpts`) for constructing executors across Linux/Windows/portable code.
- **Important symbols/config:** Segregates common fields (`root`, network controller, DNS, CDI), Linux-only fields (cgroups/apparmor/rootless/idmap), and Windows-only fields (containerd address/namespace, Hyper-V isolation).
- **Dependencies:** BuildKit OCI/CDI types, daemon libnetwork, user identity mapping.
- **Integration role:** Prevents constructor signature drift across `newExecutor` implementations per-OS.
- **Risks/edge cases:** No validation in this file; invalid combinations are only caught downstream in platform-specific constructors.
- **Study notes:** Useful anchor for understanding which runtime concerns are intentionally cross-platform vs per-OS.

### `sources/virtualization-containers/moby/daemon/internal/builder-next/executor_others.go`
- **Purpose:** Build-tagged fallback (`!linux && !windows`) for `newExecutor`.
- **Important symbols/config:** `newExecutor` returns `stubExecutor`.
- **Dependencies:** BuildKit executor interface.
- **Integration role:** Completes platform matrix so package builds on unsupported OS targets.
- **Risks/edge cases:** Same runtime “not implemented” behavior as other stubs; functional builds are unavailable on these targets.
- **Study notes:** Confirms only Linux and Windows have real executor paths in this package.

### `sources/virtualization-containers/moby/daemon/internal/builder-next/executor_windows.go`
- **Purpose:** Windows executor using containerd-backed BuildKit executor and NAT/libnetwork integration.
- **Important symbols/config:**
  - `networkName = "nat"` (Windows default differs from Linux bridge).
  - `newExecutor` creates containerd client with daemon namespace and constructs `containerdexecutor`.
  - Network providers support `UNSET` (libnetwork-based) and `NONE`.
  - `lnInterface.Set` populates `specs.Windows.Network.EndpointList` and `AllowUnqualifiedDNSQuery` from endpoint driver metadata.
- **Dependencies:** containerd client/executor, BuildKit containerdexecutor, OCI Windows spec structs, libnetwork endpoint driver info.
- **Integration role:** Platform-specific execution backend enabling BuildKit steps on Windows with optional Hyper-V isolation.
- **Risks/edge cases:**
  - `data["hnsid"].(string)` type assertion can panic if driver metadata shape changes.
  - Endpoint metadata read failures are silently skipped (`continue`), potentially yielding partial network config.
- **Study notes:** Windows networking correctness depends on driver info keys (`hnsid`, `AllowUnqualifiedDNSQuery`), so regressions may track libnetwork/HNS changes.

### `sources/virtualization-containers/moby/daemon/internal/builder-next/reqbodyhandler.go`
- **Purpose:** Custom `http.RoundTripper` that serves in-memory build context streams via synthetic `http://build-context-<id>` URLs.
- **Important symbols/config:**
  - `newRequest` registers `io.ReadCloser` by generated ID and returns URL + cleanup callback.
  - `RoundTrip` intercepts hosts with `build-context-` prefix; only allows `GET`; returns response body from stored stream.
  - Request entries are deleted on first access (one-shot).
- **Dependencies:** BuildKit identity generation; standard HTTP transport.
- **Integration role:** Bridges Docker API request bodies into BuildKit frontend context fetching without external temporary servers/files.
- **Risks/edge cases:**
  - One-shot retrieval means retries to same synthetic URL fail with `context not found`.
  - If cleanup callback is missed, map can retain streams longer than necessary.
  - Non-GET synthetic requests hard-fail as invalid.
- **Study notes:** This transport shim is key to local context streaming path in `Builder.Build`; analyze alongside request cancellation/timeout logic for upload-request mode.

