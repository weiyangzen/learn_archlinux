# Research: sources/virtualization-containers/moby/daemon/graphdriver/driver_unsupported.go

Source group: `group-032420-4be425752da7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/graphdriver/driver.go`
- **Purpose:** Core graphdriver contract and selection logic for Docker/Moby layered filesystem backends.
- **Important symbols/config:**
  - `drivers map[string]InitFunc`: global registry of storage drivers.
  - Interfaces: `ProtoDriver`, `DiffDriver`, `Driver`, `DiffGetterDriver`, `FileGetCloser`.
  - `Options`: init-time config (`Root`, `DriverOptions`, `IDMap`, `ExperimentalEnabled`).
  - `CreateOpts`: per-layer creation options (`MountLabel`, `StorageOpt`).
  - `New(driverName, config)`: main resolver (explicit driver -> prior-state detection -> priority fallback -> any registered driver).
  - `checkRemoved()`: hard-blocks deprecated drivers (`aufs`, `devicemapper`, `overlay`).
- **Dependencies:** `containerd/log`, `moby/go-archive` (change type), `moby/sys/user` (ID mapping), `pkg/errors`, stdlib fs/path/io.
- **Integration role:** Entry point used by daemon startup to choose and initialize the active storage backend, and to enforce safe behavior when prior graph state exists.
- **Risks/edge cases:**
  - Global `drivers` registry has no synchronization; concurrent register/use would be unsafe.
  - Prior-driver scan ignores `vfs`; intentional but can surprise debugging.
  - Ambiguous prior state (`len(driversMap)>1`) is fatal, preventing silent data “disappearance”.
  - `isEmptyDir` treats fs errors as “not empty” to preserve legacy behavior, which may mask permission/path issues.
- **Study notes:** Read this first when tracing storage-driver selection bugs; follow into per-driver `Register()` calls and platform `priority` constants.

## `sources/virtualization-containers/moby/daemon/graphdriver/driver_freebsd.go`
- **Purpose:** FreeBSD-specific driver selection priority.
- **Important symbols/config:** `priority = "zfs"`.
- **Dependencies:** Consumed by `driver.go:New()` via `strings.Split(priority, ",")`.
- **Integration role:** Forces FreeBSD auto-selection to prefer `zfs`.
- **Risks:** If `zfs` init fails and no other registered driver is suitable, daemon startup fails.
- **Study notes:** Platform split is compile-time via Go file naming; no runtime OS switch here.

## `sources/virtualization-containers/moby/daemon/graphdriver/driver_linux.go`
- **Purpose:** Linux-specific auto-selection order.
- **Important symbols/config:** `priority = "overlay2,fuse-overlayfs,btrfs,zfs,vfs"`.
- **Dependencies:** Used by `New()` for ordered probing.
- **Integration role:** Encodes policy: modern overlay first, `vfs` last-resort fallback.
- **Risks:** Priority changes can alter default behavior/perf characteristics across upgrades.
- **Study notes:** Pair with `checkRemoved()` to understand why legacy `overlay` is rejected while `overlay2` is preferred.

## `sources/virtualization-containers/moby/daemon/graphdriver/driver_test.go`
- **Purpose:** Unit coverage for `isEmptyDir`.
- **Important symbols/config:** `TestIsEmptyDir` checks empty dir, dir with subdir, dir with file.
- **Dependencies:** `gotest.tools/v3/assert`, stdlib tempdir/files.
- **Integration role:** Protects prior-driver detection correctness (`scanPriorDrivers` depends on `isEmptyDir`).
- **Risks:** Does not test error-path behavior (`os.Open` failure), where function intentionally returns “not empty”.
- **Study notes:** Useful when validating behavior changes around startup driver detection.

## `sources/virtualization-containers/moby/daemon/graphdriver/driver_unsupported.go`
- **Purpose:** Fallback priority for unsupported OS targets.
- **Important symbols/config:** Build tag `!linux && !windows && !freebsd`; `priority = "unsupported"`.
- **Dependencies:** Selected only on non-supported platforms at compile time.
- **Integration role:** Makes `New()` probe an intentionally unsupported name, leading to not-supported flow.
- **Risks:** Behavior depends on what drivers are still registered on that platform; mostly guardrail.
- **Study notes:** Confirms unsupported platforms fail predictably rather than implicitly choosing random drivers.

## `sources/virtualization-containers/moby/daemon/graphdriver/driver_windows.go`
- **Purpose:** Windows-specific driver priority.
- **Important symbols/config:** `priority = "windowsfilter"`.
- **Dependencies:** Consumed by `New()` probing logic.
- **Integration role:** Pins Windows default to `windowsfilter`.
- **Risks:** If unavailable/misconfigured, startup falls through to other registered drivers (if any) or errors.
- **Study notes:** Cross-check with Windows driver registration package for actual availability.

## `sources/virtualization-containers/moby/daemon/graphdriver/errors.go`
- **Purpose:** Shared error taxonomy for “driver not supported” classification.
- **Important symbols/config:**
  - Constants: `ErrNotSupported`, `ErrPrerequisites`, `ErrIncompatibleFS` as `NotSupportedError`.
  - Interface `ErrUnSupported` (marker `NotSupported()` method).
  - `IsDriverNotSupported(err)` type-check helper.
- **Dependencies:** Used by `New()` fallback loops to decide whether to continue probing or fail hard.
- **Integration role:** Standardizes soft-failure vs hard-failure during driver init.
- **Risks:** Type-based detection means wrapped errors must preserve/support this type; otherwise fallback behavior may break.
- **Study notes:** Follow error wrapping patterns in driver implementations to ensure compatibility with `IsDriverNotSupported`.

## `sources/virtualization-containers/moby/daemon/graphdriver/fsdiff.go`
- **Purpose:** “Naive” diff implementation that upgrades a `ProtoDriver` into full `Driver` diff capabilities via filesystem traversal/tar.
- **Important symbols/config:**
  - `NaiveDiffDriver` with `IDMap` and `BestEffortXattrs`.
  - `NewNaiveDiffDriver(...)`.
  - Methods: `Diff`, `Changes`, `ApplyDiff`, `DiffSize`.
  - `ApplyUncompressedLayer` var alias (injectable/testable unpack function).
- **Dependencies:** `moby/go-archive` (tar/diff), `chrootarchive` (apply layer), `compression`, `ioutils` wrappers, `containerd/log`, `user.IdentityMapping`.
- **Integration role:** Compatibility wrapper for drivers lacking native diff APIs; central for image layer export/import behavior.
- **Risks/edge cases:**
  - Explicit `time.Sleep` hack in `Diff` to avoid mtime-second precision races; can impact throughput.
  - Correctness depends on balanced `Get/Put`; leaks/unmount issues if control flow changes.
  - `BestEffortXattrs` may hide xattr failures, producing subtly broken layers.
- **Study notes:** Key file for layer correctness/performance; compare with specialized/native diff implementations when debugging slow diff/apply paths.

## `sources/virtualization-containers/moby/daemon/graphdriver/utils.go`
- **Purpose:** Parse `storage-opt` `key=value` entries.
- **Important symbols/config:** `ParseStorageOptKeyValue(opt)` using `strings.Cut` and `TrimSpace`.
- **Dependencies:** stdlib `strings`, `fmt`.
- **Integration role:** Shared input normalization for driver storage options.
- **Risks:** Accepts empty key/value if `=` exists (e.g., `"=x"`, `"k="`), leaving stricter validation to callers.
- **Study notes:** Minimal parser by design; look at caller-side validation for semantic constraints.

## `sources/virtualization-containers/moby/daemon/graphdriver/utils_test.go`
- **Purpose:** Unit tests for `ParseStorageOptKeyValue`.
- **Important symbols/config:** `TestParseKeyValueOpt` checks invalid no-`=` inputs and valid multi-`=` / whitespace cases.
- **Dependencies:** stdlib `testing`.
- **Integration role:** Locks in permissive parsing behavior (split once on first `=`).
- **Risks:** No coverage for empty key/value accepted cases, so caller assumptions may diverge.
- **Study notes:** Good reference for expected parsing contract: syntax-level parse only, not semantic validation.

