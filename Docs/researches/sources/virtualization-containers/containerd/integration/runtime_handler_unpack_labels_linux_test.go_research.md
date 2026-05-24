# Research: sources/virtualization-containers/containerd/integration/runtime_handler_unpack_labels_linux_test.go

Source group: `group-028441-879c2066e51b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/integration/release_upgrade_linux_test.go`
- **Purpose:** End-to-end Linux upgrade/restart validation from prior containerd releases (`1.7`, `2.0`) to current, covering pod/container/image/metrics recovery and shim compatibility.
- **Important symbols/config:** `TestUpgrade`, `runUpgradeTestCase*`, scenario builders (`shouldRecoverAllThePodsAfterUpgrade`, `execToExistingContainer`, `shouldManipulateContainersInPodAfterUpgrade`, `shouldAdjustShimVersionDuringRestarting`, etc.), `ctrdProc` lifecycle helpers, generated `config.toml` variants (`previousReleaseCtrdConfig`, `oneSevenCtrdConfig`, default current config).
- **Dependencies:** CRI runtime/image services (`remote.RuntimeService`, `remote.ImageService`), CRI API types, containerd shim/ttrpc clients, namespace helpers, old-release binaries from companion utils file.
- **Integration role:** Central upgrade regression harness; starts old daemon with old shim path, prepares state, stops daemon, optionally rewrites config, starts new daemon, verifies behavior across one or multiple daemon restarts.
- **Risks:** Heavy timing/process sensitivity (`sleep`, readiness polling, 5-minute waits), host-level shim signaling (`SIGKILL`), file-path assumptions for bundle/bootstrap/address, strict assertions may flake under slow CI.
- **Study notes:** `podTCtx` abstracts sandbox/container setup and state-dir checks; shim-version mismatch test specifically validates bootstrap version/address handling across restart and mixed shim generations.

## `sources/virtualization-containers/containerd/integration/release_upgrade_utils_linux_test.go`
- **Purpose:** Fetch latest patch release for a requested major/minor line and download/extract matching Linux binaries.
- **Important symbols/config:** `downloadPreviousLatestReleaseBinary`, `previousReleaseVersion` (via `git ls-remote` + `semver.Sort`), `downloadReleaseBinary` URL template for GitHub release tarballs.
- **Dependencies:** `git` CLI availability, network to GitHub, `archive.Apply` for extraction.
- **Integration role:** Enables upgrade tests to dynamically test against latest prior-line release rather than pinned versions.
- **Risks:** External network/tag format/CLI dependency can make tests non-hermetic.
- **Study notes:** Filters out annotated tag dereference entries (`^{} `) before semver sorting.

## `sources/virtualization-containers/containerd/integration/restart_linux_test.go`
- **Purpose:** Linux-focused restart recovery stress/edge tests.
- **Important symbols/config:** `TestContainerdRestartSandboxRecover` (unknown/notready/ready sandbox state recovery), `TestReload100Pods` (100-pod restart load test using isolated `newCtrdProc` workdir).
- **Dependencies:** Global test helpers (`RestartContainerd`, failpoint injector), CRI runtime service, direct process control with signals.
- **Integration role:** Complements generic restart tests with failpoint-induced unknown-state behavior and scale reload validation.
- **Risks:** Concurrent restart race in unknown-state test; cleanup relies on pod stop/remove correctness.
- **Study notes:** Uses delayed shim `Create` failpoint to force restart during sandbox creation path.

## `sources/virtualization-containers/containerd/integration/restart_test.go`
- **Purpose:** Cross-platform CRI restart consistency test for sandbox/container states and image store recovery.
- **Important symbols/config:** `TestContainerdRestart`, explicit sandbox/container state matrix, optional non-Windows running container in NOTREADY sandbox with shared PID namespace.
- **Dependencies:** CRI runtime/image services, containerd client task APIs (`LoadContainer`, `Task`, `Kill`, `Wait`), image fixtures.
- **Integration role:** Baseline restart correctness for state reconstruction, network/CNI metadata persistence, and post-restart operability (stop/remove).
- **Risks:** Assumes event delivery timing (`waitCh`), network status availability for READY sandboxes, linear search matching by IDs.
- **Study notes:** Includes regression guard for CNI result/IP persistence after restart (linked issue in comments).

## `sources/virtualization-containers/containerd/integration/runtime_handler_test.go`
- **Purpose:** Verify runtime handler propagation in CRI sandbox status/list responses.
- **Important symbols/config:** `TestRuntimeHandler`, uses `PodSandboxConfigWithCleanup`, checks `PodSandboxStatus(...).RuntimeHandler` and first `ListPodSandbox` result.
- **Dependencies:** Global `runtimeHandler` flag and shared `runtimeService`.
- **Integration role:** Ensures CRI metadata reflects chosen runtime path.
- **Risks:** Assumes created sandbox appears at index 0 in list.
- **Study notes:** Empty `--runtime-handler` intentionally maps to default runtime; test validates returned value matches input semantics.

## `sources/virtualization-containers/containerd/integration/runtime_handler_unpack_labels_linux_test.go`
- **Purpose:** Validate runtime-handler-specific unpacking and snapshot label population when switching snapshotters (overlayfs vs erofs).
- **Important symbols/config:** Custom v3 `config.toml` enabling `disable_snapshot_annotations = false`, runtime `runc` uses overlayfs, runtime handler `erofs` uses erofs snapshotter; checks snapshot labels (`TargetRefLabel`, `TargetManifestDigestLabel`, etc.).
- **Dependencies:** containerd introspection API (plugin readiness), snapshot service, CRI runtime/image services, OCI chain ID derivation.
- **Integration role:** Confirms lazy/handler-driven unpack behavior and metadata required by snapshotter workflows.
- **Risks:** Environment-dependent (erofs plugin may be absent/not initialized -> skip), label assertions depend on plugin behavior.
- **Study notes:** Test first proves erofs snapshots do not exist after overlay-only pull, then container creation under `erofs` runtime triggers unpack.

## `sources/virtualization-containers/containerd/integration/sandbox_clean_remove_test.go`
- **Purpose:** Linux sandbox cleanup safety tests, especially IP allocation leakage and stop semantics with incomplete CNI setup.
- **Important symbols/config:** `TestSandboxRemoveWithoutIPLeakage`, `TestSandboxStopWithNilCNIResult`, host-local checkpoint scan under `/var/lib/cni`, failpoint CNI Add/Del injection.
- **Dependencies:** CRI config discovery, runtime service, sandbox verbose info, UNIX namespace unmount, restart helper.
- **Integration role:** Protects against resource leaks and false-hard-failure during teardown edge cases.
- **Risks:** Host CNI implementation assumptions (`host-local`), direct filesystem walk and netns manipulation require privileged/realistic env.
- **Study notes:** Key behavioral contract: if `CNIResult` is nil, teardown errors should be warning-only and `StopPodSandbox` should still succeed.

## `sources/virtualization-containers/containerd/integration/sandbox_clean_remove_windows_test.go`
- **Purpose:** Windows equivalents for sandbox cleanup/IP release plus basic create/start/stop/remove container flow.
- **Important symbols/config:** `getTestImage` (maps Windows build to nanoserver tag), `TestSandboxRemoveWithoutIPLeakage` (azure-vnet IPAM JSON check), `TestCreateContainer` using raw CRI gRPC client.
- **Dependencies:** Windows registry/build constants, `hnsdiag`, azure-vnet ipam state file, raw CRI client helpers.
- **Integration role:** Verifies Windows networking resource lifecycle and direct CRI operation paths.
- **Risks:** Strong environment coupling (specific CNI plugin, local file location, host tooling).
- **Study notes:** IP-in-use detection walks nested JSON pools and checks `InUse` flag for assigned address.

## `sources/virtualization-containers/containerd/integration/sandbox_run_linux_test.go`
- **Purpose:** Validate pod sandbox controller tolerates shim delete failure with retry semantics during removal.
- **Important symbols/config:** `TestPodSandboxController_ShouldBackoffExitEventWhenFail`, shim failpoint `Delete: 1*error(retry)`.
- **Dependencies:** Failpoint runtime handler and injection helper.
- **Integration role:** Small targeted regression test for sandbox exit-event/backoff logic.
- **Risks:** Narrow assertion surface (only absence of hard failure).
- **Study notes:** Sequence is create -> stop -> remove under injected delete error to exercise retry path.

## `sources/virtualization-containers/containerd/integration/sandbox_run_rollback_test.go`
- **Purpose:** Linux rollback/failure-path matrix for `RunPodSandbox` across shim/CNI failures, restart interactions, and leaked-record cleanup.
- **Important symbols/config:** constants for failpoint handler/CNI binary/annotation keys; tests for setup CNI failure, shim start failure, shim delete rollback failure, CNI teardown failure, long-running CNI Add with SIGKILL restart; helpers `injectCNIFailpoint`, `injectShimFailpoint`, `ensureCNIAddRunning`, `sbserverSandboxInfo`.
- **Dependencies:** internal failpoint package/types, raw CRI client, process/env inspection helpers (`PidsOf`, `PidEnvs`), restart helper.
- **Integration role:** Critical resilience coverage for partial sandbox creation and cleanup semantics across crashes/restarts.
- **Risks:** Highly timing-sensitive and environment-sensitive; relies on failpoint binaries and side-channel process inspection.
- **Study notes:** Several tests intentionally require lingering `NOTREADY` sandbox records so explicit cleanup can verify idempotent recovery paths.

## `sources/virtualization-containers/containerd/integration/shim_dial_unix_test.go`
- **Purpose:** Ensure shim dialer fails fast on dead/missing UNIX sockets during restart recovery.
- **Important symbols/config:** `TestFailFastWhenConnectShim`, `testFailFastWhenConnectShim`, `newTestListener`, abstract socket handling (`\x00` prefix), expected errors (`ECONNREFUSED`/`ENOENT`).
- **Dependencies:** ttrpc server/client dial path (`v2shimcli.AnonDialer`), Unix listener unlink behavior.
- **Integration role:** Guards task manager reconnect behavior to prevent hanging on unreachable shim sockets.
- **Risks:** OS/socket semantics differ (abstract socket path only Linux).
- **Study notes:** Explicitly tests two post-shutdown states: stale socket file and removed socket path.

## `sources/virtualization-containers/containerd/integration/truncindex_test.go`
- **Purpose:** Validate truncated-ID lookup across CRI image/sandbox/container operations.
- **Important symbols/config:** `genTruncIndex` (half-length prefix), `TestTruncIndex` exercising status/start/stop/remove/stats/exec/port-forward via truncated IDs.
- **Dependencies:** runtime and image services, BusyBox fixture.
- **Integration role:** Compatibility/usability coverage for partial identifier resolution in CRI API.
- **Risks:** Potential ID-prefix collisions not covered (acknowledged TODO), defers include repeated stop/remove expectations.
- **Study notes:** Includes negative checks after removal to ensure truncated lookup fails once object no longer exists.

## `sources/virtualization-containers/containerd/integration/volume_copy_up_test.go`
- **Purpose:** Verify image-declared volume copy-up behavior and ownership semantics on Linux/Windows.
- **Important symbols/config:** `TestVolumeCopyUp`, `TestVolumeOwnership`, data structs (`containerVolume`, `volumeFile`), `getContainerBindVolumes` parses verbose container info `runtimeSpec.mounts`.
- **Dependencies:** image fixtures (`VolumeCopyUp`, `VolumeOwnership`), CRI exec/status, raw runtime client, OS-specific `getOwnership`.
- **Integration role:** Confirms initial volume content propagation from image and host/container ownership consistency.
- **Risks:** Assumes test image layout and shell tools (`cat`, `stat` or `get_owner.exe`) remain stable.
- **Study notes:** Also validates bidirectional update visibility: container write reflected in host bind source.

## `sources/virtualization-containers/containerd/integration/volume_copy_up_unix_test.go`
- **Purpose:** Unix implementation of host ownership query for volume ownership test.
- **Important symbols/config:** `getOwnership(path)` via `stat -c %u:%g`.
- **Dependencies:** shell + `stat` command availability.
- **Integration role:** OS split helper backing `TestVolumeOwnership`.
- **Risks:** Command execution failure surfaces as test error; output includes trailing newline.
- **Study notes:** Simple helper, no normalization beyond raw command output.

## `sources/virtualization-containers/containerd/integration/volume_copy_up_windows_test.go`
- **Purpose:** Windows implementation of host ownership query.
- **Important symbols/config:** `getOwnership(path)` using `windows.GetNamedSecurityInfo` and owner SID extraction.
- **Dependencies:** Windows ACL APIs.
- **Integration role:** OS split helper backing `TestVolumeOwnership`.
- **Risks:** ACL query permissions may vary by host setup.
- **Study notes:** Returns SID string (not username), matching cross-boundary ownership expectation.

## `sources/virtualization-containers/containerd/integration/windows_device_test.go`
- **Purpose:** Validate Windows container device passthrough for GPU display adapter class.
- **Important symbols/config:** `WithDevice("", "class/<GUID_DEVINTERFACE_DISPLAY_ADAPTER>", "")`, command checks `/Windows/System32/HostDriverStore/FileRepository`, log verification.
- **Dependencies:** Windows runtime, specific host GPU driver exposure behavior, container log parsing helper.
- **Integration role:** Regression guard for Windows CRI device mapping support.
- **Risks:** Host hardware/driver-state dependent; test image noted as TODO (currently BusyBox workaround).
- **Study notes:** Uses container exit polling before log assertion to avoid race.

## `sources/virtualization-containers/containerd/integration/windows_hostprocess_test.go`
- **Purpose:** Broad Windows HostProcess coverage: identity constraints, host command execution, host networking, cross-version image behavior, stats retrieval, args-escaped image handling.
- **Important symbols/config:** `runHostProcess`, user opts (`Local service`, `System`, disallowed `Guest`), `WithWindowsHostProcessContainer`, `WithWindowsHostProcessPod`, `TestArgsEscapedImagesOnWindows`.
- **Dependencies:** Windows OS/version registry checks, pause/args-escaped images, CRI runtime service.
- **Integration role:** Main integration suite for HostProcess semantics and Windows-specific command/argument behavior.
- **Risks:** Environment/version/image availability sensitive; some checks rely on host binaries and DNS/hostname behavior.
- **Study notes:** `runExecAndRemoveContainer` validates `ExecSync` after startup for both explicit and image-default command scenarios.

## `sources/virtualization-containers/containerd/integration/windows_rootfs_size_test.go`
- **Purpose:** Verify Windows `RootfsSizeInBytes` container resource setting is honored.
- **Important symbols/config:** requests 200 GiB via `WithWindowsResources`, runs `dir /-C C:\` inside container, parses “bytes free” line, enforces tolerance (300 MiB).
- **Dependencies:** Windows command output format, pod log collection path, eventual state polling.
- **Integration role:** Ensures CRI-to-runtime plumbed virtual disk sizing works in practice.
- **Risks:** Output parsing brittle to locale/format changes; free-space check indirectly validates configured size.
- **Study notes:** Chooses exited one-shot container path to inspect filesystem capacity via logs rather than interactive exec.

