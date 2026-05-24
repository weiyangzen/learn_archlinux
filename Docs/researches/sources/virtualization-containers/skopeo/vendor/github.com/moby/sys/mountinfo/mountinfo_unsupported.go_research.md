# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/mountinfo/mountinfo_unsupported.go

Source group: `group-037363-dde6dd18b033`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/mountinfo/LICENSE`
- **Purpose:** Declares Apache License 2.0 terms for the vendored `moby/sys/mountinfo` code.
- **Important terms/config:** Grants copyright + patent license; requires preserving notices/LICENSE on redistribution; includes patent-termination clause if patent litigation is initiated.
- **Dependencies/integration:** Not code-executed, but governs legal reuse of this vendor subtree in Skopeo builds/distribution.
- **Risks:** Compliance risk if NOTICE/license text handling is missed in downstream packaging.
- **Study notes:** Track this as third-party legal metadata tied to the entire `mountinfo` package.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/mountinfo/doc.go`
- **Purpose:** Package-level guidance for mount discovery APIs and when *not* to parse mount tables.
- **Important symbols/config:** Documents Linux focus, `/proc/self/mountinfo` model, path normalization expectations (`Abs` + `EvalSymlinks`), and recommended alternatives (`stat`, `statfs`, unmount error handling).
- **Dependencies/integration:** Serves as behavioral contract for callers of `Mounted`, `GetMounts`, and filter helpers.
- **Risks:** Misuse if callers pass non-normalized paths or over-rely on mountinfo for operations where cheaper syscall checks are sufficient.
- **Study notes:** This doc is the decision rubric for choosing `MountedFast`/`Mounted` vs syscall-level checks.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/mountinfo/mounted_linux.go`
- **Purpose:** Linux-specific fast mountpoint detection with fallback chaining.
- **Important symbols/config:** `MountedFast`, `mountedByOpenat2`, `mountedFast`, `mounted`; root path short-circuit; `openat2` with `RESOLVE_NO_XDEV`; fallback to `mountedByStat`; final fallback to mountinfo parsing.
- **Dependencies:** `os`, `filepath`, `golang.org/x/sys/unix` (`Openat2`, flags, errors).
- **Integration role:** Performance front-end for `Mounted` on Linux, attempting zero-parse detection first.
- **Risks:** `mountedByStat` can miss bind mounts (false negatives); `openat2` availability/kernel behavior determines certainty (`sure` flag must be respected).
- **Study notes:** The `sure` boolean is critical API semantics; consumers needing certainty should use `Mounted` not raw `MountedFast` unless they handle uncertainty.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/mountinfo/mounted_unix.go`
- **Purpose:** Shared Unix helpers for stat-based mount detection, path normalization, and mountinfo fallback.
- **Important symbols/config:** Build tag `linux || freebsd || openbsd || darwin`; `mountedByStat`, `normalizePath`, `mountedByMountinfo`.
- **Dependencies:** `os`, `filepath`, `golang.org/x/sys/unix`.
- **Integration role:** Common primitives used by OS-specific `mounted(...)` implementations.
- **Risks:** `normalizePath` requires path existence and symlink resolution; may error in container/chroot edge cases. Stat approach still has Linux bind-mount blind spot.
- **Study notes:** This file centralizes “input hygiene” before detection.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/mountinfo/mountinfo.go`
- **Purpose:** Public API entry points and core `Info` model.
- **Important symbols/config:** `GetMounts`, `Mounted`, `Info` struct fields (IDs, dev major/minor, root/mountpoint, options, fs/source).
- **Dependencies:** `os` and private `parseMountTable`/`mounted` selected by build tags.
- **Integration role:** Stable package surface consumed by higher-level code in vendor dependents.
- **Risks:** `Info` completeness varies by platform-specific parser implementations.
- **Study notes:** `Info` maps Linux mountinfo concepts but is reused cross-platform with partial field population.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/mountinfo/mountinfo_bsd.go`
- **Purpose:** BSD/macOS parser using `getfsstat`.
- **Important symbols/config:** Build tag `freebsd || openbsd || darwin`; `parseMountTable` loop with filter `skip/stop`; BSD `mounted(...)` path (stat first, parse fallback).
- **Dependencies:** `golang.org/x/sys/unix` (`Getfsstat`, `Statfs_t`).
- **Integration role:** Replaces Linux `/proc` parser on BSD-like systems while preserving API shape.
- **Risks:** Field parity with Linux is limited; behavior depends on OS `statfs` semantics.
- **Study notes:** Filter abstraction is reused cleanly across Linux and BSD parsers.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/mountinfo/mountinfo_filters.go`
- **Purpose:** Reusable filtering callbacks to reduce parsing work and select relevant mount entries.
- **Important symbols/config:** `FilterFunc`, `PrefixFilter`, `SingleEntryFilter`, `ParentsFilter`, `FSTypeFilter`.
- **Dependencies:** `strings`.
- **Integration role:** Passed into `GetMounts`/`GetMountsFromReader` and consulted after entry parsing.
- **Risks:** Path-prefix logic assumes normalized absolute paths; non-normalized input can produce surprising matches.
- **Study notes:** `SingleEntryFilter` supports early stop optimization for existence checks.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/mountinfo/mountinfo_freebsdlike.go`
- **Purpose:** FreeBSD/Darwin conversion from `Statfs_t` to package `Info`.
- **Important symbols/config:** Build tag `freebsd || darwin`; `getMountinfo` fills `Mountpoint`, `FSType`, `Source`.
- **Dependencies:** `golang.org/x/sys/unix` byte-slice conversion helpers.
- **Integration role:** Platform adapter used by BSD parser loop.
- **Risks:** Only subset of `Info` fields populated on these platforms.
- **Study notes:** Demonstrates intentional cross-platform partial struct population.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/mountinfo/mountinfo_linux.go`
- **Purpose:** Linux parser for mount tables, reader-based parsing API, `/proc/thread-self` selection logic, and path unescaping.
- **Important symbols/config:** `GetMountsFromReader`, `parseMountTable`, `PidMountInfo` (deprecated), `unescape`; `haveProcThreadSelf` cache with `sync.Once`; `runtime.LockOSThread` for thread-self consistency.
- **Dependencies:** `bufio`, `fmt`, `io`, `os`, `runtime`, `strconv`, `strings`, `sync`, `golang.org/x/sys/unix`.
- **Integration role:** Core Linux backend for `GetMounts`; also test/benchmark seam via `GetMountsFromReader`.
- **Risks:** Parser is space-split with backward scan for `-` separator to tolerate historical CIFS-space anomaly; malformed lines fail whole call. `unescape` error messages have string-concatenation quirks (likely minor message-quality bug, not logic break).
- **Study notes:** The thread pinning and `/proc/thread-self` fallback strategy are key for namespace-correct behavior across kernel generations.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/mountinfo/mountinfo_openbsd.go`
- **Purpose:** OpenBSD-specific `Statfs_t` to `Info` adapter.
- **Important symbols/config:** `getMountinfo` uses OpenBSD field names (`F_mntonname`, `F_fstypename`, `F_mntfromname`).
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Plugs into BSD parser in `mountinfo_bsd.go`.
- **Risks:** Same partial-field population constraint as other BSD-like adapters.
- **Study notes:** Separate file exists due to struct-field naming differences from FreeBSD/Darwin.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/mountinfo/mountinfo_unsupported.go`
- **Purpose:** Fallback for non-Windows, non-Linux/BSD/Darwin targets.
- **Important symbols/config:** Build tag negation; `errNotImplemented`; both `parseMountTable` and `mounted` return that error.
- **Dependencies:** `fmt`, `runtime`.
- **Integration role:** Explicitly signals unsupported platforms.
- **Risks:** Callers must handle runtime not-implemented errors on exotic GOOS/GOARCH pairs.
- **Study notes:** Prevents silent behavior drift by failing loudly outside supported OS sets.

## `sources/virtualization-containers/skopeo/vendor/github.com/moby/sys/mountinfo/mountinfo_windows.go`
- **Purpose:** Windows stub implementation.
- **Important symbols/config:** `parseMountTable` returns `(nil, nil)` intentionally; `mounted` returns `(false, nil)`.
- **Dependencies:** None beyond package scope.
- **Integration role:** Allows consumers to compile on Windows without hard failure.
- **Risks:** Silent “no mounts / not mounted” semantics can hide unsupported-feature assumptions in cross-platform callers.
- **Study notes:** Behavior differs from `mountinfo_unsupported.go` (no error), so portability tests should account for this divergence.

