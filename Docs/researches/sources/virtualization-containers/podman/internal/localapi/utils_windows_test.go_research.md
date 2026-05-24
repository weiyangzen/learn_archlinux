# Research: sources/virtualization-containers/podman/internal/localapi/utils_windows_test.go

Source group: `group-034638-a3aa6b46ac2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/internal/localapi/types.go`
- **Purpose:** Defines minimal shared types/errors for local-path to VM-path translation used by local API helpers.
- **Important symbols/config:** `LocalAPIMap` (`ClientPath`, `RemotePath`, JSON-annotated); `ErrPathNotAbsolute` sentinel error.
- **Dependencies:** Standard library `errors` only.
- **Integration role:** `LocalAPIMap` is the return contract for path-translation functions in `utils*.go`; `ErrPathNotAbsolute` is wrapped by `ValidatePathForLocalAPI`.
- **Risks:** Field names are exported and JSON-keyed with exact casing (`ClientPath`, `RemotePath`), so external consumers may rely on that schema.
- **Study notes:** Error wrapping with `%w` in callers allows `errors.Is(err, ErrPathNotAbsolute)` checks downstream.

## `sources/virtualization-containers/podman/internal/localapi/utils.go`
- **Purpose:** Core implementation (amd64/arm64) for detecting active Podman machine, mapping host paths to guest paths, and pre-validating build paths for machine mode.
- **Important symbols/config:** Build tag `//go:build amd64 || arm64`; `FindMachineByPort`, `IsPathAvailableOnMachine`, `CheckPathOnRunningMachine`, `CheckIfImageBuildPathsOnRunningMachine`, `IsHyperVProvider`, `IsWSLProvider`, `ValidatePathForLocalAPI`.
- **Dependencies:** Podman bindings/entities/machine packages (`bindings`, `provider`, `vmconfigs`, `define`, `env`, `specgen`), storage `fileutils`, logging `logrus`, stdlib path/url/fs helpers.
- **Integration role:** Acts as the translation/guard layer between API inputs (local paths, build options) and machine-executed operations (remote VM paths). Also exposes provider-type probes used by platform-specific behavior.
- **Risks:**  
  - `CheckIfImageBuildPathsOnRunningMachine` mutates `options.ContextDirectory` and additional contexts; callers must use returned options, not original assumptions.  
  - In additional build contexts loop, `for _, context := range ...` updates a copy, so `context.Value` changes do not persist; likely behavioral bug for translated additional contexts.  
  - Uses `logrus.Fatalf` on non-`ErrNotExist` containerfile stat error, which can terminate process in a helper path.  
  - Mount matching is first-hit order dependent (`first match wins`), which may select broader mount over more specific one.
- **Study notes:**  
  - WSL path handling bypasses mount table and uses `specgen.ConvertWinMountPath`.  
  - Relative-path containment check uses `filepath.Rel` + `..`/abs guards, then converts to Linux separators with `path.Join` + `filepath.ToSlash`.  
  - Machine resolution is by SSH port from active client URI across all providers.

## `sources/virtualization-containers/podman/internal/localapi/utils_test.go`
- **Purpose:** Unix-side table tests for `IsPathAvailableOnMachine` behavior across VM types and mount layouts.
- **Important symbols/config:** Build tag `//go:build linux || darwin || freebsd`; `TestIsPathAvailableOnMachine_Unix`.
- **Dependencies:** `testify/assert`, `testify/require`, Podman `define` and `vmconfigs`.
- **Integration role:** Locks expected mapping semantics for non-Windows hosts, including exact mount-point mapping and multi-mount precedence.
- **Risks:** Confirms current “first match wins” behavior; if desired behavior changes to “most specific mount wins,” tests must be updated.
- **Study notes:** Covers positive/negative cases, empty mounts, and multiple provider enum values (`QemuVirt`, `LibKrun`, `AppleHvVirt`) without provider-specific branching in function logic.

## `sources/virtualization-containers/podman/internal/localapi/utils_unsupported.go`
- **Purpose:** Stub implementation for unsupported CPU architectures (not amd64/arm64).
- **Important symbols/config:** Build tag `//go:build !amd64 && !arm64`; no-op versions of machine/path helper functions.
- **Dependencies:** `context`, `logrus`, Podman `entities`.
- **Integration role:** Keeps package buildable on unsupported arches while disabling machine-path translation features.
- **Risks:** `ValidatePathForLocalAPI` always returns `nil` here, weakening validation semantics versus supported builds; behavior differs by architecture.
- **Study notes:** Provider checks return `(false, nil)` instead of explicit unsupported errors, so callers cannot distinguish “not provider” vs “feature unavailable” unless they inspect logs/build target.

## `sources/virtualization-containers/podman/internal/localapi/utils_windows_test.go`
- **Purpose:** Windows-specific table tests for `IsPathAvailableOnMachine`, including WSL conversion and Hyper-V mount translation.
- **Important symbols/config:** Build tag `//go:build windows`; `TestIsPathAvailableOnMachine_Windows`.
- **Dependencies:** `testify/assert`, `testify/require`, Podman `define` and `vmconfigs`.
- **Integration role:** Verifies Windows path normalization and VM mapping contracts expected by machine-mode workflows on Windows hosts.
- **Risks:** Encodes case-insensitive drive-letter expectation (`C:` vs `c:`); future path handling changes must preserve this or update tests/compat assumptions.
- **Study notes:** Confirms WSL ignores mounts and maps to `/mnt/<drive>/...`; Hyper-V path mapping mirrors Unix logic with Windows source paths and Linux targets.

