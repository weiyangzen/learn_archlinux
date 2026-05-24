# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/oci/spec_opts_nonwindows.go

Source group: `group-033190-12bd2b45e2e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/oci/client.go`
- **Purpose:** Defines minimal interfaces used by spec option logic so `oci` package can query snapshots and image config without depending on full containerd client types.
- **Important symbols:** `Client` (`SnapshotService`), `Image` (`Config`, `ContentStore`).
- **Dependencies:** containerd `snapshots`, `content`; OCI image `Descriptor`.
- **Integration role:** `SpecOpts` (especially user/group and image-config opts) depend on these interfaces for rootfs/image introspection.
- **Risks:** Interface is intentionally narrow; missing methods require type assertions elsewhere (e.g., optional mount manager in other file).
- **Study notes:** Good example of vendoring-safe abstraction boundary in container runtime code.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/oci/mounts.go`
- **Purpose:** Non-FreeBSD default OCI mounts for Unix-like containers.
- **Important symbols/config:** `defaultMounts()` returns `/proc`, `/dev`, `/dev/pts`, `/dev/shm`, `/dev/mqueue`, `/sys` (ro), `/run` tmpfs with conservative options.
- **Dependencies:** OCI runtime spec `specs.Mount`.
- **Integration role:** Used by default spec generation to seed mount table.
- **Risks:** Hardcoded sizes/options (e.g., `size=65536k`) may not fit all workloads.
- **Study notes:** `appendOSMounts` is a no-op here; FreeBSD specialization lives in separate build-tagged file.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/oci/mounts_freebsd.go`
- **Purpose:** FreeBSD-specific default mounts and Linux-emulation mounts.
- **Important symbols/config:** `defaultMounts()` uses `devfs` + `fdescfs`; `appendOSMounts` prepends `linprocfs`/`linsysfs` when target image OS is `"linux"`.
- **Dependencies:** OCI runtime spec mounts.
- **Integration role:** Enables Linux-jail style compatibility on FreeBSD hosts.
- **Risks:** Behavior depends on image OS metadata; wrong `ociimage.OS` can skip needed emulation mounts.
- **Study notes:** Prepending mounts (`append(mounts, s.Mounts...)`) ensures these virtual filesystems are prioritized.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/oci/spec.go`
- **Purpose:** Core spec lifecycle: read spec JSON, generate defaults per platform, apply option chain, convert descriptor types.
- **Important symbols/config:** `Spec` alias, `GenerateSpec*`, `generateDefaultSpecWithPlatform`, `populateDefault*Spec`, `defaultUnixCaps`, `defaultUnixNamespaces`, `DescriptorFromProto/ToProto`.
- **Dependencies:** containerd containers/namespaces/types, `platforms`, OCI runtime/image specs, `go-digest`.
- **Integration role:** Entry point used by higher layers to create runtime `config.json`-equivalent in memory.
- **Risks:** Default Unix spec is privileged enough for many operations (root UID/GID, capability baseline); callers must harden/override as needed.
- **Study notes:** Linux defaults include device deny rule (`Allow:false, Access:rwm`) and namespace-scoped cgroup path `/<namespace>/<id>`.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/oci/spec_opts.go`
- **Purpose:** Main library of composable `SpecOpts` mutators for process, mounts, users, devices, security, cgroups, resources, annotations, and image-derived config.
- **Important symbols/config:**
  - Composition and guards: `SpecOpts`, `Compose`, `setProcess/setLinux/setResources/...`.
  - Image-driven setup: `WithImageConfigArgs` (Linux/Windows command/env/user handling, `ArgsEscaped` logic).
  - Identity resolution: `WithUser`, `WithUserID`, `WithUsername`, `WithAdditionalGIDs`, `WithAppendAdditionalGroups`.
  - Mount-backed FS introspection: `withReadonlyFS` + optional `MountManager` activation.
  - Security/resource controls: capabilities helpers, seccomp/apparmor/selinux opts, device policies, memory/cpu/pids/blkio.
  - FS compatibility shim: `openUserFile` resolves absolute symlink targets under stricter `fs.FS` rules.
- **Dependencies:** containerd `images/content/mount/namespaces`, moby `user`, OCI runtime/image specs, platform/runtime libs.
- **Integration role:** This is the customization surface used by containerd/Moby callers to shape OCI specs before runtime create.
- **Risks:**
  - `WithWriteableSysfs`/`WithWriteableCgroupfs` mutate range copies of mounts; may not persist changes.
  - Some opts assume preinitialized sections (`WithRdt` dereferences `s.Linux` directly).
  - Many user/group opts require absolute rootfs or snapshot metadata; missing fields produce runtime errors.
  - Privileged path (`WithPrivileged`) intentionally strips confinement; high security impact.
- **Study notes:** The user/group path is careful about read-only mounts and fallback semantics; worthwhile area for tests under rootless/userns/NixOS-like symlinked `/etc/*`.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/oci/spec_opts_linux.go`
- **Purpose:** Linux build-specific implementations for host devices and capability expansion.
- **Important symbols:** `WithHostDevices`, `WithDevices`, `WithAllCurrentCapabilities`, `WithAllKnownCapabilities`.
- **Dependencies:** local `HostDevices/getDevices`, containerd `cap` package.
- **Integration role:** Adds Linux-only behavior unavailable on non-Linux builds.
- **Risks:** `WithDevices` writes `s.Linux.*` and `s.Linux.Resources.*` without local nil-setup; relies on earlier default/init opts.
- **Study notes:** `escapeAndCombineArgs` panics here by design; only meaningful on Windows path.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/oci/spec_opts_nonlinux.go`
- **Purpose:** Non-Linux fallback for capability opts.
- **Important symbols:** `WithAllCurrentCapabilities`, `WithAllKnownCapabilities` both delegate to `WithCapabilities(nil)`.
- **Dependencies:** none beyond common spec option machinery.
- **Integration role:** Keeps API surface uniform across OSes while making capability ops no-op-ish.
- **Risks:** Callers may assume capability propagation happened; on non-Linux it effectively clears/sets none.
- **Study notes:** Build-tag segregation avoids accidental Linux-specific behavior leakage.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/oci/spec_opts_nonwindows.go`
- **Purpose:** Non-Windows implementation of default PATH injection.
- **Important symbols:** `WithDefaultPathEnv`.
- **Dependencies:** shared `replaceOrAppendEnvValues`, `defaultUnixEnv`.
- **Integration role:** Standardizes `$PATH` on Unix-like targets.
- **Risks:** Does not call `setProcess`; requires `s.Process` preinitialized.
- **Study notes:** Simple but commonly chained option; ordering with image/env opts matters.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/oci/spec_opts_unix.go`
- **Purpose:** Non-Linux/non-Windows Unix behavior for device opts.
- **Important symbols:** `WithHostDevices`, `WithDevices` (adds devices only, no cgroup device rules), `escapeAndCombineArgs` panic stub.
- **Dependencies:** local device discovery helpers.
- **Integration role:** BSD-like targets get host-device enumeration without Linux cgroup semantics.
- **Risks:** No device cgroup updates means different enforcement model vs Linux.
- **Study notes:** Shows intentional semantic split: Linux path handles both spec devices + cgroup permissions.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/oci/spec_opts_windows.go`
- **Purpose:** Windows-specific command-line escaping and no-op/unsupported stubs for Linux device concepts.
- **Important symbols:** `escapeAndCombineArgs` using `windows.EscapeArg`, `WithProcessCommandLine`, Windows no-op variants of device/path opts.
- **Dependencies:** `golang.org/x/sys/windows`, OCI runtime specs.
- **Integration role:** Supports WCOW/LCOW command invocation semantics and preserves cross-platform API compatibility.
- **Risks:** Device-related opts silently no-op; callers need platform-aware validation.
- **Study notes:** CommandLine-vs-Args behavior is central for Docker `ArgsEscaped` interoperability (used by main spec opts file).

## `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/oci/utils_unix.go`
- **Purpose:** Unix-side device discovery and conversion from filesystem nodes to OCI `LinuxDevice`.
- **Important symbols/config:** `ErrNotADevice`, `HostDevices`, recursive `getDevices`, device-type constants (`b/c/p`), `DeviceFromPath`.
- **Dependencies:** `unix.Lstat` for major/minor extraction, `moby/sys/userns` to relax permission failures in user namespaces.
- **Integration role:** Backend for `WithHostDevices`, `WithDevices`, and single-device opts in spec options.
- **Risks:** Recursive `/dev` traversal can vary by host layout/permissions; skips are intentional but may hide expected devices.
- **Study notes:** Permission-denied handling is userns-aware; FIFO and some pseudo dirs/files are deliberately excluded to avoid unsafe/noisy device injection.

