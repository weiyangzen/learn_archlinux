# Research: sources/virtualization-containers/podman/pkg/machine/provider/platform_windows_test.go

Source group: `group-034750-d66b7e3875ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/machine/provider/platform.go`

- **Purpose**
  - Provides OS-agnostic helper logic on top of OS-specific provider implementations (`GetAll`, `IsInstalled`), mainly for provider discovery and machine inventory.
- **Important symbols/config**
  - `InstalledProviders()`: iterates over all providers, calls `IsInstalled`, returns installed `[]define.VMType`.
  - `GetAllMachinesAndRootfulness()`: aggregates all machine configs across providers into `map[machineName]isRootful`.
- **Dependencies**
  - `define.VMType` for provider identity.
  - `env.GetMachineDirs(vmType)` to locate per-provider machine config directories.
  - `vmconfigs.LoadMachinesInDir(dirs)` to parse machine definitions.
- **Integration role**
  - Acts as a unifying layer used by higher-level machine commands that need installed backends and rootful/rootless state regardless of platform.
- **Risks**
  - Name collisions across providers: `machines[n] = ...` overwrites same machine name from another provider.
  - Any provider-specific directory/config read error aborts the whole aggregation.
- **Study notes**
  - This file assumes `GetAll()` and `IsInstalled()` are correctly specialized by build-target files.

---

### `sources/virtualization-containers/podman/pkg/machine/provider/platform_darwin.go`

- **Purpose**
  - Darwin-specific provider selection, support matrix, install checks, and permission semantics.
- **Important symbols/config**
  - `Get()`: reads `config.Default().Machine.Provider`, optional env override `CONTAINERS_MACHINE_PROVIDER`, resolves via `define.ParseVMType(..., define.LibKrun)` (default `LibKrun`).
  - `GetByVMType()`: maps `AppleHvVirt` -> `applehv.AppleHVStubber`, `LibKrun` -> `libkrun.LibKrunStubber`.
  - `GetAll()`: returns providers in order `[LibKrun, AppleHV]`.
  - `SupportedProviders()`: `[AppleHV, LibKrun]`.
  - `appleHvInstalled()`: requires macOS `>=13.0.0` using `sw_vers --productVersion` + semver parse.
  - `libKrunInstalled()`: checks helper binary `krunkit`.
  - `HasPermsForProvider()`: always true for `AppleHV` and `LibKrun`.
- **Dependencies**
  - `go.podman.io/common/pkg/config` for config and helper lookup.
  - `github.com/blang/semver/v4` for OS version comparison.
  - `os/exec` for `sw_vers`.
  - Provider stubs: `applehv`, `libkrun`.
- **Integration role**
  - Defines Darwin runtime behavior for provider discovery and routing from config/env to concrete VM provider implementations.
- **Risks**
  - `sw_vers` output format assumptions; unexpected version strings break semver parse.
  - `GetAll` order differs from `SupportedProviders` order, which can affect deterministic output/tests.
  - `libKrunInstalled` comment says multiple artifacts are needed, but code only checks `krunkit`.
- **Study notes**
  - Distinguish “supported” vs “installed” vs “has permissions”; they are intentionally separate checks.

---

### `sources/virtualization-containers/podman/pkg/machine/provider/platform_test.go`

- **Purpose**
  - Cross-platform behavioral tests for provider support, installation reporting, and permission checks.
- **Important symbols/config**
  - `TestSupportedProviders`: asserts OS-specific supported provider sets.
  - `TestInstalledProviders`: checks expected installed providers per OS.
  - `TestHasPermsForProvider` / `TestHasBadPerms`: validates permission gating logic.
  - Negative assertions in `TestBadSupportedProviders` and `TestBadInstalledProviders`.
- **Dependencies**
  - `runtime.GOOS` branch-based assertions.
  - `testify/assert`.
  - Calls production functions: `SupportedProviders`, `InstalledProviders`, `Get`, `HasPermsForProvider`.
- **Integration role**
  - Ensures OS split implementations remain consistent with expected UX and provider policy.
- **Risks**
  - Environment-sensitive: installed-provider assertions may be brittle if host setup deviates from assumptions.
  - Order-sensitive equality used on some slices (`assert.Equal`) vs order-insensitive (`ElementsMatch`) inconsistently.
- **Study notes**
  - This file is not build-tag restricted; behavior depends on runtime OS branches.

---

### `sources/virtualization-containers/podman/pkg/machine/provider/platform_unix.go`

- **Purpose**
  - Non-Windows, non-Darwin implementation (primarily Linux-like) for provider resolution and checks; only QEMU is supported.
- **Important symbols/config**
  - Build tag: `//go:build !windows && !darwin`.
  - `Get()`: config/env provider resolution with default `define.QemuVirt`.
  - `GetAll()`: only `qemu.QEMUStubber`.
  - `GetByVMType()`: only accepts `QemuVirt`, returns `qemu.NewStubber()`.
  - `SupportedProviders()`: `[QemuVirt]`.
  - `IsInstalled(QemuVirt)`: uses `cfg.FindHelperBinary(qemu.QemuCommand, true)`, handles `fs.ErrNotExist` as not installed.
  - `HasPermsForProvider()`: true only for `QemuVirt`.
- **Dependencies**
  - `config.Default()` and helper binary discovery.
  - `qemu` package for command/stubber.
  - `errors.Is` with `fs.ErrNotExist`.
- **Integration role**
  - Supplies the baseline provider backend for Unix-like systems where Podman machine relies on QEMU.
- **Risks**
  - Error message typo/quality (`"error fetching getting default config"`).
  - Any non-`ErrNotExist` helper lookup failure propagates as hard error.
- **Study notes**
  - `GetAll` uses `new(QEMUStubber)` while `GetByVMType` uses `qemu.NewStubber()`; worth checking if behavior differs (initialization side effects).

---

### `sources/virtualization-containers/podman/pkg/machine/provider/platform_windows.go`

- **Purpose**
  - Windows-specific provider selection and checks for WSL/Hyper-V.
- **Important symbols/config**
  - `Get()`: config/env resolution with default `define.WSLVirt`.
  - `GetByVMType()`: maps `WSLVirt` -> `wsl.WSLStubber`, `HyperVVirt` -> `hyperv.HyperVStubber`; defers Hyper-V permission checks to stubber workflow.
  - `GetAll()`: `[WSL, HyperV]`.
  - `SupportedProviders()`: `[HyperV, WSL]`.
  - `IsInstalled(WSL)`: `wutil.IsWSLInstalled()`.
  - `IsInstalled(HyperV)`: tries `hypervctl.NewLocalHyperVService()`.
  - `HasPermsForProvider()`: explicitly false for non-Windows providers; Hyper-V uses `hyperv.VerifyHyperVPermissions()`; default true otherwise (includes WSL).
- **Dependencies**
  - Windows stack: `hypervctl`, `hyperv`, `wsl`, `wutil`.
  - `config.Default()` and env override.
  - `logrus` for debug/warn logs.
- **Integration role**
  - Central routing point for Windows machine backend choice and capability checks.
- **Risks**
  - `SupportedProviders` and `GetAll` order differ; can influence output order from shared code paths.
  - `IsInstalled(HyperV)` swallows specific error causes and returns generic false.
  - Permission model asymmetry: WSL implicitly allowed, Hyper-V explicitly checked.
- **Study notes**
  - Comment explains why Hyper-V permission is not enforced in `GetByVMType`: `init` path may need to proceed before group membership is fixed.

---

### `sources/virtualization-containers/podman/pkg/machine/provider/platform_windows_test.go`

- **Purpose**
  - Windows-only validation of `GetByVMType` behavior.
- **Important symbols/config**
  - Build tag: `//go:build windows`.
  - `TestGetByVMType_Supported`: expects provider object returned for `HyperV` and `WSL`, with matching `VMType`.
  - `TestGetByVMType_UnsupportedProvider`: `QemuVirt` must error with “unsupported virtualization provider”.
- **Dependencies**
  - `testify/assert` and `testify/require`.
  - `define.VMType`.
- **Integration role**
  - Guards provider factory contract independent of host permission state.
- **Risks**
  - Narrow scope: does not cover `Get`, `IsInstalled`, or permission logic.
- **Study notes**
  - Complements generic tests by specifically documenting Windows factory semantics and unsupported-path error behavior.

