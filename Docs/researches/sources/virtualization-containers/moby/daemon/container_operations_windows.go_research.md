# Research: sources/virtualization-containers/moby/daemon/container_operations_windows.go

Source group: `group-032385-57e30f9b2ba3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/apparmor_default.go`
- **Purpose:** Linux default AppArmor profile selection/loading (`docker-default`).
- **Important symbols/config:** `unconfinedAppArmorProfile`, `defaultAppArmorProfile`, `DefaultApparmorProfile()`, `loadDefaultAppArmorProfileIfMissing()`, `installDefaultAppArmorProfile()`, `defaultAppArmorProfileSupported()`.
- **Dependencies:** `daemon/internal/rootless`, `github.com/moby/profiles/apparmor`.
- **Integration role:** Used during daemon startup and container security-option resolution.
- **Risks & study notes:** Detached netns disables support (security feature silently unavailable); detached-netns checks are duplicated with other AppArmor helpers.

### `sources/virtualization-containers/moby/daemon/apparmor_default_unsupported.go`
- **Purpose:** Non-Linux no-op stubs.
- **Important symbols/config:** Returns empty profile / `nil` for install/load helpers.
- **Dependencies:** Build tag `!linux`.
- **Integration role:** Keeps cross-platform call sites simple.
- **Risks & study notes:** Easy to miss behavior differences when testing on non-Linux.

### `sources/virtualization-containers/moby/daemon/apparmor_linux.go`
- **Purpose:** Host AppArmor capability/accessibility check.
- **Important symbols/config:** `appArmorSupported()` blocks support for detached rootless netns.
- **Dependencies:** `containerd/pkg/apparmor`, `daemon/internal/rootless`.
- **Integration role:** Base capability gate for default profile logic.
- **Risks & study notes:** Runtime behavior depends on rootless networking topology, not just kernel/AppArmor availability.

### `sources/virtualization-containers/moby/daemon/apparmor_unsupported.go`
- **Purpose:** Non-Linux fallback for `appArmorSupported`.
- **Important symbols/config:** Always `false`.
- **Dependencies:** Build tag `!linux`.
- **Integration role:** Prevents Linux-only security path usage elsewhere.
- **Risks & study notes:** None beyond expected feature absence.

### `sources/virtualization-containers/moby/daemon/archive.go`
- **Purpose:** Public container copy/stat/extract API wrappers with error translation.
- **Important symbols/config:** `ContainerStatPath`, `ContainerArchivePath`, `ContainerExtractToDir`.
- **Dependencies:** `GetContainer`, container-specific archive helpers, `errdefs`, `containerd/errdefs`.
- **Integration role:** API boundary from daemon to lower-level FS operations.
- **Risks & study notes:** TODOs note incomplete error typing audit; behavior depends on lower-level typed errors.

### `sources/virtualization-containers/moby/daemon/archive_tarcopyoptions.go`
- **Purpose:** Default tar extract options for copy API.
- **Important symbols/config:** `defaultTarCopyOptions()` sets `NoOverwriteDirNonDir` and `IDMap`.
- **Dependencies:** `github.com/moby/go-archive`.
- **Integration role:** Shared option builder for extract paths.
- **Risks & study notes:** UID/GID handling differs if `copyUIDGID` path is used.

### `sources/virtualization-containers/moby/daemon/archive_tarcopyoptions_unix.go`
- **Purpose:** Unix tar extract ownership logic based on container `Config.User`.
- **Important symbols/config:** `tarCopyOptions`, `getUIDGID`, `lookupUser`, `lookupGID`, `getIDOrName`.
- **Dependencies:** `moby/sys/user`, `errdefs`, container config.
- **Integration role:** Ensures `docker cp` extraction ownership matches runtime user semantics.
- **Risks & study notes:** Best-effort UID lookup fallback (UID with missing passwd entry) intentionally mirrors `docker run`; validate edge cases around user/group parsing.

### `sources/virtualization-containers/moby/daemon/archive_unix.go`
- **Purpose:** Unix implementations for stat/tar/extract in container filesystems.
- **Important symbols/config:** `containerStatPath`, `containerArchivePath`, `containerExtractToDir`, `checkWritablePath`.
- **Dependencies:** `openContainerFS`, `go-archive`, compression, volume mount parser, `errdefs`.
- **Integration role:** Core backend for `docker cp`/archive APIs on Unix.
- **Risks & study notes:** Container lock held until returned archive stream closes; extraction protects against running decompression binaries from container FS.

### `sources/virtualization-containers/moby/daemon/archive_windows.go`
- **Purpose:** Windows implementations for container stat/copy/extract.
- **Important symbols/config:** Uses mount/unmount lifecycle, `isOnlineFSOperationPermitted`, `containerCopy`.
- **Dependencies:** `chrootarchive`, volume attach/detach, Windows path handling.
- **Integration role:** Windows-specific counterpart of Unix archive operations.
- **Risks & study notes:** `copyUIDGID` ignored on Windows; writable-path checks are TODO; running Hyper-V containers block online FS operations.

### `sources/virtualization-containers/moby/daemon/attach.go`
- **Purpose:** Container attach/log streaming and raw stream attach logic.
- **Important symbols/config:** `ContainerAttach`, `ContainerAttachRaw`, `containerAttach`.
- **Dependencies:** stream config, stdcopy mux, logger read APIs, term detach key parsing.
- **Integration role:** Implements `docker attach` semantics (logs + live IO).
- **Risks & study notes:** Attach errors may be printed to client streams rather than returned from outer call; stream-close and cancel behavior is subtle.

### `sources/virtualization-containers/moby/daemon/auth.go`
- **Purpose:** Registry credential validation pass-through.
- **Important symbols/config:** `AuthenticateToRegistry`.
- **Dependencies:** registry service, Docker user-agent helper.
- **Integration role:** Backend for auth endpoints/CLI login checks.
- **Risks & study notes:** Thin wrapper; correctness mainly in registry service.

### `sources/virtualization-containers/moby/daemon/build.go`
- **Purpose:** BuildKit callback hooks for image event logging.
- **Important symbols/config:** `ImageExportedByBuildkit`, `ImageNamedByBuildkit`.
- **Dependencies:** image service, event types, OCI descriptors.
- **Integration role:** Preserves image create/tag events when BuildKit bypasses classic image service paths.
- **Risks & study notes:** Watch for duplicate/missing events when storage backend behavior changes.

### `sources/virtualization-containers/moby/daemon/cdi.go`
- **Purpose:** CDI device-driver registration, cache creation, injection, and listing.
- **Important symbols/config:** `RegisterCDIDriver`, `newCDIDeviceDriver`, `createCDICache`, `injectCDIDevices`, `listDevices`.
- **Dependencies:** CNCF CDI cache, daemon device-driver registration, daemon config/system device info.
- **Integration role:** Enables `DeviceRequest` handling for CDI-qualified device IDs.
- **Risks & study notes:** Startup won’t fail on CDI init errors (deferred to request time); warnings are aggregated and surfaced in device listing.

### `sources/virtualization-containers/moby/daemon/changes.go`
- **Purpose:** Container filesystem diff listing.
- **Important symbols/config:** `ContainerChanges`.
- **Dependencies:** image service `Changes`, metrics.
- **Integration role:** Backend for `docker diff`.
- **Risks & study notes:** Windows explicitly rejects running-container diff.

### `sources/virtualization-containers/moby/daemon/checkpoint.go`
- **Purpose:** Checkpoint create/delete/list and checkpoint directory management.
- **Important symbols/config:** `getCheckpointDir`, `CheckpointCreate`, `CheckpointDelete`, `CheckpointList`.
- **Dependencies:** running task checkpoint API, name pattern validators, filesystem ops, events.
- **Integration role:** CRIU checkpoint lifecycle.
- **Risks & study notes:** Directory handling and ID validation behavior differ across create/delete/list flows; cleanup on checkpoint failure is explicit.

### `sources/virtualization-containers/moby/daemon/cluster.go`
- **Purpose:** Local interfaces abstracting swarm cluster/network capabilities.
- **Important symbols/config:** `Cluster`, `ClusterStatus`, `NetworkManager`.
- **Dependencies:** libnetwork cluster event type, daemon network filter types.
- **Integration role:** Decouples daemon from concrete cluster implementation.
- **Risks & study notes:** Interface evolution can break downstream implementations.

### `sources/virtualization-containers/moby/daemon/commit.go`
- **Purpose:** Commit container to image and merge config defaults.
- **Important symbols/config:** `merge`, `CreateImageFromContainer`.
- **Dependencies:** dockerfile config builder, image service commit/tag, metrics/events, conflict/validation errors.
- **Integration role:** Implements `docker commit`.
- **Risks & study notes:** `merge` mutates provided config; pause/unpause is best-effort; Windows blocks commit on running containers.

### `sources/virtualization-containers/moby/daemon/configs.go`
- **Purpose:** Attach swarm config references to a container.
- **Important symbols/config:** `SetContainerConfigReferences`.
- **Dependencies:** container lookup, swarm config refs.
- **Integration role:** Part of swarm config injection lifecycle.
- **Risks & study notes:** Appends without dedup; repeated calls can accumulate duplicates.

### `sources/virtualization-containers/moby/daemon/container.go`
- **Purpose:** Core container lookup/registration/construction and config validation helpers.
- **Important symbols/config:** `GetContainer`, `register`, `newContainer`, `GetByName`, `verifyContainerSettings`, `validate*`, `translateWorkingDir`.
- **Dependencies:** container stores/replica DB, mount parser, caps normalization, signal parser, host/platform checks.
- **Integration role:** Foundational routines used by create/start/update flows.
- **Risks & study notes:** Known non-atomic registration TODO (store add vs checkpoint write); prefix/name resolution races between live store and replica are acknowledged.

### `sources/virtualization-containers/moby/daemon/container_linux.go`
- **Purpose:** Persist derived AppArmor profile into container config on Unix.
- **Important symbols/config:** `saveAppArmorConfig`.
- **Dependencies:** daemon sysinfo AppArmor flag, security-opt parsing.
- **Integration role:** Applies default/unconfined profile policy before runtime.
- **Risks & study notes:** Resets profile then re-derives; behavior depends on `HostConfig.SecurityOpt` parsing correctness.

### `sources/virtualization-containers/moby/daemon/container_operations.go`
- **Purpose:** Cross-platform container networking operations (sandbox opts, connect/disconnect, endpoint validation).
- **Important symbols/config:** `buildSandboxOptions`, `connectToNetwork`, `disconnectFromNetwork`, `updateNetworkConfig`, `validateEndpointSettings`, `normalizeEndpointIPAMConfig`, `releaseNetwork`.
- **Dependencies:** libnetwork controller/sandbox/endpoint APIs, cluster provider attach/detach, OTel tracing, daemon config.
- **Integration role:** Central network lifecycle during create/start/connect/disconnect/restore.
- **Risks & study notes:** Many rollback/cleanup branches and compatibility shims; swarm attach retry logic indicates known race windows.

### `sources/virtualization-containers/moby/daemon/container_operations_test.go`
- **Purpose:** Unit tests for DNS-name ordering and endpoint IPAM validation behavior.
- **Important symbols/config:** `TestDNSNamesOrder`, `TestEndpointIPAMInfoWithOutOfRangeAddrs`, `TestEndpointIPAMConfigWithInvalidConfig`.
- **Dependencies:** libnetwork JSON unmarshal helper, netip/cidr parsing.
- **Integration role:** Guards behavior-critical naming/IP validation semantics.
- **Risks & study notes:** Good reference for expected validation error strings and normalization rules.

### `sources/virtualization-containers/moby/daemon/container_operations_unix.go`
- **Purpose:** Unix-specific networking/linking, IPC/secret dir setup, process kill, sandbox platform options.
- **Important symbols/config:** `addLegacyLinks`, `setupIPCDirs`, `setupSecretDir`, `remountSecretDir`, `killProcessDirectly`, `buildSandboxPlatformOptions`.
- **Dependencies:** libnetwork bridge/link logic, tmpfs/mount/userns/SELinux tooling, dependency stores for secrets/configs.
- **Integration role:** OS-specific pieces used by create/start/network flows.
- **Risks & study notes:** Legacy link behavior is feature-flagged/deprecated; secret tmpfs remount has retry for EBUSY race; multiple filesystem side effects require robust cleanup.

### `sources/virtualization-containers/moby/daemon/container_operations_windows.go`
- **Purpose:** Windows-specific container op stubs and config/secret directory setup.
- **Important symbols/config:** `setupConfigDir`, `setupSecretDir`, `initializeNetworkingPaths`, `enableIPOnPredefinedNetwork`, `serviceDiscoveryOnDefaultNetwork`.
- **Dependencies:** Windows ACL helpers, dependency stores, HNS endpoint metadata.
- **Integration role:** Platform adaptation for features not shared with Unix.
- **Risks & study notes:** Several TODO/FIXME no-op paths (volumes, kill, links) show incomplete parity.

### `sources/virtualization-containers/moby/daemon/container_unix_test.go`
- **Purpose:** Validates warnings for host-network + published ports on Unix.
- **Important symbols/config:** `TestContainerWarningHostAndPublishPorts`.
- **Dependencies:** `verifyContainerSettings`.
- **Integration role:** Prevents regression in warning-level UX validation.
- **Risks & study notes:** Confirms warning (not hard error) behavior.

### `sources/virtualization-containers/moby/daemon/container_windows.go`
- **Purpose:** Windows no-op AppArmor save.
- **Important symbols/config:** `saveAppArmorConfig` returns `nil`.
- **Dependencies:** Windows build context.
- **Integration role:** Satisfies cross-platform interface expectations.
- **Risks & study notes:** None; intentional no-op.

### `sources/virtualization-containers/moby/daemon/containerfs_linux.go`
- **Purpose:** Isolated container filesystem view abstraction via mount namespace + switch-root.
- **Important symbols/config:** `containerFSView`, `openContainerFS`, `RunInFS`, `GoInFS`, `Close`, `Stat`, `createIfNotExists`, `makeMountRRO`.
- **Dependencies:** daemon mount/setup logic, unshare, mounttree, os.Root, unix mount attrs, symlink-scope utilities.
- **Integration role:** Secure substrate for filesystem operations like copy/stat/extract.
- **Risks & study notes:** Security-sensitive TOCTOU/symlink hardening is central; lifecycle correctness (close/unmount/finalizer) is critical to avoid resource leaks.

### `sources/virtualization-containers/moby/daemon/containerfs_linux_test.go`
- **Purpose:** Tests helper that creates file/dir targets idempotently within scoped root.
- **Important symbols/config:** `TestCreateIfNotExists`.
- **Dependencies:** `os.OpenRoot`, temp dirs.
- **Integration role:** Guards low-level primitive used during mount target prep.
- **Risks & study notes:** Focused coverage; no symlink-attack test coverage here.

### `sources/virtualization-containers/moby/daemon/content.go`
- **Purpose:** Local content store + namespaced wrappers for content/lease APIs.
- **Important symbols/config:** `configureLocalContentStore`, `withDefaultNamespace`, `namespacedContent`, `namespacedLeases`.
- **Dependencies:** containerd content/leases/metadata, local content store, bolt DB.
- **Integration role:** Used when daemon needs content metadata store (notably non-containerd Windows path).
- **Risks & study notes:** DB handle (`mdDB`) must be closed on daemon shutdown; namespace defaulting behavior is intentional context wrapper logic.

### `sources/virtualization-containers/moby/daemon/create.go`
- **Purpose:** Main container creation pipeline and validation orchestration.
- **Important symbols/config:** `containerCreate`, `create`, `labelsAsOTelAttributes`, `generateSecurityOpt`, `mergeAndVerifyConfig`, `validateNetworkingConfig`, `maximumSpec`.
- **Dependencies:** image service, config validators, NRI hooks, layer creation, volume/network setup, SELinux, metrics/events.
- **Integration role:** Primary backend for `docker create` and builder-created containers.
- **Risks & study notes:** Heavy mutation of request structures/configs; many deferred cleanup paths; platform mismatch warning logic is important for multi-arch UX.

### `sources/virtualization-containers/moby/daemon/create_unix.go`
- **Purpose:** Unix create-time OS-specific setup for masked paths and volumes.
- **Important symbols/config:** `createContainerOSSpecificSettings`, `createContainerVolumesOS`, `populateVolumes`, `populateVolume`.
- **Dependencies:** OCI default spec, volume service, SELinux relabel, mount parser/types.
- **Integration role:** Completes Unix container filesystem + anonymous volume initialization.
- **Risks & study notes:** Population copies only directory content; relabel/mount failures abort creation.

### `sources/virtualization-containers/moby/daemon/create_windows.go`
- **Purpose:** Windows create-time OS-specific setup for isolation and volumes.
- **Important symbols/config:** default isolation assignment, `createContainerVolumesOS`.
- **Dependencies:** mount parser, volume service.
- **Integration role:** Windows container create parity path.
- **Risks & study notes:** Volume content pre-population intentionally deferred (documented FIXME).

### `sources/virtualization-containers/moby/daemon/daemon.go`
- **Purpose:** Core daemon type, initialization, restore, runtime services wiring, shutdown, and shared utilities.
- **Important symbols/config:** `Daemon` struct, `NewDaemon`, `restore`, `Shutdown`, `Mount/Unmount`, config accessors, cluster join/leave, namespace remapping.
- **Dependencies:** containerd client, image/layer services, libnetwork, plugin manager, volumes, metrics, SELinux, CDI, registry/auth.
- **Integration role:** System orchestrator tying all daemon subsystems together.
- **Risks & study notes:** Startup/restore path is concurrency-heavy and migration-heavy with many compatibility shims; this file is a key anchor for understanding lifecycle ordering guarantees.

### `sources/virtualization-containers/moby/daemon/daemon_linux.go`
- **Purpose:** Linux-specific daemon helpers for mount cleanup, resolv.conf selection, rootless netns execution, and RRO capability probing.
- **Important symbols/config:** `cleanupMounts*`, `setupResolvConf`, `runInNetNS`, `kernelSupportsRecursivelyReadOnly`, `supportsRecursivelyReadOnly`.
- **Dependencies:** mountinfo/mount libs, rootless helper, libnetwork resolvconf/ns, netlink.
- **Integration role:** Supports Linux init/shutdown/network/filesystem behavior correctness.
- **Risks & study notes:** Cleanup logic relies on mountinfo parsing + regex patterns; recursive read-only support depends on both kernel and runtime feature discovery.

