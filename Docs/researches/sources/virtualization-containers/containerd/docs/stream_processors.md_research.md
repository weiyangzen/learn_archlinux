# Research: sources/virtualization-containers/containerd/docs/stream_processors.md

Source group: `group-028431-e7373c596123`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/docs/mounts.md`
- **Purpose:** Defines containerd’s `Mount` model and the mount manager (introduced in 2.2) for deferred mount activation, custom mount types, transform chains, and lifecycle/GC tracking.
- **Important symbols/config:** `Mount`, `Handler` (`Mount/Unmount`), `Transformer` (`Transform`), `Manager` (`Activate/Deactivate/Info/Update/List`), built-ins (`loop`, `format/`, `mkfs/`, `mkdir/`), `mount.WithAllowMountType`, GC backref labels (`containerd.io/gc.bref.*`).
- **Dependencies:** Go templates (`text/template`) for `format/`; filesystem tooling for mkfs; loop device support; BoltDB-backed activation persistence.
- **Integration role:** Sits between snapshotters/runtimes and system mounts; lets runtime shims opt into handling selected mount types while manager handles others.
- **Risks:** Misordered transformer chains, unsafe template interpolation, leaked mounts if deactivation/labels are wrong, runtime-specific behavior mismatches when `allow` lists are incorrect.
- **Study notes:** Focus on `ActivationInfo.Active` vs `ActivationInfo.System`, label-based GC retention semantics, and handler/transformer execution order.

## `sources/virtualization-containers/containerd/docs/namespaces.md`
- **Purpose:** Explains containerd namespace-based multi-tenancy and scope separation.
- **Important symbols/config:** `namespaces.WithNamespace(ctx, "ns")`, `namespaces.Namespace(ctx)`, `ctr -n`, `CONTAINERD_NAMESPACE`, namespace labels including defaults (`containerd.io/defaults/snapshotter`, `containerd.io/defaults/runtime`), reserved name `"version"`.
- **Dependencies:** All gRPC API calls must carry namespaced context; plugins must namespace their own resource paths/IDs.
- **Integration role:** Primary tenancy boundary for metadata naming and operational isolation across clients sharing one daemon.
- **Risks:** Not a security boundary (easy namespace switching); plugin bugs can break isolation if they ignore namespace scoping.
- **Study notes:** Distinguish shared content-addressed blobs vs per-namespace image names/metadata; verify label default behavior is limited to documented keys.

## `sources/virtualization-containers/containerd/docs/ops.md`
- **Purpose:** Operator/admin guidance for running/configuring containerd daemon and system integration.
- **Important symbols/config:** CLI globals (`--config`, `--root`, `--state`), systemd unit requirements (`Delegate=yes`, `KillMode=process`), key TOML fields (`root`, `state`, `oom_score`, `[grpc]`, `[debug]`, `[metrics]`), metadata plugin `content_sharing_policy`.
- **Dependencies:** systemd cgroup delegation behavior, Prometheus TCP scrape endpoint, plugin-specific TOML sections.
- **Integration role:** Defines host-level runtime behavior, persistence/runtime paths, observability endpoints, and namespace content sharing policy.
- **Risks:** Wrong `KillMode` can kill workloads on daemon restart; tampering with `root`/`state` paths risks corruption/EBUSY; `"shared"` content policy may broaden digest-based cross-namespace access.
- **Study notes:** Treat `root`/`state` as internal implementation detail; compare `"shared"` vs `"isolated"` plus `containerd.io/namespace.shareable=true`.

## `sources/virtualization-containers/containerd/docs/rootless.md`
- **Purpose:** Documents running containerd as non-root using user namespaces (easy path via nerdctl script, manual path via RootlessKit/nsenter).
- **Important symbols/config:** `containerd-rootless-setuptool.sh install`, RootlessKit flags (`--net=slirp4netns`, `--copy-up`, `--state-dir`), rootless `config.toml` path overrides, client env (`CONTAINERD_ADDRESS`, `CONTAINERD_SNAPSHOTTER`).
- **Dependencies:** `user_namespaces(7)`, RootlessKit, kernel/snapshotter compatibility (overlayfs limits before 5.11; `fuse-overlayfs` alternative), cgroup v2 + systemd for cgroup support.
- **Integration role:** Enables user-scoped daemon/socket and rootless client operations inside daemon namespaces.
- **Risks:** Misconfigured `copy-up` or socket paths breaks daemon; snapshotter/kernel mismatch causes runtime failures; cgroup features partially unavailable depending on host.
- **Study notes:** Validate PID/namespace entry flow (`nsenter` + `child_pid`) and rootless-specific snapshotter choice before production use.

## `sources/virtualization-containers/containerd/docs/runtime-v2.md`
- **Purpose:** Deep spec for runtime v2 shim model, invocation rules, shim authoring contract, and lifecycle/event ordering.
- **Important symbols/config:** Runtime name-to-binary resolution (`io.containerd.runc.v2` -> `containerd-shim-runc-v2`), shim commands (`start`, `delete`, `-v`, `-info`), bootstrap protocol (`BootstrapParams/BootstrapResult`, 2.3+), legacy flags/env (<=2.2), `CreateTaskRequest.options`, event topics with MUST ordering.
- **Dependencies:** ttRPC (recommended) or gRPC transport, OCI bundle/rootfs mounts from snapshotters, runtime engine binaries (e.g., `runc`), plugin metadata for log URI schemes.
- **Integration role:** Core execution-plane contract between containerd daemon and runtime shims; governs task/exec lifecycle, I/O wiring, cleanup, and compatibility.
- **Risks:** Incorrect event ordering causes client race conditions; incomplete `delete` cleanup leaks mounts/resources; protocol-version handling mistakes break shim startup across versions.
- **Study notes:** Prioritize `start` bootstrap migration, required event sequencing, and unsupported RPC behavior (`ErrNotImplemented`) for shim compliance.

## `sources/virtualization-containers/containerd/docs/sandbox-api.md`
- **Purpose:** Introduces first-class sandbox primitive for grouped containers with shared resources/lifecycle, built on runtime v2 shim architecture.
- **Important symbols/config:** `Controller` abstraction, `SandboxService` RPCs, controller implementations (`shim`, `podsandbox`), CRI flow mapping (`RunPodSandbox`/`CreateContainer`/`StartContainer`/`StopPodSandbox`/`RemovePodSandbox`), status timeline (experimental 1.7 -> stable 2.0).
- **Dependencies:** CRI plugin orchestration, shim support for Sandbox API RPCs, networking setup (namespace/CNI) around sandbox creation.
- **Integration role:** Decouples CRI from hardcoded pause-container model and opens extension point for non-standard runtimes (e.g., VM-style sandboxes).
- **Risks:** Dual-controller reality (`shim` vs in-memory `podsandbox`) can create behavior divergence; migration complexity still ongoing.
- **Study notes:** Track issue `#9431` and compare where lifecycle ownership shifts from CRI internals to runtime-provided sandbox controllers.

## `sources/virtualization-containers/containerd/docs/stream_processors.md`
- **Purpose:** Defines binary stream processor API for transforming content streams via external executables.
- **Important symbols/config:** STDIN->input, STDOUT->output, STDERR+nonzero->error; optional payload transport (`fd 3` Unix, `STREAM_PROCESSOR_PIPE` Windows); TOML `stream_processors` map with `accepts`, `returns`, `path`, `args`.
- **Dependencies:** External processor binaries, media-type matching, platform-specific payload transport.
- **Integration role:** Pluggable content mutation/decompression path in content ingestion pipeline; supports chaining via map entries.
- **Risks:** Processor failures or wrong media-type mapping can corrupt/brick ingestion; binary trust/supply-chain risk since arbitrary executables are invoked.
- **Study notes:** Verify deterministic processor behavior and strict media-type contracts before enabling in production.

## `sources/virtualization-containers/containerd/docs/tracing.md`
- **Purpose:** Explains OpenTelemetry tracing support (daemon and Go client), plus containerd manual instrumentation conventions.
- **Important symbols/config:** OTEL env vars (`OTEL_EXPORTER_OTLP_*`, `OTEL_SERVICE_NAME`, `OTEL_TRACES_SAMPLER*`), gRPC client stats handler (`otelgrpc.NewClientHandler()`), containerd wrapper APIs (`tracing.StartSpan`, `SpanFromContext`, `SetAttributes`, `AddEvent`, `RecordError`, `SetStatus`).
- **Dependencies:** OpenTelemetry SDK/exporter setup, gRPC interception, configured tracing processor plugin for non-noop spans.
- **Integration role:** Provides end-to-end observability for containerd gRPC calls and manually instrumented internal workflows.
- **Risks:** High sampling/always-sample can add overhead; spans may silently no-op if provider/plugin isn’t configured; inconsistent naming harms trace usability.
- **Study notes:** Follow documented span/attribute naming conventions (dot-separated, lower-case attributes) and remember client method != single gRPC call.

## `sources/virtualization-containers/containerd/docs/transfer.md`
- **Purpose:** Describes transfer service for artifact movement between typed sources/destinations using streaming channels and callbacks.
- **Important symbols/config:** `Transferrer.Transfer(ctx, source, destination, opts...)`; proto `TransferRequest` with `Any` source/destination and `progress_stream`; operation matrix (pull/push/import/export/tag implemented, others not).
- **Dependencies:** Streaming service for object/binary streams, content/image store, resolver/registry paths, callback streams for progress and credentials.
- **Integration role:** Unified data-plane abstraction for image/content movement without frequent API version churn.
- **Risks:** Capability depends on implementation pair (source/destination compatibility); unimplemented ops can surprise users; auth callback handling complexity can fail transfers.
- **Study notes:** Understand stream direction semantics (`io.Reader` vs `io.WriteCloser`), `Data`/`WindowUpdate` flow control, and auth callback message types (`AuthRequest/AuthResponse`).

