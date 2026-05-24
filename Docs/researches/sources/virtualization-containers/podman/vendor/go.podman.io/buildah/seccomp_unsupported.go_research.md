# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/seccomp_unsupported.go

Source group: `group-035559-96c3c73e5f80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/run_common.go`
- **Purpose:** Shared RUN execution core for Linux/FreeBSD: runtime launch, stdio/TTY plumbing, network handshake, mount assembly, secret/ssh mount handling, and cleanup.
- **Important symbols/config:** `runUsingRuntime`, `runUsingRuntimeSubproc`, `runUsingRuntimeMain`; mount pipeline (`setupMounts`, `runSetupRunMounts`, `cleanupRunMounts`); file prep (`createResolvConf`, `createHostsFile`, `generateHostname`); identity/env (`configureUIDGID`, `configureEnvironment`); stdio relay (`runCopyStdio*`); `createMountTargets`; `checkExitCodeError`.
- **Dependencies:** OCI spec/generator, `libnetwork` (`etchosts`, `resolvconf`), storage/mount/overlay packages, `sshagent`, SELinux labeling, low-level `unix` polling/signals/FDs.
- **Integration role:** Central orchestration layer used by OS-specific `Run()` implementations; OS files (`run_linux.go`, `run_freebsd.go`) provide platform policies while this file provides execution mechanics.
- **Risks:** High FD/signal/concurrency complexity (poll loop, Wait4 goroutine, kill/deletion ordering); secret env values are injected into process env; mount cleanup robustness is critical to avoid leaked mounts/locks/overlay dirs; hostname sanitization may truncate unexpectedly.
- **Study notes:** Trace lifecycle in order: spec mutation -> mount setup -> subproc start -> optional net sync -> runtime `create/start/state` loop -> stdio drain -> cleanup/deletion.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/run_freebsd.go`
- **Purpose:** FreeBSD-specific `Builder.Run` and namespace/network/mount behavior, including jail/vnet orchestration.
- **Important symbols/config:** `Run`; FreeBSD `procctl`-based `setChildProcess`; `setupNamespaces`/`configureNamespaces`; `runConfigureNetwork`; `runSetupVolumeMounts`; `getCacheMount` (unsupported); `setupCapabilities` (no-op).
- **Dependencies:** `jail` package, FreeBSD `nullfs`, `overlay`, `resolvconf`/`etchosts`, runtime-tools generator.
- **Integration role:** Supplies FreeBSD policy and implementation glue, delegating common runtime subproc/mount mechanics to `run_common.go`.
- **Risks:** Feature gaps vs Linux (no cache mounts/capability wiring); FreeBSD jail/vnet path adds operational complexity; namespace handling is intentionally limited.
- **Study notes:** Compare with Linux file to identify parity gaps (capabilities, cache mounts, seccomp behavior, device handling).

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/run_linux.go`
- **Purpose:** Linux-specific `Builder.Run` path with full namespace/cgroup/device/seccomp/SELinux/hook integration.
- **Important symbols/config:** `Run`; `cdiSetupDevicesInSpec`; `runConfigureNetwork` (supports rootless `pasta`); `setupNamespaces` + ID-map logic; `setupOCIHooks`; `runSetupVolumeMounts` (`z/Z/U/O` option semantics); `setupSpecialMountSpecChanges`; capability helpers.
- **Dependencies:** CDI libs, containers config/hooks/capabilities/chown/seccomp, unshare/idmap, pasta networking, overlay/mount/storage.
- **Integration role:** Main production path on Linux; drives spec enrichment before handing execution to shared `runUsingRuntimeSubproc`.
- **Risks:** Large policy surface (rootless, userns, network, SELinux relabeling, hook execution); mount option side effects (`U` chown, overlay `O`) can mutate host paths; rootless device bind fallback may differ from privileged behavior.
- **Study notes:** Review decision points around isolation modes (`OCI`, `OCI rootless`, `chroot`) and network policy inheritance (`options.ConfigureNetwork` vs builder default).

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/run_unix.go`
- **Purpose:** Darwin stub implementation.
- **Important symbols/config:** `Run`/`setChildProcess` return unsupported errors; `DefaultNamespaceOptions` returns non-host defaults; `getNetworkInterface` returns nil.
- **Dependencies:** Minimal type dependencies only.
- **Integration role:** Build-tag placeholder so package compiles on darwin without runtime support.
- **Risks:** Callers may get runtime “unsupported” failures despite compile-time success.
- **Study notes:** Treat as compatibility shim, not feature implementation.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/run_unsupported.go`
- **Purpose:** Catch-all stub for non-linux/non-darwin/non-freebsd targets.
- **Important symbols/config:** Unsupported `Run`, `setChildProcess`, `DefaultNamespaceOptions`, `getNetworkInterface`.
- **Dependencies:** Minimal.
- **Integration role:** Explicitly prevents silent unsupported behavior on other OSes.
- **Risks:** Same runtime surprise risk as darwin stub.
- **Study notes:** Confirms platform support matrix through build tags.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/scan.go`
- **Purpose:** SBOM scanning orchestration during commit flow using scanner containers and merge strategies.
- **Important symbols/config:** `sbomScan`; `stringSliceReplaceAll`; placeholders `{ROOTFS}`, `{CONTEXT}`, `{OUTPUT}`; per-scan `RunOptions` with bind mounts; output routing to image paths vs local filesystem paths.
- **Dependencies:** `internal/sbom` merge logic, shell command parsing (`go-shellwords`), `Builder.Run`, storage mount lifecycle.
- **Integration role:** Extends commit pipeline with pluggable scanner images/commands and normalized output artifacts.
- **Risks:** Command-template fragility (imperfect shell-redirection detection); scanner command trust/supply-chain concerns; large scan outputs and temp directory lifecycle.
- **Study notes:** Verify merge strategy semantics and whether scanner commands are expected to be deterministic across environments.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/seccomp.go`
- **Purpose:** Linux+seccomp implementation for loading default/custom seccomp profiles.
- **Important symbols/config:** `setupSeccomp`; profile modes: `"unconfined"`, empty (default), explicit profile file path.
- **Dependencies:** `go.podman.io/common/pkg/seccomp`.
- **Integration role:** Called from run paths after capability setup to finalize syscall filtering.
- **Risks:** Invalid profile path/content fails run; default profile generation depends on spec state.
- **Study notes:** Check when `spec.Linux` may be nil in call paths (should be non-nil on Linux runtime specs).

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/seccomp_unsupported.go`
- **Purpose:** Non-seccomp or non-linux fallback that disables seccomp in spec.
- **Important symbols/config:** `setupSeccomp` sets `spec.Linux.Seccomp = nil` when Linux section exists.
- **Dependencies:** Runtime spec types only.
- **Integration role:** Keeps behavior consistent on unsupported builds by stripping filters.
- **Risks:** Security downgrade is silent by design on these builds.
- **Study notes:** Important for cross-build reproducibility expectations.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/selinux.go`
- **Purpose:** Linux SELinux helpers for process/mount labels and stdio pipe labeling.
- **Important symbols/config:** `setupSelinux`; `runLabelStdioPipes`; `selinuxGetEnabled`.
- **Dependencies:** `opencontainers/selinux` and runtime spec generator.
- **Integration role:** Invoked during Linux run setup and stdio pipe creation for correct MLS/MCS contexts.
- **Risks:** Labeling failures can block container start or IO setup; depends on kernel/filesystem SELinux support.
- **Study notes:** Interacts closely with `relabel()` in `run_common.go` and mount option `z/Z` handling in `run_linux.go`.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/selinux_unsupported.go`
- **Purpose:** Non-linux SELinux no-op implementations.
- **Important symbols/config:** `selinuxGetEnabled` false; empty `setupSelinux`; `runLabelStdioPipes` nil.
- **Dependencies:** Minimal.
- **Integration role:** Build-tag compatibility layer.
- **Risks:** None beyond expected lack of labeling on unsupported platforms.
- **Study notes:** Confirms SELinux logic is strictly Linux-gated.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/troubleshooting.md`
- **Purpose:** User-facing operational troubleshooting guide for common Buildah failures.
- **Important symbols/config:** Covers registry config (`registries.conf`), TLS verification flags, shell redirection with `buildah run`, `~` expansion behavior, rootless + NFS limitations, rootless + overlay/fuse-overlayfs guidance.
- **Dependencies:** External tooling/config ecosystem (`containers-common`, registries, storage drivers).
- **Integration role:** Documentation complement to runtime/build behaviors that often surface in support incidents.
- **Risks:** Advice can drift if defaults/flags change upstream.
- **Study notes:** Map each documented symptom to code paths (network/registry resolution, run command parsing expectations, storage backend constraints).

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/unmount.go`
- **Purpose:** Unmount build container rootfs and persist builder state.
- **Important symbols/config:** `Builder.Unmount` calls `store.Unmount`, clears `b.MountPoint`, then `b.Save()`.
- **Dependencies:** storage backend and builder state persistence.
- **Integration role:** Core lifecycle primitive used by run/scan and other temporary mount workflows.
- **Risks:** Failure after unmount but before save can leave in-memory vs persisted state divergence.
- **Study notes:** Check callers for deferred cleanup patterns and error handling on unmount/save failures.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/util.go`
- **Purpose:** Cross-cutting helpers: reexec init, history/map conversions, registry policy checks, SELinux label reservation, container identification, directory copy via tar stream.
- **Important symbols/config:** `InitReexec`; `convertStorageIDMaps`/`convertRuntimeIDMaps`; `isRegistryBlocked`/`isReferenceBlocked`; `ReserveSELinuxLabels`; `IsContainer`; `extractWithTar`.
- **Dependencies:** image reference/registries libraries, storage, SELinux APIs, copier, reexec.
- **Integration role:** Utility substrate used across builder creation, run/mount handling, and image/reference policy checks.
- **Risks:** Registry policy checks depend on external config parse correctness; concurrent copy pipeline in `extractWithTar` requires both goroutines to complete cleanly.
- **Study notes:** `extractWithTar` is reused by volume initialization in `run_common.go`, so copy semantics matter for built-in volume behavior.

