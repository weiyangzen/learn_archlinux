# Research: sources/virtualization-containers/podman/pkg/specgen/generate/container_create_test.go

Source group: `group-034774-6ffc93a1b9ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/specgen/generate/config_common.go`
- **Purpose:** Parse `--device`-style strings into `(src, dst, permissions)` and validate device mode.
- **Important symbols/config:** `ParseDevice`, `IsValidDeviceMode`; default mode is `"rwm"`; accepted mode chars are `r`, `w`, `m` with no duplicates.
- **Dependencies/integration:** Pure string parsing (`fmt`, `strings`); reused by Linux/FreeBSD device-attachment flows.
- **Risks/study notes:** Colon-splitting is strict (`>3` segments invalid); ambiguous second field is interpreted as mode unless it starts with `/`.

## `sources/virtualization-containers/podman/pkg/specgen/generate/config_common_test.go`
- **Purpose:** Validate happy/error paths of device parsing.
- **Important symbols/config:** `TestParseDevice`, `TestParseDeviceErrors`; covers defaults, empty fields, invalid mode chars/order/length.
- **Dependencies/integration:** `testify/assert`; regression coverage for parsing behavior used across OS-specific code.
- **Risks/study notes:** Error assertions use substring matching, so wording changes in errors can break tests.

## `sources/virtualization-containers/podman/pkg/specgen/generate/config_freebsd.go`
- **Purpose:** Resolve and add devices on FreeBSD, including CDI and directory-recursive device discovery.
- **Important symbols/config:** `DevicesFromPath`, `addDevice`; enforces `src == dst` on FreeBSD; injects `devfs` `rule=path ... unhide mode`.
- **Dependencies/integration:** Uses OCI generator, `cdi` cache, `unix`, `logrus`; updates devfs mount options in generated spec.
- **Risks/study notes:** Fails if no `devfs` mount exists or device path not under `/dev`; directory walk only adds entries marked as device nodes.

## `sources/virtualization-containers/podman/pkg/specgen/generate/config_linux.go`
- **Purpose:** Linux device resolution/addition plus masked/readonly kernel path handling.
- **Important symbols/config:** `DevicesFromPath`, `addDevice`, `BlockAccessToKernelFilesystems`, `shouldMask`, `supportAmbientCapabilities`.
- **Dependencies/integration:** Uses `util.DeviceFromPath`, rootless checks, bind-mount fallback in rootless mode, CDI cache, default masked/readonly paths from config.
- **Risks/study notes:** Rootless device handling differs significantly (bind mount vs cgroup device rules); unmask glob parsing uses `filepath.Match` and `:` splitting.

## `sources/virtualization-containers/podman/pkg/specgen/generate/config_linux_seccomp.go`
- **Purpose:** Build effective seccomp profile from policy/image/path/default.
- **Important symbols/config:** `getSeccompConfig`; supports `PolicyImage`, explicit `SeccompProfilePath`, or default profile.
- **Dependencies/integration:** `goSeccomp`, image labels (`seccomp.ContainerImageLabel`), `specgen.SpecGenerator`.
- **Risks/study notes:** Image-policy mode hard-fails without image/label; profile loading errors bubble directly into container creation.

## `sources/virtualization-containers/podman/pkg/specgen/generate/config_linux_test.go`
- **Purpose:** Unit tests for `shouldMask` behavior.
- **Important symbols/config:** `TestShouldMask`; validates `all`/`ALL`, exact and glob unmask rules.
- **Dependencies/integration:** Guards default masked/readonly-path filtering behavior.
- **Risks/study notes:** Only tests decision logic, not full path-application side effects in generator.

## `sources/virtualization-containers/podman/pkg/specgen/generate/container.go`
- **Purpose:** Core spec completion and config↔spec conversion logic.
- **Important symbols/config:** `CompleteSpec`, `ConfigToSpec`, `getImageFromSpec`, `applyHealthCheckOverrides`, `CheckName`, `isPortMappingCompatibleNetNSMode`.
- **Dependencies/integration:** Pulls defaults from runtime config, image inspect data, pod metadata, env/labels/annotations/security defaults; central pre-create normalization stage.
- **Risks/study notes:** Large side-effect surface on `SpecGenerator`; many precedence rules (image vs config vs CLI) make regression risk high.

## `sources/virtualization-containers/podman/pkg/specgen/generate/container_create.go`
- **Purpose:** Orchestrate final container assembly from `SpecGenerator` into OCI spec + libpod create options.
- **Important symbols/config:** `MakeContainer`, `ExecuteCreate`, `createContainerOptions`, `Inherit`, `applyInfraInherit`, `ExtractCDIDevices`.
- **Dependencies/integration:** Runtime config defaults, pod infra inheritance, namespace defaults, mount finalization, OCI generation, CDI extraction.
- **Risks/study notes:** Ordering matters (validation, inheritance, option generation); clone path has custom Linux resource restoration logic that is easy to regress.

## `sources/virtualization-containers/podman/pkg/specgen/generate/container_create_test.go`
- **Purpose:** Regression tests around infra inheritance copy semantics.
- **Important symbols/config:** `TestApplyInfraInheritMountOptionsDoNotLeak`, `TestApplyInfraInheritDoesNotOverwriteSeccomp`.
- **Dependencies/integration:** Validates copier-based inheritance behavior against subtle field-overwrite bugs.
- **Risks/study notes:** Focused tests; broader inheritance interactions still rely on integration coverage elsewhere.

## `sources/virtualization-containers/podman/pkg/specgen/generate/namespaces.go`
- **Purpose:** Namespace defaulting and conversion into create options (cross-platform logic).
- **Important symbols/config:** `GetDefaultNamespaceMode`, `namespaceOptions`, `GetNamespaceOptions`, `userNSConflictsWithPod`.
- **Dependencies/integration:** Runtime/pod state, rootless handling, network mapping generation, libpod namespace option constructors.
- **Risks/study notes:** Many mode combinations (`FromPod`, `FromContainer`, `Host`, `Path`) with pod/rootless special cases; invalid mixes fail early.

## `sources/virtualization-containers/podman/pkg/specgen/generate/namespaces_freebsd.go`
- **Purpose:** FreeBSD namespace-related OCI setup (primarily hostname/UTS behavior) and netns post-config decision.
- **Important symbols/config:** `specConfigureNamespaces`, `needPostConfigureNetNS`.
- **Dependencies/integration:** Uses pod/container lookup for inherited hostname; depends on jail/vnet capability probe.
- **Risks/study notes:** Hostname env injection only when explicit hostname set; behavior differs from Linux due to jail model.

## `sources/virtualization-containers/podman/pkg/specgen/generate/namespaces_linux.go`
- **Purpose:** Linux namespace wiring into OCI generator (`PID/IPC/UTS/User/Cgroup/Net`) plus hostname logic.
- **Important symbols/config:** `specConfigureNamespaces`, `needPostConfigureNetNS`.
- **Dependencies/integration:** `fileutils.Exists` path checks, `specgen.SetupUserNS`, publish-all-ports annotation.
- **Risks/study notes:** Mutates namespace entries and generator state based on mode; path-mode failures are explicit and common misconfiguration point.

## `sources/virtualization-containers/podman/pkg/specgen/generate/oci.go`
- **Purpose:** Shared OCI helpers for rlimits and final command construction.
- **Important symbols/config:** `addRlimits`, `makeCommand`.
- **Dependencies/integration:** Used by Linux/FreeBSD OCI builders; command assembly merges entrypoint/cmd/init wrapping.
- **Risks/study notes:** Empty command fallback to `[""]` is intentional; entrypoint handling distinguishes nil vs `[""]`.

## `sources/virtualization-containers/podman/pkg/specgen/generate/oci_freebsd.go`
- **Purpose:** Build FreeBSD-oriented OCI spec, including Linux-emulation mount remapping.
- **Important symbols/config:** `SpecGenToOCI`, FreeBSD `WeightDevices` stub.
- **Dependencies/integration:** Namespace/security config hooks, device handling via `DevicesFromPath`, mount superseding/init processing.
- **Risks/study notes:** Linux-image-on-FreeBSD branch rewrites `/proc`/`/sys`/`/dev` mounts; unsupported image OS hard-fails.

## `sources/virtualization-containers/podman/pkg/specgen/generate/oci_linux.go`
- **Purpose:** Main Linux OCI spec assembly with mount/device/security/resource orchestration.
- **Important symbols/config:** `SpecGenToOCI`, `canMountSys`, `getCgroupPermissions`, `setProcOpts`, `setDevOptsReadOnly`, Linux `WeightDevices`.
- **Dependencies/integration:** Rootless/userns heuristics, kernel feature probes (`/proc/filesystems`), config defaults, device + seccomp + sysctl integration.
- **Risks/study notes:** Highly branchy privileged/rootless behavior; mqueue/proc/sys/cgroup mount logic is security-sensitive and kernel-dependent.

## `sources/virtualization-containers/podman/pkg/specgen/generate/pause_image.go`
- **Purpose:** Resolve and pull infra/pause image for pod infra container.
- **Important symbols/config:** `PullInfraImage`; default comes from `containers.conf` engine infra image.
- **Dependencies/integration:** Called during pod creation before infra container setup.
- **Risks/study notes:** Empty infra image is valid (libpod can use rootfs-based pause); network pull failures are fatal.

## `sources/virtualization-containers/podman/pkg/specgen/generate/pod_create.go`
- **Purpose:** Pod creation workflow including optional infra container creation and pod-spec mapping.
- **Important symbols/config:** `MakePod`, `createPodOptions`, `MapSpec`, `PodConfigToSpec`.
- **Dependencies/integration:** Uses `PullInfraImage`, `CompleteSpec`, `MakeContainer`, `ExecuteCreate`; maps pod networking/DNS/infra settings into infra `SpecGenerator`.
- **Risks/study notes:** Strong coupling between pod and infra spec behaviors; invalid net-mode + network config combinations are explicitly blocked.

## `sources/virtualization-containers/podman/pkg/specgen/generate/pod_create_test.go`
- **Purpose:** Verify pod-spec→infra-spec mapping and network-mode validation behavior.
- **Important symbols/config:** `TestMapSpecCopyPodSpecToInfraContainerSpec`, `TestMapSpecNetworkOptions`.
- **Dependencies/integration:** Asserts copied DNS/hosts/ports/image settings and invalid mode rejection.
- **Risks/study notes:** Good matrix for `NetNS` modes; does not cover full pod creation side effects.

## `sources/virtualization-containers/podman/pkg/specgen/generate/ports.go`
- **Purpose:** Normalize/validate/merge port mappings and merge with exposed ports.
- **Important symbols/config:** `ParsePortMapping`, `createPortMappings`, `checkProtocol`, `GenExposedPorts`, range-join helpers, random port allocator.
- **Dependencies/integration:** Feeds `namespaceOptions` networking create options; uses `utils.GetRandomPort` and specgen expose parsing.
- **Risks/study notes:** Conflict detection across host port overlaps is protocol/IP scoped; random assignment retries capped (15), can fail for huge ranges.

## `sources/virtualization-containers/podman/pkg/specgen/generate/ports_bench_test.go`
- **Purpose:** Benchmark `ParsePortMapping` across scale/order/range patterns.
- **Important symbols/config:** Bench cases from tiny to ~1M mappings, forward/reverse and ranged.
- **Dependencies/integration:** Performance guardrails for port mapping algorithm changes.
- **Risks/study notes:** Synthetic benchmarks; real-world randomness/OS port allocation behavior not modeled.

## `sources/virtualization-containers/podman/pkg/specgen/generate/ports_test.go`
- **Purpose:** Functional and error coverage for port parsing and exposure merge logic.
- **Important symbols/config:** Tests explicit host ports, random host ports (`HostPort=0`), protocol combos, range merging, invalid input paths.
- **Dependencies/integration:** Protects core networking UX semantics (`-p`, expose behavior).
- **Risks/study notes:** Non-deterministic host-port allocation is normalized in tests by zeroing returned host ports before compare.

## `sources/virtualization-containers/podman/pkg/specgen/generate/security_freebsd.go`
- **Purpose:** FreeBSD security generator hook with minimal behavior.
- **Important symbols/config:** `setLabelOpts` no-op; `securityConfigureGenerator` handles privileged devfs ruleset and readonly rootfs.
- **Dependencies/integration:** Called from FreeBSD OCI assembly path.
- **Risks/study notes:** Security model is intentionally lighter than Linux; SELinux/AppArmor/seccomp logic absent here.

## `sources/virtualization-containers/podman/pkg/specgen/generate/security_linux.go`
- **Purpose:** Linux security composition: capabilities, SELinux labels, AppArmor, seccomp, sysctls, no-new-privileges.
- **Important symbols/config:** `setLabelOpts`, `setupApparmor`, `securityConfigureGenerator`.
- **Dependencies/integration:** Uses runtime defaults + spec overrides + image capability labels + namespace mode constraints.
- **Risks/study notes:** Security precedence is complex; privileged/unconfined/seccomp-default interactions are a high-risk regression area.

## `sources/virtualization-containers/podman/pkg/specgen/generate/storage.go`
- **Purpose:** Build final mount/volume/overlay set and enforce destination conflict rules.
- **Important symbols/config:** `finalizeMounts`, `getImageVolumes`, `getVolumesFrom`, `addContainerInitBinary`, `SupersedeUserMounts`, `InitFSMounts`, `addReadWriteTmpfsMounts`.
- **Dependencies/integration:** Merges image volumes, `--volumes-from`, CLI/common volumes, init binary, mount option normalization.
- **Risks/study notes:** Many precedence layers and conflict checks; destination cleaning is critical to avoid duplicate-mount inconsistencies.

## `sources/virtualization-containers/podman/pkg/specgen/generate/storage_freebsd.go`
- **Purpose:** FreeBSD runtime-path selection for RW tmpfs helper mounts.
- **Important symbols/config:** `imageRunPath` returns `/var/run` for FreeBSD images, `/run` for Linux images on FreeBSD emulation.
- **Dependencies/integration:** Used by `finalizeMounts` when `ReadWriteTmpfs` is enabled.
- **Risks/study notes:** Behavior depends on inspected image OS; nil image defaults to FreeBSD path.

## `sources/virtualization-containers/podman/pkg/specgen/generate/storage_linux.go`
- **Purpose:** Linux runtime-path helper.
- **Important symbols/config:** `imageRunPath` always returns `/run`.
- **Dependencies/integration:** Simplifies Linux tmpfs helper mount selection.
- **Risks/study notes:** Minimal risk; intentionally ignores image metadata.

## `sources/virtualization-containers/podman/pkg/specgen/generate/validate_freebsd.go`
- **Purpose:** Stub resource validation for FreeBSD.
- **Important symbols/config:** `verifyContainerResources` returns no warnings/errors.
- **Dependencies/integration:** Keeps cross-platform call sites uniform despite missing cgroups on FreeBSD.
- **Risks/study notes:** Resource-limit misconfigurations won’t be warned here by design.

## `sources/virtualization-containers/podman/pkg/specgen/generate/validate_linux.go`
- **Purpose:** Linux-side sanity checks/adjustments for resource limits.
- **Important symbols/config:** `verifyContainerResources`; handles swap-limit availability and cgroup v2 realtime CPU unsupported fields.
- **Dependencies/integration:** Called in `CompleteSpec` to emit warnings and mutate unsupported values away.
- **Risks/study notes:** Uses best-effort cgroup probing; behavior depends on host cgroup layout and controller availability.

