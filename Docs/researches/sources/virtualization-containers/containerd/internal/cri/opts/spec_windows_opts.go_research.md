# Research: sources/virtualization-containers/containerd/internal/cri/opts/spec_windows_opts.go

Source group: `group-028464-83599f52d52e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/internal/cri/opts/container.go`
- **Purpose:** Container-creation helpers for CRI: resilient snapshot creation (`WithNewSnapshot`) and pre-start volume content population (`WithVolumes`).
- **Important symbols/config:**
  - `WithNewSnapshot(...)`: wraps `containerd.WithNewSnapshot`; on `NotFound`, calls `unpackImage` then retries.
  - `unpackImage(...)`: acquires lease, builds `unpack.Unpacker`, filters to default platform + single manifest, optionally appends snapshot labels.
  - `WithVolumes(...)`: mounts rootfs snapshot read-only where possible, then copies image-initialized volume contents into host volume dirs.
  - `copyExistingContents(...)`: enforces destination empty, uses `fs.CopyDir(..., WithXAttrExclude("security.selinux"))`.
- **Dependencies:** containerd client/images/snapshots/mount/unpack APIs, mount manager activation/deactivation, continuity `fs`, platform matcher.
- **Integration role:** Bridges image unpack lifecycle and CRI volume semantics during container setup, before runtime starts container process.
- **Risks:** destination volume must be empty (hard error); mount/unmount/deactivate failures can leak state; Windows path logic only copies for `C:` volumes.
- **Study notes:** Review interaction with snapshotter capabilities and mount manager transformers; verify behavior when unpack race happens under concurrent creates.

## `sources/virtualization-containers/containerd/internal/cri/opts/spec_darwin_opts.go`
- **Purpose:** Darwin-specific mount injection into OCI spec.
- **Important symbols/config:** `WithDarwinMounts(...)` merges CRI + extra mounts (CRI wins), sorts by path depth, preserves non-overridden defaults, ensures host path exists, resolves symlinks, applies `ro/rw`, uses `bind`.
- **Dependencies:** `runtime.ContainerConfig`, OCI spec structs, OS abstraction (`osi.Stat`, `MkdirAll`, `ResolveSymbolicLink`).
- **Integration role:** Platform-specific mount assembly path parallel to Linux/Windows implementations.
- **Risks:** Minimal mount options vs Linux (no propagation/relabel/etc.); automatic host-path creation may hide user mistakes.
- **Study notes:** Compare with Windows `cleanMount` behavior for path normalization differences.

## `sources/virtualization-containers/containerd/internal/cri/opts/spec_linux.go`
- **Purpose:** Linux-only controller detection helpers and CDI device application.
- **Important symbols/config:**
  - `SwapControllerAvailable()` caches swap-controller presence (v1/v2 path logic).
  - `isHugetlbControllerPresent()` plus `cgroupv1HasHugetlb/cgroupv2HasHugetlb`.
  - `IsCgroup2UnifiedMode()` checks `statfs` magic on `/sys/fs/cgroup`.
  - `WithCDI(...)`: merges CRI `CDIDevices` with CDI annotations, deduplicates, calls `cdispec.WithCDIDevices`.
- **Dependencies:** cgroups v3, CDI parser, containerd CDI spec option, filesystem reads under `/sys/fs/cgroup`.
- **Integration role:** Feeds feature gating used by resource opts and injects CDI-resolved devices into OCI generation.
- **Risks:** detection cached per process (state changes after startup not re-read); annotation-based CDI path marked for deprecation.
- **Study notes:** Track deprecation timeline for annotation CDI flow and impacts on kubelet/plugin integrations.

## `sources/virtualization-containers/containerd/internal/cri/opts/spec_linux_opts.go`
- **Purpose:** Linux CRI-to-OCI conversion for mounts, devices, resources, OOM behavior.
- **Important symbols/config:**
  - `withMounts(...)` (`WithMounts`, `WithMountsCgroupWritable`): merges/sorts mounts, injects `/sys/fs/cgroup`, handles propagation (`rprivate/rshared/rslave`), recursive read-only feature gate, SELinux relabel, UID/GID idmapped mount fields.
  - `ensureShared/ensureSharedOrSlave`: validates host mount propagation prerequisites.
  - `WithDevices(...)`: applies `oci.WithDevices`, optionally overrides device UID/GID from security context.
  - `WithResources(...)`: CPU/mem/swap/hugetlb/unified cgroup settings with controller checks/toleration flags.
  - `WithOOMScoreAdj`, `WithPodOOMScoreAdj`, `restrictOOMScoreAdj`: prevent container OOM score from being “more protected” than daemon when restricted.
- **Dependencies:** OCI runtime spec, CRI runtime API, SELinux label package, host mount lookup, helpers from `spec_linux.go`.
- **Integration role:** Core Linux spec-construction path for CRI container creation.
- **Risks:** propagation misconfigurations fail container setup; recursive RO requires runtime support; hugetlb strict mode can block workloads; cgroup option copying depends on host mount metadata.
- **Study notes:** High-value area for regression tests across kernels/runtimes; especially cgroup namespace + recursive RO + idmapped mounts combinations.

## `sources/virtualization-containers/containerd/internal/cri/opts/spec_linux_test.go`
- **Purpose:** Unit tests for Linux helpers.
- **Important symbols/config:**
  - `TestMergeGids`: validates dedupe+sort.
  - `TestRestrictOOMScoreAdj`: enforces clamping logic.
  - `TestWithMountsCgroupNamespaceOptions`: verifies `/sys/fs/cgroup` option inheritance with/without cgroup namespace.
- **Dependencies:** fake OS mount lookup, OCI spec mutation through `withMounts`.
- **Integration role:** Protects correctness of subtle policy logic (OOM and cgroup mount flags).
- **Risks:** limited coverage for broader mount/device/resource branches.
- **Study notes:** Add targeted tests for recursive RO + propagation constraints and SELinux relabel error paths.

## `sources/virtualization-containers/containerd/internal/cri/opts/spec_nonlinux.go`
- **Purpose:** Non-Linux stubs for Linux-only behaviors.
- **Important symbols/config:** `isHugetlbControllerPresent`, `SwapControllerAvailable`, `IsCgroup2UnifiedMode` always `false`; `WithCDI` no-op.
- **Dependencies:** OCI spec opt signature compatibility only.
- **Integration role:** Build-tag compatibility layer to keep cross-platform compilation clean.
- **Risks:** callers must handle no-op semantics correctly; feature assumptions can diverge by platform.
- **Study notes:** Useful as contract: Linux-only policy should remain gated behind these helpers.

## `sources/virtualization-containers/containerd/internal/cri/opts/spec_nonwindows.go`
- **Purpose:** Non-Windows stub for Windows command-line assembly API.
- **Important symbols/config:** `WithProcessCommandLineOrArgsForWindows(...)` returns `errdefs.ErrNotImplemented`.
- **Dependencies:** build tag `!windows`, OCI opt signature.
- **Integration role:** Prevent accidental use of Windows-only behavior on other OSes.
- **Risks:** higher-level call sites must branch correctly or propagate not-implemented errors.
- **Study notes:** Confirms OS-specific split between `spec_windows.go` and general process-arg logic.

## `sources/virtualization-containers/containerd/internal/cri/opts/spec_opts.go`
- **Purpose:** Cross-platform/general OCI spec opts used by CRI flow.
- **Important symbols/config:**
  - Process/root: `WithRelativeRoot`, `WithoutRoot`, `WithProcessArgs`.
  - Mount ordering primitive: `orderedMounts`.
  - Security/caps: `WithoutDefaultSecuritySettings`, `WithCapabilities`, `WithoutAmbientCaps`, `WithSelinuxLabels`.
  - Identity/groups: `WithAdditionalGIDs`, `WithSupplementalGroups`, `mergeGids`.
  - Namespaces: `WithoutNamespace`, `WithNamespacePath`, `WithPodNamespaces` + `/proc/<pid>/ns/*` helpers.
  - Resources baseline: `WithDefaultSandboxShares`, Windows affinity helper.
- **Dependencies:** OCI helpers, CRI configs, internal utility `InStringSlice`.
- **Integration role:** Shared building blocks composed with OS-specific opts to produce final runtime spec.
- **Risks:** command/entrypoint override semantics inherited from Docker are subtle; namespace-path assumptions depend on valid sandbox/target PIDs.
- **Study notes:** `WithPodNamespaces` is central for pod/container namespace sharing semantics; verify with runtime/class-specific behavior.

## `sources/virtualization-containers/containerd/internal/cri/opts/spec_opts_test.go`
- **Purpose:** Verifies deterministic mount sort behavior.
- **Important symbols/config:** `TestOrderedMounts` checks depth-based ordering.
- **Dependencies:** `orderedMounts` comparator.
- **Integration role:** Guards mount shadowing prevention invariant used in all OS mount assemblers.
- **Risks:** only tests ordering, not merge/override logic.
- **Study notes:** Pair with mount-merge tests in OS-specific files for full path coverage.

## `sources/virtualization-containers/containerd/internal/cri/opts/spec_windows.go`
- **Purpose:** Windows-specific process commandline/args construction, including legacy `ArgsEscaped`.
- **Important symbols/config:**
  - `escapeAndCombineArgsWindows`: per-arg escaping via `windows.EscapeArg`.
  - `WithProcessCommandLineOrArgsForWindows`: chooses `Process.CommandLine` vs `Process.Args` based on `image.ArgsEscaped`.
  - `getArgs(...)`: merges image entrypoint/cmd with container overrides and returns `firstArgFromImg`.
- **Dependencies:** Windows syscall arg escaping, CRI container config, OCI opts.
- **Integration role:** Ensures command invocation semantics match Windows image metadata and Docker compatibility expectations.
- **Risks:** `ArgsEscaped` is deprecated but still behavior-critical; merge rules are non-trivial and easy to regress.
- **Study notes:** Keep tests around edge cases where container command overrides image entrypoint/cmd.

## `sources/virtualization-containers/containerd/internal/cri/opts/spec_windows_opts.go`
- **Purpose:** Windows mount/resource/device spec options.
- **Important symbols/config:**
  - Mount path helpers: `namedPipePath`, `cleanMount`, `parseMount`.
  - `WithWindowsMounts`: CRI+extra merge, order, override filtering, parsed mount append.
  - `WithWindowsResources`: CPU count/shares/max, memory, affinity groups.
  - `WithWindowsDefaultSandboxShares`, `WithWindowsCredentialSpec`.
  - `WithWindowsDevices`: validates CRI device fields, normalizes Docker-style `class/...` to `class://...`, parses `IDType://ID`, calls `oci.WithWindowsDevice`.
- **Dependencies:** OS abstraction, OCI windows spec structures, path normalization rules for HCS/hcsshim.
- **Integration role:** Primary Windows CRI-to-OCI translation path for mounts/resources/devices.
- **Risks:** path normalization and drive-letter corner cases; named pipe special-casing required to avoid side effects; stricter validation may reject legacy inputs.
- **Study notes:** Device HostPath grammar is important for compatibility with device plugins and Docker-style syntax.

## `sources/virtualization-containers/containerd/internal/cri/opts/spec_windows_test.go`
- **Purpose:** Validates Windows device parsing, resource affinity mapping, and drive/named-pipe mount parsing.
- **Important symbols/config:**
  - `TestWithDevices`: broad matrix of accepted/rejected `HostPath` forms and LCOW/WCOW expectations.
  - `TestWithWindowsResources`: checks affinity mapping and nil-handling.
  - `TestDriveMounts`: confirms `parseMount` behavior for drive roots and named pipes.
- **Dependencies:** generated OCI specs (`oci.GenerateSpecWithPlatform`), runtime API fixtures.
- **Integration role:** Regression safety for high-compatibility Windows logic.
- **Risks:** tests encode current compatibility contract; changing parser behavior can break ecosystem expectations.
- **Study notes:** Especially valuable for interpreting intended grammar and backward-compatibility decisions around device syntax.

