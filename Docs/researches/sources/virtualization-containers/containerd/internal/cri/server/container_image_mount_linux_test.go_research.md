# Research: sources/virtualization-containers/containerd/internal/cri/server/container_image_mount_linux_test.go

Source group: `group-028465-8f4668e91cd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/internal/cri/server/blockio_linux.go`
- **Purpose:** Derives effective block I/O class from container/pod annotations on Linux.
- **Key symbols/config:** `blockIOClassFromAnnotations`, `blockio.ContainerClassFromAnnotations`, `blockio.IsEnabled`, `c.config.ContainerdConfig.IgnoreBlockIONotEnabledErrors`.
- **Dependencies:** `pkg/blockio`, CRI service config, containerd logging.
- **Integration role:** Called during Linux spec creation to inject `oci.WithBlockIO(...)`.
- **Risks:** If class is set but blockio is disabled, behavior depends on config (hard fail vs silent ignore); debug log includes `err` that is likely `nil` in that branch.
- **Study notes:** Trace callers in container creation (`buildLinuxSpec`) to see end-to-end annotation-to-OCI mapping.

### `sources/virtualization-containers/containerd/internal/cri/server/blockio_stub.go`
- **Purpose:** Non-Linux stub that disables block I/O class handling.
- **Key symbols/config:** Same method signature, always returns `("", nil)`.
- **Dependencies:** Build tags (`!linux`) only.
- **Integration role:** Keeps cross-platform code compiling with platform-specific behavior.
- **Risks:** Annotation-based blockio intent is silently ignored on non-Linux.
- **Study notes:** Compare with Linux implementation when auditing feature parity.

### `sources/virtualization-containers/containerd/internal/cri/server/cni_conf_syncer.go`
- **Purpose:** Watches CNI config directory and reloads CNI config on relevant filesystem changes.
- **Key symbols/config:** `cniNetConfSyncer`, `newCNINetConfSyncer`, `syncLoop`, `lastSyncStatus`; directory perms `0755` parent and `0700` conf dir.
- **Dependencies:** `fsnotify`, `go-cni`, CRI logger, filesystem APIs.
- **Integration role:** Long-running background sync path feeding network plugin readiness/health.
- **Risks:** Watch loop exits if conf dir removed; ignores create/chmod events; reload is coarse-grained (TODO notes no-op reload risk).
- **Study notes:** Check where `lastStatus()` is consumed for kubelet-facing readiness/error reporting.

### `sources/virtualization-containers/containerd/internal/cri/server/container_attach.go`
- **Purpose:** Implements CRI Attach endpoint and local attach plumbing to a running task.
- **Key symbols/config:** `Attach`, `attachContainer`, `cio.AttachOptions`, `StdinOnce`, terminal resize handler.
- **Dependencies:** container store/task APIs, CRI streaming server, internal CRI IO package.
- **Integration role:** Front-door validation (`RUNNING` state) then stream handoff to exec/attach subsystem.
- **Risks:** No historical output support (explicit TODO); attach depends on task lookup succeeding after state check.
- **Study notes:** Pair with stream server implementation to understand websocket/HTTP upgrade flow.

### `sources/virtualization-containers/containerd/internal/cri/server/container_checkpoint.go`
- **Purpose:** Non-Linux checkpoint/restore stubs.
- **Key symbols/config:** `checkIfCheckpointOCIImage` returns empty; `CRImportCheckpoint` returns `ErrNotImplemented`; `CheckpointContainer` returns gRPC `Unimplemented`.
- **Dependencies:** `errdefs`, gRPC status/codes, CRI runtime API.
- **Integration role:** Platform gate ensuring API presence without behavior.
- **Risks:** Feature callers must handle unimplemented paths cleanly.
- **Study notes:** Linux counterpart is the real implementation path.

### `sources/virtualization-containers/containerd/internal/cri/server/container_checkpoint_linux.go`
- **Purpose:** Full Linux checkpoint and restore/import pipeline (tar archive or OCI checkpoint image).
- **Key symbols/config:** `checkIfCheckpointOCIImage`, `CRImportCheckpoint`, `CheckpointContainer`, `withCheckpointOpts`, `writeCriuCheckpointData`, `writeRootFsDiffTar`, `writeSpecDumpFile`.
- **Dependencies:** CRIU/checkpointctl libs, containerd image/content/snapshot APIs, OCI specs/descriptors, CRI stores, archive/mount/fs utilities.
- **Integration role:** Hooks into create/start flows: create detects checkpoint image, import reconstructs metadata/rootfs, start uses restore path.
- **Risks:** Complex multi-step IO/mount lifecycle; tag conflict TODO for base image; ad-hoc image resolve retry loop; archive extraction/path safety relies on partial checks.
- **Study notes:** Follow `CreateContainer` + `StartContainer` restore branch together; verify cleanup/unmount behavior on all failure branches.

### `sources/virtualization-containers/containerd/internal/cri/server/container_create.go`
- **Purpose:** Core CRI `CreateContainer` and shared spec/container assembly logic across platforms.
- **Key symbols/config:** `CreateContainer`, `createContainerRequest`, `createContainer`, `buildContainerSpec`, `buildLinuxSpec`, `buildWindowsSpec`, `buildDarwinSpec`, `volumeMounts`, `linuxContainerMounts`.
- **Dependencies:** containerd client/options, OCI spec opts, CRI stores, runtime config handlers, SELinux/blockio/RDT/NRI modules, image mount mutation.
- **Integration role:** Central orchestration: name reservation, checkpoint detection/import, image resolution, snapshot setup, spec generation, store registration, event emission.
- **Risks:** Very high branching complexity; many deferred cleanups must remain correctly ordered; misconfig in security/ns/runtime options causes late failures.
- **Study notes:** This is a primary control plane file; map call graph around `createContainer` first when debugging create failures.

### `sources/virtualization-containers/containerd/internal/cri/server/container_create_linux.go`
- **Purpose:** Linux-specific extra spec options and snapshotter options.
- **Key symbols/config:** `containerSpecOpts` (supplemental groups policy, AppArmor, seccomp, CDI); `snapshotterOpts` (userns remap opts).
- **Dependencies:** `sputil`, `customopts`, CRI Linux security context, snapshots API.
- **Integration role:** Injected by `platformSpecOpts` during Linux spec build.
- **Risks:** Unsupported `SupplementalGroupsPolicy` returns hard error; explicit CDI-disable + requested CDI devices is hard fail.
- **Study notes:** Useful for security profile debugging and for policy compatibility with kubelet fields.

### `sources/virtualization-containers/containerd/internal/cri/server/container_create_linux_test.go`
- **Purpose:** Linux-focused tests for spec generation, mounts, namespaces, security, CDI, and resource behavior.
- **Key symbols/config:** `getCreateContainerTestData`, many table tests (`TestContainerCapabilities`, `TestUserNamespace`, `TestCDIInjections`, etc.).
- **Dependencies:** test CRI service scaffolding, OCI generation, fake OS helpers, CDI library.
- **Integration role:** Regression safety net for Linux create path and `buildContainerSpec`.
- **Risks:** Broad behavior surface; failures here usually indicate user-visible runtime contract regressions.
- **Study notes:** Start with table-test cases matching bug symptom (capabilities, userns, mounts, hostProcess analogs).

### `sources/virtualization-containers/containerd/internal/cri/server/container_create_other.go`
- **Purpose:** Fallback implementation for non-Windows, non-Linux platforms.
- **Key symbols/config:** `containerSpecOpts` and `snapshotterOpts` both no-op.
- **Dependencies:** build tags and shared interfaces.
- **Integration role:** Keeps cross-platform compile/runtime with minimal behavior.
- **Risks:** Feature gap by design.
- **Study notes:** Cross-check with `buildDarwinSpec` in main file for actual non-Linux behavior that still exists.

### `sources/virtualization-containers/containerd/internal/cri/server/container_create_other_test.go`
- **Purpose:** Shared test data/spec assertions for non-windows/non-linux build.
- **Key symbols/config:** local `getCreateContainerTestData`, annotation/mount/env expectations.
- **Dependencies:** generic create test helpers.
- **Integration role:** Ensures baseline spec behavior remains stable on “other” targets.
- **Risks:** Limited platform-specific depth compared to Linux/Windows suites.
- **Study notes:** Useful as minimum contract reference for portable behavior.

### `sources/virtualization-containers/containerd/internal/cri/server/container_create_test.go`
- **Purpose:** Cross-platform create/spec tests (annotation passthrough, command resolution, mounts, base runtime spec, linux mounts behavior).
- **Key symbols/config:** `checkMount`, `TestGeneralContainerSpec`, `TestPodAnnotationPassthroughContainerSpec`, `TestVolumeMounts`, `TestLinuxContainerMounts`.
- **Dependencies:** CRI test service, OCI opts, sandbox/container stores.
- **Integration role:** Verifies shared create logic independent of heavy Linux-specific branches.
- **Risks:** Some tests skip by GOOS; behavior can diverge by platform.
- **Study notes:** Good entry point before diving into Linux/Windows specific suites.

### `sources/virtualization-containers/containerd/internal/cri/server/container_create_windows.go`
- **Purpose:** Windows-specific snapshotter label handling for rootfs size; no extra spec opts.
- **Key symbols/config:** `snapshotterOpts` sets `containerd.io/snapshot/windows/rootfs.sizebytes`.
- **Dependencies:** CRI Windows resource config, snapshots labels.
- **Integration role:** Augments snapshot creation for Windows containers.
- **Risks:** Label may be snapshotter-specific; TODO notes broader guard may be needed.
- **Study notes:** Tie failures to Windows snapshotter support for size labels.

### `sources/virtualization-containers/containerd/internal/cri/server/container_create_windows_test.go`
- **Purpose:** Windows create/spec tests including mounts, resources, username/credential spec, HostProcess, args escaping behavior.
- **Key symbols/config:** `getSandboxConfig`, `TestContainerWindowsNetworkNamespace`, `TestHostProcessRequirements`, `TestEntrypointAndCmdForArgsEscaped`.
- **Dependencies:** Windows CRI config structures and spec assertions.
- **Integration role:** Validates Windows-specific spec construction and commandline semantics.
- **Risks:** Shell-form/args-escaped commandline behavior is subtle and easy to regress.
- **Study notes:** Use these tests to reason about Windows entrypoint+cmd precedence and escaping.

### `sources/virtualization-containers/containerd/internal/cri/server/container_events.go`
- **Purpose:** Streams container lifecycle events to CRI clients.
- **Key symbols/config:** `GetContainerEvents`, `containerEventsQ.Subscribe()`, `s.Send(event)`.
- **Dependencies:** internal event queue abstraction, CRI gRPC stream.
- **Integration role:** Push channel for kubelet/runtime consumers listening for container events.
- **Risks:** Backpressure/send errors terminate stream; behavior depends on queue implementation semantics.
- **Study notes:** Trace where `generateAndSendContainerEvent` publishes into this queue.

### `sources/virtualization-containers/containerd/internal/cri/server/container_exec.go`
- **Purpose:** Implements CRI `Exec` endpoint (streaming exec setup).
- **Key symbols/config:** `Exec`, container existence/state check, `streamServer.GetExec`.
- **Dependencies:** container store, tracing, streaming server.
- **Integration role:** Validation gateway before handing off streaming endpoint creation.
- **Risks:** Only checks `RUNNING`; race to task/process state changes after check.
- **Study notes:** Pair with exec stream handler and `execInternal` for full command lifecycle.

### `sources/virtualization-containers/containerd/internal/cri/server/container_execsync.go`
- **Purpose:** Implements synchronous in-container exec with output capture, timeout, IO draining, and cleanup.
- **Key symbols/config:** `ExecSync`, `execInContainer`, `execInternal`, `drainExecSyncIO`, `cappedWriter`, `maxStreamSize=16MiB`, `DrainExecSyncIOTimeout` config.
- **Dependencies:** containerd task/process APIs, CRI IO abstractions, signals/timeouts, runtime IO type config.
- **Integration role:** Non-streaming exec path used by kubelet probes and command execution calls.
- **Risks:** Output truncation is silent at writer level; IO drain can still fail when descendants hold pipes; timeout path sends SIGKILL and depends on wait/delete ordering.
- **Study notes:** Focus on timeout+drain behavior when diagnosing stuck `ExecSync`.

### `sources/virtualization-containers/containerd/internal/cri/server/container_execsync_test.go`
- **Purpose:** Unit tests for `cappedWriter` behavior and `drainExecSyncIO` timeout logic.
- **Key symbols/config:** `TestCWWrite`, `TestCWClose`, `TestDrainExecSyncIO`, `fakeExecProcess`.
- **Dependencies:** fake process implementing containerd `Process` interface.
- **Integration role:** Guards edge semantics (full-cap writes return len(p), drain timeout triggers delete).
- **Risks:** Tests don’t cover full `execInternal` orchestration, only isolated pieces.
- **Study notes:** Useful for understanding intentionally non-standard writer semantics.

### `sources/virtualization-containers/containerd/internal/cri/server/container_image_mount.go`
- **Purpose:** Handles CRI image-volume mounts (OCI image as read-only volume), including prepare/mount/subpath and cleanup.
- **Key symbols/config:** `mutateMounts`, `ensureLeaseExist`, `mutateImageMount`, `cleanupImageMounts`, `ensureImageSubPath`.
- **Dependencies:** containerd leases/images/snapshots/mount, image resolution helpers, CRI mount fields (`Image`, `ImageSubPath`, uid/gid mappings).
- **Integration role:** Pre-create mutation of container mounts so OCI runtime gets a host bind source.
- **Risks:** Mount/snapshot cleanup on failures is sensitive; semantics require readonly+empty HostPath; subpath limited to directories.
- **Study notes:** Important for Kubernetes OCI volume-source support and userns interaction.

### `sources/virtualization-containers/containerd/internal/cri/server/container_image_mount_linux.go`
- **Purpose:** Linux-specific helpers for image-volume mount options and idmap snapshot labels.
- **Key symbols/config:** `addVolatileOptionOnImageVolumeMount`, `ensureImageVolumeMounted`, `getImageVolumeSnapshotOpts`, kernel >= 5.10 volatile check.
- **Dependencies:** kernel version utility, mount lookup, snapshot remapper labels, userns ID map parsing.
- **Integration role:** Optimizes cleanup performance (`volatile`) and enforces userns-correct lower-layer idmap.
- **Risks:** `getImageVolumeSnapshotOpts` currently uses single mapping line via remapper label model; multi-line mappings error.
- **Study notes:** Review kernel/filesystem support when debugging mount or remap behavior.

### `sources/virtualization-containers/containerd/internal/cri/server/container_image_mount_linux_test.go`
- **Purpose:** Tests image-volume snapshot options derivation from UID/GID mappings.
- **Key symbols/config:** `TestGetImageVolumeSnapshotOpts`, `optsToInfo`.
- **Dependencies:** snapshots option evaluation, CRI ID mapping structures.
- **Integration role:** Ensures remapper labels are applied only for valid mapping input.
- **Risks:** Validates current single-line mapping assumption; future mapping expansion would require test updates.
- **Study notes:** Good reference for expected labels produced by remapper options.

### `sources/virtualization-containers/containerd/internal/cri/server/container_image_mount_other.go`
- **Purpose:** Non-Linux image-volume helper fallbacks.
- **Key symbols/config:** no-op volatile option, simple `ensureImageVolumeMounted` via `os.Stat`, no snapshot opts.
- **Dependencies:** minimal filesystem checks.
- **Integration role:** Maintains API compatibility outside Linux with reduced semantics.
- **Risks:** No mountpoint verification beyond existence.
- **Study notes:** Platform behavior differs materially from Linux implementation.

### `sources/virtualization-containers/containerd/internal/cri/server/container_list.go`
- **Purpose:** Implements CRI container listing and filtering.
- **Key symbols/config:** `ListContainers`, `toCRIContainer`, `filterCRIContainers`, `normalizeContainerFilter`.
- **Dependencies:** container/sandbox stores, CRI filter model, timer metric.
- **Integration role:** Read-path API; maps internal status/meta to CRI response objects.
- **Risks:** `ImageRef`/`ImageId` both set to config digest for performance/back-compat (explicitly documented tradeoff).
- **Study notes:** Filter supports short IDs via store normalization; inspect store `Get` semantics for ambiguity behavior.

### `sources/virtualization-containers/containerd/internal/cri/server/container_list_test.go`
- **Purpose:** Tests conversion and filtering logic for container listing.
- **Key symbols/config:** `TestToCRIContainer`, `TestFilterContainers`, `TestListContainers`.
- **Dependencies:** fake/new test CRI service, container/sandbox stores.
- **Integration role:** Regression coverage for state mapping, short-ID filter normalization, selector filtering.
- **Risks:** Relies on test store behavior; production differences may appear with real backends.
- **Study notes:** Use as truth table for filter combinations.

### `sources/virtualization-containers/containerd/internal/cri/server/container_log_reopen.go`
- **Purpose:** Reopens container stdout/stderr log streams after rotation.
- **Key symbols/config:** `ReopenContainerLog`, `createContainerLoggers`, `container.IO.AddOutput("log", ...)`.
- **Dependencies:** container store/status, logging IO layer.
- **Integration role:** Operational endpoint used by log-rotation workflows.
- **Risks:** Requires container running; closes old writers after swap, so failure in new logger creation blocks reopen.
- **Study notes:** Check `tty` behavior (stderr suppressed when tty) via logger creation logic in start path.

### `sources/virtualization-containers/containerd/internal/cri/server/container_remove.go`
- **Purpose:** Removes a container and associated runtime/store/filesystem resources safely.
- **Key symbols/config:** `RemoveContainer`, `setContainerRemoving`, `resetContainerRemoving`, force-stop on running/unknown, snapshot cleanup delete.
- **Dependencies:** containerd delete/stop APIs, container store/name index, NRI hooks, filesystem cleanup helpers, tracing/metrics/events.
- **Integration role:** Lifecycle teardown path coordinating runtime + CRI metadata consistency.
- **Risks:** Multiple partial-failure recovery branches; needs correct state-flag discipline to avoid concurrent start/remove races.
- **Study notes:** Examine behavior when containerd already lost object but CRI still has metadata (special recovery branch).

### `sources/virtualization-containers/containerd/internal/cri/server/container_remove_test.go`
- **Purpose:** Tests removing-state guard transitions.
- **Key symbols/config:** `TestSetContainerRemoving` validates running/starting/removing error cases and reset behavior.
- **Dependencies:** containerstore fake status update path.
- **Integration role:** Protects concurrency/state invariants around remove operations.
- **Risks:** Focused unit scope; doesn’t validate full `RemoveContainer` side effects.
- **Study notes:** Pair with start-state tests in `container_start.go` for full state machine understanding.

### `sources/virtualization-containers/containerd/internal/cri/server/container_start.go`
- **Purpose:** Starts containers (normal and checkpoint-restore flows), wires IO/logging, state updates, exit monitoring, and NRI hooks.
- **Key symbols/config:** `StartContainer`, `setContainerStarting`, `resetContainerStarting`, `createContainerLoggers`; restore branch uses `cntr.Status.Restore`.
- **Dependencies:** container/sandbox stores, containerd task APIs, checkpoint metadata paths, CRI IO/loggers, NRI lifecycle calls, tracing/metrics/events.
- **Integration role:** Main transition from `CREATED` to `RUNNING`; establishes task wait monitor and log plumbing.
- **Risks:** Complex deferred error handling (task cleanup, status fallback, NRI stop); restore artifact cleanup is best-effort and non-fatal on failures.
- **Study notes:** Critical state machine file; review alongside `RemoveContainer` and `exec/attach` for lifecycle race analysis.

