# Research: sources/virtualization-containers/containerd/internal/cri/server/podsandbox/helpers_selinux_linux_test.go

Source group: `group-028470-f23a63f88cce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/controller.go`
- **Purpose:** Registers the `podsandbox` plugin and defines the core `Controller` implementation of `sandbox.Controller`.
- **Important symbols/config:** `init()` plugin registration, `Controller` fields (`config`, `imageConfig`, `client`, `warningService`, `eventMonitor`, `store`), `Platform`, `Wait`, `Update` (stub), `waitSandboxExit`, `handleSandboxTaskExit`.
- **Dependencies:** containerd plugin registry/client, CRI runtime/image plugin configs, warning service, event monitor, `types.PodSandbox`, protobuf timestamps, `errdefs`.
- **Integration role:** Central orchestration point for pod sandbox lifecycle and exit-event handling; wires dependency injection and starts event monitor on plugin init.
- **Risks:** `Update` is unimplemented; `handleSandboxTaskExit` note indicates potential blocking in serial event loop; exit handling relies on store consistency and backoff requeue.
- **Study notes:** Track where `waitSandboxExit` goroutines are spawned (`Start`, `RecoverContainer`, unknown-stop path) and how they converge on `handleSandboxTaskExit`.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/controller_test.go`
- **Purpose:** Validates basic status/wait behavior through in-memory controller store.
- **Important symbols/config:** `newControllerService`, `testConfig`, `Test_Status`.
- **Dependencies:** fake OS (`ostesting`), `types.NewPodSandbox`, `sandboxstore.Status`.
- **Integration role:** Confirms status transitions Ready -> NotReady after `Exit`, and `Wait` surfaces exit code/time.
- **Risks:** Narrow scope; does not exercise real containerd client/event monitor interactions.
- **Study notes:** Good quick reference for expected state semantics of `Status` and `Wait`.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/events.go`
- **Purpose:** Defines event handling adapter for pod sandbox `TaskExit` events.
- **Important symbols/config:** `handleEventTimeout=10s`, `podSandboxEventHandler.HandleEvent`.
- **Dependencies:** containerd event types, namespaced context helper, controller store lookup.
- **Integration role:** EventMonitor callback path; maps containerd task exits to `handleSandboxTaskExit`.
- **Risks:** Serial handler with timeout/requeue model can delay high event volume; ignores unknown event types silently.
- **Study notes:** Uses `e.ID` (not `ContainerID`) to avoid exec-task confusion.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/helpers.go`
- **Purpose:** Cross-platform helpers for paths, metadata extraction, runtime spec generation.
- **Important symbols/config:** `sandboxesDir`, `MetadataKey`, `UpdatedResourcesKey`, `unknownExitCode`, `UpdatedResources`, `runtimeSpec`, `getMetadata`.
- **Dependencies:** OCI spec generation, typeurl extension decode, sandbox metadata label key.
- **Integration role:** Shared utility base used by run/recover/status/stop/delete flows.
- **Risks:** `getMetadata` hard-fails if extension missing/type mismatch; metadata contract is critical.
- **Study notes:** `UpdatedResources` typeurl registration is needed for sandbox extension decoding during recovery.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/helpers_linux.go`
- **Purpose:** Linux-specific filesystem, SELinux, userns, cgroup path, mount cleanup, snapshot remap helpers.
- **Important symbols/config:** `getCgroupsPath`, sandbox path builders, `pinUserNamespace`, `checkSelinuxLevel`, `ensureRemoveAll`, `isVMBasedRuntime`, `modifyProcessLabel`, `parseUsernsIDs`, `snapshotterRemapOpts`.
- **Dependencies:** `mountinfo`, `unix`, SELinux label libs, user namespace and snapshot APIs, seccomp probe.
- **Integration role:** Provides core Linux mechanics for sandbox creation/cleanup and userns-safe operation.
- **Risks:** mount/unmount and retry loops are complex and race-prone; only one UID/GID mapping line supported; VM runtime detection is substring-based.
- **Study notes:** `ensureRemoveAll` is intentionally aggressive (recursive unmount + retry on `EBUSY`) to avoid leaked mounts/dirs.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/helpers_linux_test.go`
- **Purpose:** Tests Linux helper behavior for cgroup path formatting and mount-aware removal.
- **Important symbols/config:** `TestGetCgroupsPath`, `TestEnsureRemoveAllWithMount`.
- **Dependencies:** root-required bind mount test using `unix.Mount`.
- **Integration role:** Validates critical cleanup path doesn’t hang and handles systemd vs regular cgroup parents.
- **Risks:** Root-only coverage; environment-dependent mount behavior.
- **Study notes:** Timeout guard in mount cleanup test catches deadlocks/regressions.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/helpers_other.go`
- **Purpose:** Non-linux/non-windows fallbacks.
- **Important symbols/config:** `ensureRemoveAll` passthrough, no-op `modifyProcessLabel`.
- **Dependencies:** standard `os.RemoveAll`.
- **Integration role:** Keeps build portability with minimal semantics.
- **Risks:** No advanced cleanup behavior; platform-specific edge cases unhandled.
- **Study notes:** Useful baseline for how much logic is Linux-specific.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/helpers_selinux_linux_test.go`
- **Purpose:** Tests SELinux option translation and level validation regex.
- **Important symbols/config:** `TestInitSelinuxOpts`, `TestCheckSelinuxLevel`.
- **Dependencies:** SELinux enabled host, CRI SELinux option types.
- **Integration role:** Protects label construction correctness and rejects malformed MLS/MCS levels.
- **Risks:** SELinux-enabled prerequisite reduces CI universality.
- **Study notes:** Regex accepts ranges/categories with strict formatting; malformed commas/dots are rejected.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/helpers_test.go`
- **Purpose:** Generic helper tests (env dedupe via OCI opts, remove-all behavior).
- **Important symbols/config:** `TestEnvDeduplication`, `TestEnsureRemoveAll*`.
- **Dependencies:** OCI `WithEnv`, temp files/dirs.
- **Integration role:** Ensures layered env assignment matches “last write wins”.
- **Risks:** Env test indirectly validates upstream OCI behavior more than local code.
- **Study notes:** Confirms `ensureRemoveAll` must not error on non-existent paths.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/helpers_windows.go`
- **Purpose:** Windows fallback helpers.
- **Important symbols/config:** `ensureRemoveAll` wrapper, no-op `modifyProcessLabel`.
- **Dependencies:** standard library.
- **Integration role:** Platform compatibility shim.
- **Risks:** No SELinux/KVM label logic (expected on Windows).
- **Study notes:** Mirrors `helpers_other.go` minimalism.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/opts.go`
- **Purpose:** Defines NRI-aware process delete option for sandbox task deletion.
- **Important symbols/config:** `WithNRISandboxDelete`.
- **Dependencies:** NRI client (`nri.New`, `InvokeWithSandbox`), containerd process/task interfaces.
- **Integration role:** Hook used during sandbox task delete to notify NRI plugin chain.
- **Risks:** Uses deprecated/staticcheck-suppressed NRI API; logs and swallows errors (best-effort semantics).
- **Study notes:** Non-fatal by design; sandbox delete should proceed even if NRI is unavailable/failing.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/recover.go`
- **Purpose:** Reconstructs sandbox state/store entries from existing containerd containers after restart.
- **Important symbols/config:** `loadContainerTimeout=10s`, `RecoverContainer`, `getNetNS`, `hostNetwork`.
- **Dependencies:** container/task status APIs, sandbox store extension (`UpdatedResourcesKey`), netns loader, runtime OS branching.
- **Integration role:** Startup recovery path restoring Ready/NotReady/Unknown state, exit wait goroutines, runtime/options metadata.
- **Risks:** Partial failures logged but may still persist `StateUnknown`; asynchronous wait goroutine lifecycles can race with shutdown.
- **Study notes:** Recovery intentionally tolerates many not-found paths and defers cleanup to later kubelet-driven stop.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/recover_test.go`
- **Purpose:** Table-driven coverage of `RecoverContainer` state transitions and error handling.
- **Important symbols/config:** `fakeContainer`, `fakeTask`, varied task/status/wait/delete error scenarios.
- **Dependencies:** custom fakes implementing containerd interfaces, metadata extension helper.
- **Integration role:** Verifies state derivation for running/notfound/error/stopped and wait-channel exit propagation.
- **Risks:** Mock fidelity may diverge from real shim/containerd behaviors.
- **Study notes:** Good map of expected recovery outcomes for each failure mode.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/sandbox_delete.go`
- **Purpose:** Implements sandbox shutdown/deletion and task cleanup with shim-leak mitigation.
- **Important symbols/config:** `Shutdown`, `cleanupSandboxTask`, explicit task-service delete fallback.
- **Dependencies:** containerd task service gRPC (`apitasks.DeleteTaskRequest`), `errgrpc.ToNative`, filesystem cleanup helpers.
- **Integration role:** Final teardown path removing files, task/container records, and in-memory store entry.
- **Risks:** Cleanup ordering errors can leave leaked shim or mounts; relies on client/task service availability.
- **Study notes:** Important commentary explains dual task caches and why `ErrNotFound` may still require task-service cleanup.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/sandbox_run.go`
- **Purpose:** Main create/start flow for pod sandbox container and task.
- **Important symbols/config:** `Start`, `Create`, `getSandboxImageName`, `CleanupErr` error-join pattern.
- **Dependencies:** image lookup/spec, runtime selection, OCI spec creation, snapshot opts, NRI create hook, warning/deprecation service.
- **Integration role:** Core lifecycle entrypoint constructing files/spec/container/task, updating status, returning `ControllerInstance`.
- **Risks:** Many deferred cleanup stages; partial failures can compound; dependence on external image/runtime/NRI paths.
- **Study notes:** Creation is split: `Create` stores metadata, `Start` performs heavy runtime provisioning.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/sandbox_run_linux.go`
- **Purpose:** Linux sandbox spec generation, sandbox file setup/cleanup, DNS serialization, snapshotter remap opts.
- **Important symbols/config:** `sandboxContainerSpec`, `sandboxContainerSpecOpts`, `setupSandboxFiles`, `cleanupSandboxFiles`, `parseDNSOptions`.
- **Dependencies:** OCI/custom opts, SELinux, userns mapping/parsing, sysctl tuning, `/dev/shm` tmpfs mount, passthrough annotations.
- **Integration role:** Platform-specific implementation behind `Start`.
- **Risks:** Userns/host-network/sysfs interactions are subtle; file/mount operations are failure-prone; DNS handling is permissive (no validation).
- **Study notes:** Explicitly handles privileged mode label/sysfs adjustments and auto-sysctls for unprivileged ports/ICMP.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/sandbox_run_linux_test.go`
- **Purpose:** Comprehensive Linux spec and file-setup behavior tests.
- **Important symbols/config:** `TestLinuxSandboxContainerSpec`, `TestSetupSandboxFiles`, `TestParseDNSOption`.
- **Dependencies:** root + namespace setup, fake OS call tracing, userns helpers.
- **Integration role:** Guards complicated matrix of namespace modes, mappings, sysctls, annotations, `/sys` bind behavior, DNS output.
- **Risks:** Heavy environment assumptions (root, kernel features) for some cases.
- **Study notes:** Especially useful for understanding expected behavior of host-network + userns corner case.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/sandbox_run_other.go`
- **Purpose:** Non-linux/non-windows sandbox run stubs.
- **Important symbols/config:** minimal `sandboxContainerSpec` with default CRI annotations; no-op setup/cleanup/spec-opts/snapshotter-opts.
- **Dependencies:** generic OCI/spec annotation helpers.
- **Integration role:** Build-target compatibility for unsupported OSes.
- **Risks:** Functionality intentionally minimal; runtime behavior likely incomplete on these platforms.
- **Study notes:** Shows annotation baseline independent of OS-specific logic.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/sandbox_run_other_test.go`
- **Purpose:** Provides platform-specific `getRunPodSandboxTestData` stub for non-linux/non-windows builds.
- **Important symbols/config:** empty config/image/spec-check function.
- **Dependencies:** none significant.
- **Integration role:** Keeps shared tests compiling via platform override of helper function.
- **Risks:** No behavior assertions.
- **Study notes:** Structural test support file, not a validation suite.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/sandbox_run_test.go`
- **Purpose:** Cross-platform tests for spec error conditions, passthrough annotation rules, and metadata typeurl roundtrip.
- **Important symbols/config:** `TestSandboxContainerSpec`, `TestTypeurlMarshalUnmarshalSandboxMeta`.
- **Dependencies:** runtime OS skips, typeurl marshal/unmarshal.
- **Integration role:** Verifies common annotation filtering and metadata serialization invariants.
- **Risks:** Limited to generic checks; platform-specific mechanics live in OS tests.
- **Study notes:** Wildcard passthrough annotation matching behavior is explicitly tested.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/sandbox_run_windows.go`
- **Purpose:** Windows-specific sandbox spec generation.
- **Important symbols/config:** `sandboxContainerSpec`, host process annotation, run-as-user override, credential spec injection.
- **Dependencies:** OCI Windows opts, CRI Windows security context, annotation passthrough.
- **Integration role:** Windows path behind shared `Start`.
- **Risks:** Username validity deferred downstream to hcsshim; limited preflight checks.
- **Study notes:** Clears root (`WithoutRoot`) because Windows runtime expectations differ from Linux.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/sandbox_run_windows_test.go`
- **Purpose:** Verifies Windows sandbox spec fields and network namespace wiring.
- **Important symbols/config:** `TestSandboxWindowsNetworkNamespace`, `getRunPodSandboxTestData`.
- **Dependencies:** Windows config/image fixtures, annotation assertions.
- **Integration role:** Ensures user override, credential spec, host process annotation, and network namespace path propagation.
- **Risks:** Focused on spec generation only, not runtime execution.
- **Study notes:** Confirms image user is overridden by `RunAsUsername`.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/sandbox_stats.go`
- **Purpose:** Placeholder for sandbox metrics retrieval.
- **Important symbols/config:** `Metrics` returns `ErrNotImplemented`.
- **Dependencies:** containerd metric type, `errdefs`.
- **Integration role:** Declares interface surface while feature is pending.
- **Risks:** Callers must handle unimplemented path.
- **Study notes:** TODO indicates intended use for CRI `SandboxStats` RPC backend.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/sandbox_status.go`
- **Purpose:** Implements sandbox status query and verbose info assembly.
- **Important symbols/config:** `Status`, `toCRISandboxInfo`, `getRuntimeOptions`.
- **Dependencies:** store, container/task info/spec APIs, JSON marshal, typeurl runtime option decode, netns closed check.
- **Integration role:** Read path consumed by CRI status reporting, including detailed debug `Info`.
- **Risks:** Verbose path touches many APIs and can fail on transient task/container errors; assumes metadata/config present.
- **Study notes:** Uses custom `"deleted"` process status when task absent, and intentionally uses actual container image metadata (not current config).

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/sandbox_stop.go`
- **Purpose:** Stops sandbox task and cleans sandbox files, with retries for shim connection-closed errors.
- **Important symbols/config:** `Stop`, `stopSandboxContainerRetryOnConnectionClosed`, `stopSandboxContainer`, `cleanupUnknownSandbox`.
- **Dependencies:** task kill/wait APIs, shim-error classifier, exit handler reuse (`handleSandboxTaskExit`), unknown-exit code.
- **Integration role:** Main stop path before delete/shutdown; coordinates with event-based cleanup model.
- **Risks:** Concurrency between explicit wait/exit handler and event monitor; unknown-state path is complex and timing-sensitive.
- **Study notes:** Deliberately avoids direct `task.Delete` in normal stop; relies on `TaskExit` handling for delete/mark-exit.

### `sources/virtualization-containers/containerd/internal/cri/server/podsandbox/store.go`
- **Purpose:** In-memory sandbox store abstraction.
- **Important symbols/config:** `Store` (`sync.Map`), `Save`, `Get`, `Remove`.
- **Dependencies:** `types.PodSandbox`.
- **Integration role:** Shared state cache used across lifecycle/status/event/recovery paths.
- **Risks:** Type assertion assumes only `*PodSandbox` values are stored; no iteration/query helpers.
- **Study notes:** Minimal API makes state ownership simple but pushes consistency guarantees to callers.

