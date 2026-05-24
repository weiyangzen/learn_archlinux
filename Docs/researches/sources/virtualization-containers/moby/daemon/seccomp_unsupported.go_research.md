# Research: sources/virtualization-containers/moby/daemon/seccomp_unsupported.go

Source group: `group-032388-8f94edd337e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/rename.go`
- **Purpose:** Implements `Daemon.ContainerRename(oldName, newName)` with transactional-ish rename of container name, linked aliases, on-disk metadata, sandbox name, and endpoint DNS names.
- **Key symbols/config:** `reserveName/releaseName`, `linkIndex`, `containersReplica`, `CheckpointTo`, sandbox `sb.Rename`, endpoint `UpdateDNSNames`, `buildEndpointDNSNames`.
- **Dependencies/integration:** Ties together container state store, libnetwork sandbox/endpoint APIs, daemon event stream (`events.ActionRename`), and rollback defers.
- **Risks/study notes:** Multiple deferred rollbacks make control flow subtle; rollback uses `context.WithoutCancel` in some paths; partial failures across name store vs network layer are possible if rollback itself fails (logged, not surfaced).

## `sources/virtualization-containers/moby/daemon/resize.go`
- **Purpose:** Resizes TTY for container main process (`ContainerResize`) and exec process (`ContainerExecResize`).
- **Key symbols/config:** `GetRunningTask().Resize`, `getExecConfig`, `ec.Started` channel, hardcoded `10s` timeout.
- **Dependencies/integration:** Uses containerd task/process resize and emits `events.ActionResize` for container-level resize.
- **Risks/study notes:** Exec resize timeout is fixed (explicit TODO); `context.WithoutCancel` means resize call continues even if caller cancels.

## `sources/virtualization-containers/moby/daemon/resize_test.go`
- **Purpose:** Validates exec resize behavior: missing exec ID, success path, and timeout path.
- **Key symbols/config:** `container.NewExecStore`, mock `Process.Resize`, `ec.Started` signaling.
- **Dependencies/integration:** Unit-level checks around `ContainerExecResize`.
- **Risks/study notes:** Timeout test intentionally waits full 10s (not ideal for unit speed; TODO acknowledges this).

## `sources/virtualization-containers/moby/daemon/restart.go`
- **Purpose:** Public restart API plus internal stop-then-start flow.
- **Key symbols/config:** `ContainerRestart`, `containerRestart`, isolation selection (`HostConfig.Isolation` vs daemon default), `HasBeenManuallyRestarted`.
- **Dependencies/integration:** Uses `containerStop`, `containerStart`, mount optimization for non-HyperV, emits `events.ActionRestart`.
- **Risks/study notes:** Restart is made non-cancelable (`WithoutCancel`), so caller cancellation won’t interrupt stop/start sequence.

## `sources/virtualization-containers/moby/daemon/runtime_unix.go`
- **Purpose:** Runtime registration/resolution for non-Windows, including stock runtimes, custom path/type runtimes, wrapper script generation for runtime args, and runtime-name validation.
- **Key symbols/config:** `shimConfig`, `runtimes`, `setupRuntimes`, `wrapRuntime`, `isPermissibleC8dRuntimeName`, `defaultV2ShimConfig` (runc opts, systemd cgroup, no-pivot), optional runtime `Features`.
- **Dependencies/integration:** Integrates daemon config, containerd shim/runtime naming rules, `shimopts.Generate` for typed options, atomic script writes.
- **Risks/study notes:** Security-sensitive runtime-name filtering blocks absolute/slash names; wrapper scripts are generated shell snippets (arg handling/quoting concerns worth auditing); `initRuntimesDir` removes and recreates scripts dir.

## `sources/virtualization-containers/moby/daemon/runtime_unix_test.go`
- **Purpose:** Thoroughly tests runtime config validation, runtime lookup behavior, preflight checks, and wrapper script stability across config reloads.
- **Key symbols/config:** `TestSetupRuntimes`, `TestGetRuntime`, `TestGetRuntime_PreflightCheck`, `TestRuntimeWrapping`.
- **Dependencies/integration:** Exercises option decoding (`runcoptions`, `runtimeoptions`), implicit vs explicit runtime precedence, and filesystem wrapper persistence.
- **Risks/study notes:** Good coverage of invalid combinations and edge names; confirms wrappers are not mutated/deleted on reload to protect running containers.

## `sources/virtualization-containers/moby/daemon/runtime_windows.go`
- **Purpose:** Windows stub for runtime setup APIs.
- **Key symbols/config:** `runtimes.Get` returns “not implemented”; setup/init are no-ops.
- **Dependencies/integration:** Satisfies cross-platform compile surface.
- **Risks/study notes:** Intentional placeholder; runtime selection behavior is handled elsewhere on Windows paths.

## `sources/virtualization-containers/moby/daemon/seccomp_linux.go`
- **Purpose:** Linux seccomp spec option builder (`WithSeccomp`).
- **Key symbols/config:** `supportsSeccomp=true`, container profile precedence, privileged behavior, daemon default profile fallback, kernel capability check via `RawSysInfo().Seccomp`.
- **Dependencies/integration:** Uses `moby/profiles/seccomp` helpers to load default/custom profiles into OCI spec.
- **Risks/study notes:** Privileged containers are effectively unconfined unless explicit profile provided; code mutates `c.SeccompProfile` when kernel seccomp unavailable.

## `sources/virtualization-containers/moby/daemon/seccomp_linux_test.go`
- **Purpose:** Table tests for seccomp decision matrix.
- **Key symbols/config:** Cases cover unconfined/default/custom, privileged/non-privileged, daemon profile precedence, seccomp-disabled kernel errors.
- **Dependencies/integration:** Compares resulting OCI specs.
- **Risks/study notes:** Documents behavior change for privileged+custom profile (referenced PR).

## `sources/virtualization-containers/moby/daemon/seccomp_unsupported.go`
- **Purpose:** Non-Linux no-op seccomp integration.
- **Key symbols/config:** `supportsSeccomp=false`, `WithSeccomp` returns nil-effect spec opt.
- **Dependencies/integration:** Platform guard.
- **Risks/study notes:** Expected: seccomp not applied outside Linux.

## `sources/virtualization-containers/moby/daemon/secrets.go`
- **Purpose:** Assigns secret references to container metadata.
- **Key symbols/config:** `SetContainerSecretReferences`.
- **Dependencies/integration:** Uses `GetContainer`; sets `c.SecretReferences`.
- **Risks/study notes:** No locking/checkpointing in this snippet; persistence/concurrency behavior depends on surrounding container model.

## `sources/virtualization-containers/moby/daemon/start.go`
- **Purpose:** Main container start pipeline and cleanup routine.
- **Key symbols/config:** `validateState`, `ContainerStart`, `containerStart`, deferred failure rollback, checkpoint restrictions, `AutoRemove`, `initializeNetworking`, `setupMounts`, OCI spec creation, containerd `ReplaceContainer/NewTask/Start`, health monitor, metrics/OTel.
- **Dependencies/integration:** Central orchestration across storage, networking, runtime selection, containerd, events, and persistent state.
- **Risks/study notes:** Complex defer stack with lock management and side effects; mixes `TODO` and `WithoutCancel` contexts to avoid cleanup hangs; failure paths must remain consistent to prevent leaked resources.

## `sources/virtualization-containers/moby/daemon/start_linux.go`
- **Purpose:** Linux-specific post-task-create initialization before start.
- **Key symbols/config:** `initializeCreatedTask`; sandbox key set to task netns path when runtime created new netns; `allocateNetwork` in daemon netns helper.
- **Dependencies/integration:** Bridges container task PID/netns with libnetwork sandbox state.
- **Risks/study notes:** Netns/sandbox lookup failures are wrapped as system/setup-networking errors.

## `sources/virtualization-containers/moby/daemon/start_notlinux.go`
- **Purpose:** Non-Linux no-op for `initializeCreatedTask`.
- **Dependencies/integration:** Keeps cross-platform start flow uniform.
- **Risks/study notes:** Platform-specific network/task init omitted intentionally.

## `sources/virtualization-containers/moby/daemon/start_unix.go`
- **Purpose:** Unix runtime/shim option resolution for task creation.
- **Key symbols/config:** `getLibcontainerdCreateOptions`; defaults missing runtime from daemon config and checkpoints change.
- **Dependencies/integration:** Uses `daemonCfg.Runtimes.Get`.
- **Risks/study notes:** Side-effecting default runtime assignment during start.

## `sources/virtualization-containers/moby/daemon/start_windows.go`
- **Purpose:** Windows runtime name resolution.
- **Key symbols/config:** Uses `daemonCfg.DefaultRuntime` else containerd `defaults.DefaultRuntime`.
- **Dependencies/integration:** Returns runtime name with nil create options.
- **Risks/study notes:** Persists runtime assignment similarly to Unix path.

## `sources/virtualization-containers/moby/daemon/stats.go`
- **Purpose:** Streaming/non-streaming container stats API handling and sampling logic.
- **Key symbols/config:** `ContainerStats`, `subscribeToContainerStats`, `GetContainerStats`, OneShot vs Stream, `PreRead/PreCPUStats` population.
- **Dependencies/integration:** Relies on `statsCollector`, per-container low-level `stats()` and network/system CPU augmentation.
- **Risks/study notes:** Type assertion from `chan any` can fail; non-running/restarting paths return empty minimal stats by design.

## `sources/virtualization-containers/moby/daemon/stats_collector.go`
- **Purpose:** Initializes periodic stats collector and caches machine memory on Linux.
- **Key symbols/config:** `newStatsCollector(interval)`, `daemon.machineMemory`.
- **Dependencies/integration:** Uses `meminfo.Read` and `stats.NewCollector(...).Run()`.
- **Risks/study notes:** Background goroutine lifecycle depends on collector internals.

## `sources/virtualization-containers/moby/daemon/stats_unix.go`
- **Purpose:** Unix stats collection and mapping from containerd cgroup v1/v2 metrics into Docker API stats.
- **Key symbols/config:** `stats`, `statsV1`, `statsV2`, `getNetworkSandboxID`, `getNetworkStats`, `/proc/stat` parsing for system CPU.
- **Dependencies/integration:** containerd task stats + libnetwork sandbox stats + host `/proc/stat`.
- **Risks/study notes:** Extensive field mapping differences between cgroup v1/v2; network stack reuse traversal can fail on missing linked container; `/proc/stat` parser assumes cpu lines are first.

## `sources/virtualization-containers/moby/daemon/stats_unix_test.go`
- **Purpose:** Verifies `/proc/stat` parser totals and CPU count.
- **Key symbols/config:** embedded `testdata/stat`, `readSystemCPUUsage`.
- **Dependencies/integration:** Unit-only parser validation.
- **Risks/study notes:** Narrow test scope (single fixture).

## `sources/virtualization-containers/moby/daemon/stats_windows.go`
- **Purpose:** Windows stats mapping from HCS/containerd summary into Docker API stats.
- **Key symbols/config:** CPU/memory/storage/network mapping, `platform.NumProcs`.
- **Dependencies/integration:** Uses HCS stats branch from task stats; network/system CPU helper methods become no-ops.
- **Risks/study notes:** Windows semantics differ (100ns units, working set terminology).

## `sources/virtualization-containers/moby/daemon/stop.go`
- **Purpose:** Graceful stop with optional signal/timeout override and kill fallback.
- **Key symbols/config:** `ContainerStop`, `containerStop`, `killPossiblyDeadProcess`, wait on `WaitConditionNotRunning`, negative timeout = wait forever.
- **Dependencies/integration:** Uses container state wait channels, daemon kill path, event logging.
- **Risks/study notes:** Uses `WithoutCancel` to make stop non-cancelable; when initial signal send fails, behavior shifts to short wait then force path.

## `sources/virtualization-containers/moby/daemon/top_unix.go`
- **Purpose:** Implements `docker top` on Unix via host `ps` and filtering by container PIDs.
- **Key symbols/config:** `validatePSArgs` (only `pid=PID...` override allowed), ASCII-only field parsing, `parsePSOutput`, `psPidsArg`.
- **Dependencies/integration:** Task PID listing from containerd + external `ps` command + event logging.
- **Risks/study notes:** Shell-like arg splitting is simple (`strings.Split`); fallback runs `ps` without `-q` when incompatible flags used; unicode whitespace intentionally rejected.

## `sources/virtualization-containers/moby/daemon/top_unix_test.go`
- **Purpose:** Tests `ps` arg validation edge cases and output parsing robustness.
- **Key symbols/config:** unicode whitespace cases, missing PID header detection.
- **Dependencies/integration:** Guards prior bug around unicode whitespace/tokenization.
- **Risks/study notes:** Test includes known permissiveness (`FIXME` comment).

## `sources/virtualization-containers/moby/daemon/top_windows.go`
- **Purpose:** Windows implementation of `docker top` using task summary, not `ps`.
- **Key symbols/config:** Rejects `psArgs`, returns columns `Name/PID/CPU/Private Working Set`, CPU formatted as elapsed time.
- **Dependencies/integration:** Uses `task.Summary` and Windows-oriented memory units.
- **Risks/study notes:** Semantics intentionally non-equivalent to Linux `ps` output.

## `sources/virtualization-containers/moby/daemon/unpause.go`
- **Purpose:** Resumes paused container task.
- **Key symbols/config:** `ContainerUnpause`, `containerUnpause`, `tsk.Resume`, state flag updates, health monitor update, checkpoint.
- **Dependencies/integration:** Container state machine + event stream.
- **Risks/study notes:** Returns plain `fmt.Errorf` errors (not errdefs-classified here).

## `sources/virtualization-containers/moby/daemon/update.go`
- **Purpose:** Updates container host config and running task resources.
- **Key symbols/config:** `ContainerUpdate`, `update`, host config validation, rollback via `restoreConfig`, `tsk.UpdateResources`.
- **Dependencies/integration:** Uses daemon setting verifier, container checkpointing, restart-policy monitor updates, containerd resource update.
- **Risks/study notes:** Rollback only restores stored host config; runtime resource update failures are surfaced after metadata was already checkpointed (then restored best-effort).

## `sources/virtualization-containers/moby/daemon/update_linux.go`
- **Purpose:** Converts Docker resource config to containerd/OCI Linux resource struct.
- **Key symbols/config:** `toContainerdResources`, blkio weight, CPU shares/quota/period/nanocpus mapping, memory/swap/reservation, PID limit.
- **Dependencies/integration:** Feeds `tsk.UpdateResources`.
- **Risks/study notes:** Conversion precedence (NanoCPUs vs explicit quota/period) is important for behavior predictability.

## `sources/virtualization-containers/moby/daemon/update_linux_test.go`
- **Purpose:** Ensures empty resource input yields unset/default containerd resources.
- **Dependencies/integration:** Minimal sanity test for converter baseline.
- **Risks/study notes:** Very limited coverage of non-default mappings.

## `sources/virtualization-containers/moby/daemon/update_windows.go`
- **Purpose:** Windows no-op resource conversion.
- **Key symbols/config:** `toContainerdResources` returns `nil`.
- **Dependencies/integration:** Signals unsupported update behavior in this layer.
- **Risks/study notes:** Callers must tolerate nil resources on Windows.

## `sources/virtualization-containers/moby/daemon/volumes.go`
- **Purpose:** Mount-point registration, resolution, replacement, and volume wrapper abstractions.
- **Key symbols/config:** `registerMountPoints`, `sortMounts`, `lazyInitializeVolume`, `volumeWrapper`, support for bind/volume/tmpfs/image mounts, `validateBindDaemonRoot`, per-destination override order.
- **Dependencies/integration:** Coordinates container mount config, volume service, image service layer mounts, and legacy `VolumesFrom`.
- **Risks/study notes:** High-complexity precedence/cleanup logic; external plugin calls intentionally unlocked; image-mount layers introduce extra lifecycle and cleanup requirements.

## `sources/virtualization-containers/moby/daemon/volumes_linux.go`
- **Purpose:** Linux guardrail for bind mounts touching daemon root path.
- **Key symbols/config:** `validateBindDaemonRoot`; requires `rslave`/`rshared` (or auto-fix when unspecified) for daemon-root-related sources.
- **Dependencies/integration:** Used during mount registration to avoid daemon mount leaks/locks.
- **Risks/study notes:** Prefix-based path checks may deserve scrutiny for path normalization/symlink edge cases.

## `sources/virtualization-containers/moby/daemon/volumes_linux_test.go`
- **Purpose:** Tests daemon-root propagation validation matrix.
- **Key symbols/config:** Cases for nil/empty/private/shared variants and multiple source-root relationships.
- **Dependencies/integration:** Verifies `needsProp` auto-adjust behavior and invalid propagation errors.
- **Risks/study notes:** One test label says `rshared` but value appears `rslave` (likely copy/paste typo in test case description/value).

## `sources/virtualization-containers/moby/daemon/volumes_unit_test.go`
- **Purpose:** Tests parser behavior for `VolumesFrom` specs.
- **Key symbols/config:** Validates default mode `rw`, explicit `rw/ro`, invalid modes.
- **Dependencies/integration:** Protects compatibility with legacy `--volumes-from` syntax.
- **Risks/study notes:** Focused parsing test only.

## `sources/virtualization-containers/moby/daemon/volumes_unix.go`
- **Purpose:** Unix mount setup execution path used during container start.
- **Key symbols/config:** `setupMounts`, tmpfs exclusion handling, lazy volume init, daemon-shutdown socket guard, mount option conflict checks, network mount ownership fixups, cleanup composite.
- **Dependencies/integration:** Calls mountpoint `Setup`, integrates id-mapping, logs mount events, merges network mounts and sorted regular mounts.
- **Risks/study notes:** Many mutable mount flags; conflict checks prevent contradictory read-only options; uses repository-prefix check before `chown` network files.

## `sources/virtualization-containers/moby/daemon/volumes_windows.go`
- **Purpose:** Windows mount setup path and platform no-ops.
- **Key symbols/config:** `setupMounts`, no-op `setBindModeIfNull`, no-op `validateBindDaemonRoot`.
- **Dependencies/integration:** Similar flow to Unix but simpler identity/propagation handling.
- **Risks/study notes:** BUGBUG notes indicate desired future shift to runtime-spec mount output.

## `sources/virtualization-containers/moby/daemon/wait.go`
- **Purpose:** API to wait for container state conditions.
- **Key symbols/config:** `ContainerWait(ctx, name, condition)` returns state wait channel.
- **Dependencies/integration:** Thin wrapper around `cntr.State.Wait`.
- **Risks/study notes:** Behavior/error semantics delegated to state subsystem.

## `sources/virtualization-containers/moby/daemon/workdir.go`
- **Purpose:** Creates container working directory (builder-facing optimization/fix path).
- **Key symbols/config:** `ContainerCreateWorkdir`, mount/unmount wrapper around `SetupWorkingDirectory`.
- **Dependencies/integration:** Uses daemon mount lifecycle and id-mapped root ownership.
- **Risks/study notes:** Straightforward but depends on mount success and cleanup reliability.

