# Research: sources/virtualization-containers/containerd/cmd/ctr/commands/run/run_unix_test.go

Source group: `group-028339-dd274ed31296`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/cmd/ctr/commands/run/run.go`

**Purpose**
Implements the top-level `ctr run` command flow: argument validation, container creation, task creation/start, optional CNI setup/teardown, signal/TTY handling, exit-code propagation, and optional cleanup (`--rm`).

**Important symbols / configuration**
- `Command`: main `urfave/cli` command definition and action.
- `withMounts`, `parseMountFlag`: parse `--mount` entries (`type=...,source=...,destination=...,options=...`) and apply mount overrides.
- `buildLabels`: merges image labels + CLI labels; validates image labels via `clabels.Validate`; CLI labels override.
- Key flags handled here: `--rm`, `--detach`, `--tty`, `--null-io`, `--fifo-dir`, `--cni`, `--dump-config`, `--pid-file`, `--cgroup`, plus shared runtime/snapshot/container flags.

**Dependencies**
- containerd client/task APIs (`client`, `tasks`, `containers`, `cio`, `errdefs`).
- OCI/runtime helpers (`oci`, `specs-go`).
- CNI (`go-cni`) and console handling (`containerd/console`).
- CLI framework (`urfave/cli/v2`).

**Integration role**
Acts as orchestration layer: defers most spec/container construction to `NewContainer` (platform-specific files), then handles runtime lifecycle around `tasks.NewTask` and `task.Start()/Wait()/Delete()`.

**Risks / edge cases**
- `--rm` and `--detach` conflict guarded explicitly.
- `--dump-config` writes with mode `0o666` (umask-dependent; may be broad permissions).
- Non-detached path deletes task twice (defer + post-exit delete); potential benign `NotFound` races if behavior changes.
- CNI teardown on defer logs failures but does not fail run completion.
- `parseMountFlag` is strict on keys and expects CSV-compatible formatting.

**Study notes**
- Read this first for control flow; then inspect platform `NewContainer` implementation for actual OCI spec composition.
- Label merge behavior is intentional: invalid image labels are dropped, CLI labels win.

---

## `sources/virtualization-containers/containerd/cmd/ctr/commands/run/run_unix.go`

**Purpose**
Unix-specific `NewContainer` implementation and supporting helpers for namespace/userns/cgroup/cap/seccomp/apparmor/resources/device/CDI/GPU wiring.

**Important symbols / configuration**
- `platformRunFlags`: Unix-only flags (`uidmap`, `gidmap`, `remap-labels`, `privileged-without-host-devices`, `cpus`, `cpu-shares`, `cpuset-*`, `rlimit-nofile`).
- `NewContainer`: large spec/options builder:
  - Config-file mode vs image/rootfs mode.
  - Image unpacking and snapshot creation (with optional userns remap labels).
  - Security knobs: capabilities, seccomp profile/default, apparmor profile/default.
  - Resource knobs: CPU CFS/shares/burst, memory, block I/O, RDT, cgroup, rlimit.
  - Namespace knobs: host net, `--with-ns`, cgroup path, rootfs propagation.
  - Device knobs: plain `--device`, CDI qualified devices, `--gpus` mapping.
- `parseIDMappingOption` / `parseIDMapping`: parse `container:host:size`.
- `validNamespace`: whitelist Linux namespace types.
- `detectGPUVendor`, `gpuDeviceNames`, `withStaticCDIRegistry`, `withCDIDeviceRequests`: CDI/GPU resolution path.
- `getNetNSPath`: `/proc/<pid>/ns/net`.

**Dependencies**
- containerd APIs (`WithImage`, snapshot opts, runtime opts, spec opts).
- OCI spec modifiers (`pkg/oci`) + runtime-spec structs.
- Linux security integrations: `seccomp`, `apparmor`.
- CDI stack: containerd CDI wrapper + CNCF CDI parser/cache.
- Resource extras: Intel `goresctrl/blockio`.
- Platform parsing (`containerd/platforms`).

**Integration role**
Core Unix spec-construction engine for `run.go`; converts CLI surface into `containerd.NewContainerOpts` + OCI spec mutations, then returns `client.NewContainer(...)`.

**Risks / edge cases**
- Userns remap requires both `uidmap` and `gidmap`; partial input silently skips remap path.
- `--cpus` conflicts with explicit `--cpu-quota/--cpu-period` (hard error).
- `--privileged-without-host-devices` requires `--privileged`.
- CDI refresh failures are downgraded to warnings; later injection may still fail.
- GPU vendor detection only supports `nvidia.com` and `amd.com`; others hard-fail for `--gpus`.
- `--with-ns` accepts only fixed namespace types; malformed `type:path` fails early.

**Study notes**
- This file is policy-heavy; good candidate to map flag → `oci.With*` transformations.
- Snapshot/userns branch is critical for rootfs ownership behavior and should be traced carefully when debugging permission issues.

---

## `sources/virtualization-containers/containerd/cmd/ctr/commands/run/run_unix_test.go`

**Purpose**
Unit tests for Unix GPU/CDI helper logic (`detectGPUVendor`, `gpuDeviceNames`).

**Important symbols / configuration**
- `TestDetectGPUVendor`:
  - Verifies errors on empty/nil/unknown vendors.
  - Verifies deterministic preference order (`nvidia.com` before `amd.com` when both present).
- `TestGpuDeviceNames`:
  - Verifies empty vendor error.
  - Verifies nil/empty GPU IDs return nil without error.
  - Verifies formatted output `vendor/gpu=<id>`.

**Dependencies**
- Go `testing`, `context`.
- Internal helper functions from same package.

**Integration role**
Guards correctness of CDI GPU-name resolution used by `withCDIDeviceRequests` in Unix `run` path.

**Risks / gaps**
- No tests for `withCDIDeviceRequests` end-to-end behavior.
- No tests for CDI registry refresh warning path or vendor cache interactions.
- No validation for negative GPU IDs (type is `int`; current formatter accepts them).

**Study notes**
- Tests encode policy expectations (vendor priority, output format) that downstream CLI behavior depends on.
- If vendor support expands, these tests need updates first.

---

## `sources/virtualization-containers/containerd/cmd/ctr/commands/run/run_windows.go`

**Purpose**
Windows-specific `NewContainer` and network namespace lookup for tasks; maps Windows flags and runtime constraints into OCI/containerd options.

**Important symbols / configuration**
- `platformRunFlags`: Windows-only `--isolated` (Hyper-V isolation).
- `NewContainer`:
  - Config-file mode or image-based mode.
  - Special handling for `snapshotter=="windows-lcow"` (Linux spec + cleared rootfs path).
  - Windows defaults: DNS query behavior and boot flush ignore options.
  - Optional CNI via `netns.NewNetNS("")` + `oci.WithWindowsNetworkNamespace`.
  - CPU/memory controls: `memory-limit`, `cpu-count`, `cpu-shares`, `cpu-max`.
  - Device parsing: requires `IDType://ID`.
  - Runtime options for `io.containerd.runhcs.v1` using runhcs `options.Options{Debug: ...}`.
- `getNetNSPath`: reads task spec and returns Windows network namespace path if present.

**Dependencies**
- containerd client/spec/snapshot APIs.
- Windows runtime options from `hcsshim` runhcs package.
- OCI helpers (`WithWindows*`), `netns`, console size for TTY dimensions.
- CLI framework (`urfave/cli/v2`).

**Integration role**
Windows counterpart to Unix `NewContainer`; consumed by shared `run.go` execution lifecycle.

**Risks / edge cases**
- `--net-host` explicitly unsupported for Windows (hard error).
- Device parsing is strict; malformed strings fail container creation.
- CNI netns creation side effects/lifecycle are implicit; cleanup responsibility depends on broader task teardown behavior.
- Runtime-specific debug opts only applied for one runtime name.

**Study notes**
- LCOW branch is a key divergence point from normal Windows containers.
- Compare with Unix file to understand shared vs OS-specific flag semantics and behavior.

