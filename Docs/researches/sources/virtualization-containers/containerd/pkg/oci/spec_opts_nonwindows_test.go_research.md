# Research: sources/virtualization-containers/containerd/pkg/oci/spec_opts_nonwindows_test.go

Source group: `group-028530-c909a3fd4d55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/pkg/oci/client.go`
- **Purpose:** Defines minimal interfaces (`Client`, `Image`) used by spec option functions, decoupling OCI spec logic from concrete containerd client/image implementations.
- **Key symbols:** `Client.SnapshotService(...)`, `Image.Config(...)`, `Image.ContentStore()`.
- **Dependencies:** containerd `snapshots`, `content`; OCI image descriptor type.
- **Integration role:** Enables `SpecOpts` (notably image/user resolution paths) to fetch snapshot mounts and image config blobs.
- **Risk/study note:** Interface is intentionally narrow; any new `SpecOpt` needing more client features must use type assertions (as seen later with optional mount manager).

### `sources/virtualization-containers/containerd/pkg/oci/mounts.go`
- **Purpose:** Non-FreeBSD default mount set for generated Unix-like specs.
- **Key config:** `/proc`, `/dev`, `/dev/pts`, `/dev/shm`, `/dev/mqueue`, `/sys` (ro), `/run`; conservative mount options (`nosuid`, `noexec`, `nodev`).
- **Dependencies:** OCI runtime-spec `specs.Mount`.
- **Integration role:** Called by `populateDefaultUnixSpec`; establishes baseline runtime filesystem contract.
- **Risk/study note:** `appendOSMounts` is a no-op here; Linux-on-FreeBSD behavior is delegated to FreeBSD-specific file.

### `sources/virtualization-containers/containerd/pkg/oci/mounts_freebsd.go`
- **Purpose:** FreeBSD-specific default mounts and Linux-emulation mount injection.
- **Key config:** default `devfs`/`fdescfs`; for `os=="linux"` prepends `linprocfs` and `linsysfs`.
- **Dependencies:** runtime-spec mounts; FreeBSD Linux jail semantics.
- **Integration role:** `WithImageConfigArgs` calls `appendOSMounts(s, ociimage.OS)` to add emulation mounts for Linux images on FreeBSD.
- **Risk/study note:** Prepending mounts changes mount precedence; correctness depends on downstream assumptions about mount order.

### `sources/virtualization-containers/containerd/pkg/oci/spec.go`
- **Purpose:** Core spec lifecycle: read spec JSON, generate default spec by platform, apply option chain.
- **Key symbols/config:** `GenerateSpec*`, `populateDefault{Unix,Windows,Darwin}Spec`, `defaultUnixCaps`, `defaultUnixNamespaces`, `CgroupsPath=/<namespace>/<id>`.
- **Dependencies:** containerd namespaces/containers; platform parser; OCI runtime/image specs.
- **Integration role:** Entry point for callers creating OCI specs; `ApplyOpts` composes all mutators.
- **Risk/study note:** LCOW path adds empty `Windows` section when generating Linux spec on Windows host; callers must handle mixed Linux+Windows sections.

### `sources/virtualization-containers/containerd/pkg/oci/spec_opts.go`
- **Purpose:** Main `SpecOpts` library; provides composable mutators for process/env/user/mount/security/resources/devices/windows fields.
- **Important symbols/config:** `SpecOpts`, `Compose`, `WithImageConfigArgs`, `WithUser*`, `WithAdditionalGIDs`, `withReadonlyFS`, capability helpers, cgroup/resource setters.
- **Dependencies:** containerd content/images/mount/fsview/namespaces; moby `user`; runtime/image specs; errdefs.
- **Integration role:** Central policy/config adaptation layer from container/image/user input into OCI runtime spec.
- **Risks:**
  - `WithWriteableSysfs` / `WithWriteableCgroupfs` mutate loop copies (`for _, m := range s.Mounts`), so `ro->rw` likely does not persist.
  - Several opts assume Linux section exists (`WithRdt` directly writes `s.Linux.IntelRdt`) and may panic if misused.
  - `WithUser*` behavior depends on rootfs/snapshot availability; missing snapshotter/key yields hard errors.
- **Study notes:** `openUserFile` absolute-symlink workaround is important for Nix-like `/etc/passwd` links under stricter `os.DirFS` path checks.

### `sources/virtualization-containers/containerd/pkg/oci/spec_opts_linux.go`
- **Purpose:** Linux-specific implementations for host/device and capability-expansion opts.
- **Key symbols:** `WithHostDevices`, `WithDevices`, `WithAllCurrentCapabilities`, `WithAllKnownCapabilities`.
- **Dependencies:** `pkg/cap`, local `getDevices`.
- **Integration role:** Supplies real Linux behavior behind cross-platform API names.
- **Risk/study note:** `WithDevices` appends to `s.Linux`/`s.Linux.Resources` without ensuring initialization in-function; relies on caller having set them first.

### `sources/virtualization-containers/containerd/pkg/oci/spec_opts_linux_test.go`
- **Purpose:** Validates Linux capability mutation semantics and device discovery behavior.
- **Coverage focus:** add/drop/overwrite capability sets, duplicate caps removal, directory device scanning, symlink-following device option.
- **Dependencies:** `x/sys/unix` bind mounts; root-required tests via `testutil.RequiresRoot`.
- **Integration role:** Protects behavior expected by `WithCapabilities`, `WithDroppedCapabilities`, `getDevices`, `WithLinuxDeviceFollowSymlinks`.
- **Study note:** Tests reflect intended dedupe/removal behavior for caps and strict filtering of non-device/symlink-only entries.

### `sources/virtualization-containers/containerd/pkg/oci/spec_opts_nonlinux.go`
- **Purpose:** Non-Linux stubs for capability-expansion opts.
- **Key behavior:** both `WithAllCurrentCapabilities` and `WithAllKnownCapabilities` collapse to `WithCapabilities(nil)`.
- **Integration role:** Keeps API shape consistent across platforms.
- **Risk/study note:** Explicitly drops caps on non-Linux; callers expecting “best effort keep defaults” may be surprised.

### `sources/virtualization-containers/containerd/pkg/oci/spec_opts_nonwindows.go`
- **Purpose:** Non-Windows default PATH helper.
- **Key behavior:** `WithDefaultPathEnv` applies `defaultUnixEnv` via replace-or-append logic.
- **Integration role:** Convenience opt for Unix-like specs.
- **Study note:** Assumes `s.Process` already initialized by caller/default spec path.

### `sources/virtualization-containers/containerd/pkg/oci/spec_opts_nonwindows_test.go`
- **Purpose:** Confirms `WithDefaultPathEnv` injects expected Unix PATH.
- **Coverage:** simple presence check in `Process.Env`.
- **Integration role:** Guards accidental regressions in default PATH wiring.

### `sources/virtualization-containers/containerd/pkg/oci/spec_opts_test.go`
- **Purpose:** Broad cross-platform unit coverage for option behavior and spec generation interactions.
- **Key areas:** env merge semantics, default spec loading, platform-specific memory fields, mounts add/remove, `/dev/shm` sizing, Windows device/CPU opts, image-config argument resolution.
- **Dependencies:** fake in-memory `Image` + `content.Store`, namespaces, runtime platform branching.
- **Integration role:** Regression net across high-traffic `SpecOpts` paths.
- **Risks/study notes:** includes TODO indicating `WithParentCgroupDevices` probably should no-op on non-Linux; current behavior mutates Linux section even in non-Linux empty spec fixtures.

### `sources/virtualization-containers/containerd/pkg/oci/spec_opts_unix.go`
- **Purpose:** Non-Linux/non-Windows Unix implementation of host/device opts.
- **Key behavior:** collects devices into `s.Linux.Devices`; unlike Linux variant, does not add cgroup device rules in `WithDevices`.
- **Integration role:** platform-specific parity where cgroup rules may be non-applicable.
- **Risk/study note:** Same initialization assumption for `s.Linux` in `WithDevices` (no local `setLinux` inside closure).

### `sources/virtualization-containers/containerd/pkg/oci/spec_opts_unix_test.go`
- **Purpose:** Unix-side tests for image config env fallback and `WithUmask`.
- **Coverage:** default PATH fallback when image has no env; umask set on empty/default specs.
- **Integration role:** Verifies security/process metadata behavior on non-Windows paths.
- **Study note:** test uses temporary Windows section “hack” to skip additional gid logic during env-focused case.

### `sources/virtualization-containers/containerd/pkg/oci/spec_opts_user_test.go`
- **Purpose:** Exercises user/group resolution options against synthetic `/etc/passwd` and `/etc/group`.
- **Coverage:** `WithUser` parsing/validation/range errors, `WithUserID` fallback gid=0 behavior, `WithUsername` errors, additional/supplemental group logic, append-groups behavior with/without group file.
- **Dependencies:** continuity `fstest` filesystem fixtures.
- **Integration role:** Validates core identity mapping semantics that affect runtime privilege model.
- **Risk/study note:** Tests encode strict `MaxInt32` UID/GID bounds from implementation.

### `sources/virtualization-containers/containerd/pkg/oci/spec_opts_windows.go`
- **Purpose:** Windows-specific command-line/device/default-env behavior.
- **Key symbols:** `escapeAndCombineArgs` (`windows.EscapeArg`), `WithProcessCommandLine`, Windows no-op/stub device APIs.
- **Integration role:** Implements Docker `ArgsEscaped` support path used by `WithImageConfigArgs` and Windows-only process launch semantics.
- **Risk/study note:** Device-related APIs are intentionally unsupported/no-op on Windows; callers must not expect parity with Linux device injection.

### `sources/virtualization-containers/containerd/pkg/oci/spec_opts_windows_test.go`
- **Purpose:** Verifies Windows option semantics, especially command/args composition with `ArgsEscaped`.
- **Coverage:** Windows CPU/network/boot options, precedence between `WithImageConfig*` and `WithProcessArgs`, escaped command-line construction, PATH non-overwrite.
- **Integration role:** Protects subtle argument parsing/escaping behavior that directly impacts container launch success.

### `sources/virtualization-containers/containerd/pkg/oci/spec_test.go`
- **Purpose:** Integration-style checks for default spec generation and selected high-level opts.
- **Coverage:** default caps/namespaces, platform-specific sections, TTY env behavior, namespace replacement, capability replacement, privileged mode effects, absolute symlink handling for passwd/group lookup.
- **Dependencies:** namespaces, `testutil.RequiresRoot`, continuity `fstest`.
- **Integration role:** Ensures top-level APIs (`GenerateSpec*`, major opts) behave coherently across platforms.
- **Risk/study note:** `WithPrivileged` checks can expose the mount-option mutation issue if assertions fail to observe `rw` transitions.

### `sources/virtualization-containers/containerd/pkg/oci/utils_unix.go`
- **Purpose:** Unix device discovery and translation utilities for OCI LinuxDevice entries.
- **Key symbols/config:** `HostDevices`, recursive `getDevices`, `DeviceFromPath`, `ErrNotADevice`, skip directories (`pts`, `shm`, `.udev`, etc.), skip `console`/FIFO.
- **Dependencies:** `x/sys/unix` for `Lstat` + major/minor extraction; `moby/sys/userns` for rootless permission handling.
- **Integration role:** Backend for device-related spec opts (`WithHostDevices`, `WithDevices`, `WithLinuxDevice*`).
- **Risks/study notes:** recursion and permission-skipping behavior differ in user namespace mode; container path remapping logic depends on traversal correctness.

### `sources/virtualization-containers/containerd/pkg/oci/utils_unix_test.go`
- **Purpose:** Tests device discovery error handling and userns-specific tolerance paths.
- **Coverage:** injected `os.ReadDir`/`DeviceFromPath` failures, behavior differences in/out user namespaces, host device sanity (major/type checks).
- **Integration role:** Locks in resilient behavior for rootless and partially inaccessible `/dev` trees.
- **Study note:** Uses injectable globals (`osReadDir`, `usernsRunningInUserNS`, `overrideDeviceFromPath`) to deterministically test failure paths.

