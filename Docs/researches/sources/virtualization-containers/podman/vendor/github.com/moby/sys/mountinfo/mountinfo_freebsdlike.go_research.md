# Research: sources/virtualization-containers/podman/vendor/github.com/moby/sys/mountinfo/mountinfo_freebsdlike.go

Source group: `group-035363-e58de135bd85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/mountinfo/LICENSE`
- **Purpose:** Declares Apache License 2.0 terms for vendored `moby/sys/mountinfo` code.
- **Important symbols/configuration:** Legal terms around `Work`, `Derivative Works`, `Contribution`; redistribution conditions in §4; patent grant/termination in §3.
- **Dependencies:** Legal dependency for downstream redistribution/compliance.
- **Integration role:** Governs how Podman can vendor, modify, and redistribute this package.
- **Risks:** Compliance risk if NOTICE/license text or modification notices are omitted in redistributed artifacts.
- **Study notes:** Key operational obligations are: include license copy, mark modified files, preserve attribution notices, and handle NOTICE file requirements when present.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/mountinfo/doc.go`
- **Purpose:** Package-level usage guidance and performance caveats for mount detection.
- **Important symbols/configuration:** Recommends absolute+resolved+clean paths; warns mountinfo parsing is expensive; lists cases where direct syscalls are preferable.
- **Dependencies:** Linux `/proc/*/mountinfo`, `os.Lstat`, `unix.Statfs` concepts.
- **Integration role:** Defines intended API usage patterns for callers of `Mounted`/`GetMounts`.
- **Risks:** Caller misuse (non-normalized paths, unnecessary parsing) can produce wrong answers or overhead.
- **Study notes:** Treat this as behavioral contract: prefer syscall-based checks before/after mount/unmount operations.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/mountinfo/mounted_linux.go`
- **Purpose:** Linux-specific mountpoint detection fast paths with confidence signaling.
- **Important symbols/configuration:** `MountedFast(path) -> (mounted, sure, err)`, `mountedByOpenat2`, `mountedFast`, `mounted`; uses `openat2(...RESOLVE_NO_XDEV...)` then stat fallback.
- **Dependencies:** `golang.org/x/sys/unix` (`Openat2`, flags/constants), path normalization from `normalizePath`, mountinfo parser fallback.
- **Integration role:** Core decision engine behind `Mounted` on Linux; balances correctness vs speed.
- **Risks:** On kernels lacking reliable `openat2` behavior, stat fallback can miss bind mounts (`sure=false` flow is critical).
- **Study notes:** `sure` is the key API nuance; correctness is guaranteed only when `sure=true` and no error.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/mountinfo/mounted_unix.go`
- **Purpose:** Shared Unix helpers for stat-based mount detection and path normalization.
- **Important symbols/configuration:** `mountedByStat`, `normalizePath`, `mountedByMountinfo`.
- **Dependencies:** `unix.Lstat`, `filepath.Abs/EvalSymlinks/Dir`, `os.Stat`, `GetMounts(SingleEntryFilter(...))`.
- **Integration role:** Utility layer used by Linux and BSD/Darwin implementations.
- **Risks:** `mountedByStat` cannot detect Linux bind mounts; `normalizePath` requires path to exist.
- **Study notes:** Normalization enforces canonical absolute real path before all mount checks.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/mountinfo/mountinfo.go`
- **Purpose:** Public API surface and shared `Info` model.
- **Important symbols/configuration:** `GetMounts(FilterFunc)`, `Mounted(path)`, `Info` fields (IDs, device major/minor, root/mountpoint, fs/source/options).
- **Dependencies:** Delegates to platform `parseMountTable` and `mounted`.
- **Integration role:** Stable entry points consumed by higher-level container/runtime code.
- **Risks:** `Mounted` behavior varies by platform-specific backend capabilities.
- **Study notes:** `Info` is cross-platform but some fields are only meaningful/populated on Linux.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/mountinfo/mountinfo_bsd.go`
- **Purpose:** BSD/Darwin mount table parsing via `getfsstat`.
- **Important symbols/configuration:** `parseMountTable(filter)` loops `unix.Statfs_t`, applies `FilterFunc` skip/stop; BSD `mounted` uses stat fast path then mountinfo fallback.
- **Dependencies:** `unix.Getfsstat`, `getMountinfo` per-OS struct mapping.
- **Integration role:** Non-Linux implementation of same `GetMounts`/`Mounted` contract.
- **Risks:** Partial field population vs Linux schema; filter semantics still apply but with less data.
- **Study notes:** Filter is applied after per-entry conversion, preserving API consistency across OSes.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/mountinfo/mountinfo_filters.go`
- **Purpose:** Reusable filtering primitives for mount enumeration.
- **Important symbols/configuration:** `FilterFunc`, `PrefixFilter`, `SingleEntryFilter`, `ParentsFilter`, `FSTypeFilter`.
- **Dependencies:** `strings.HasPrefix`.
- **Integration role:** Performance and selectivity mechanism for `GetMounts` and mount existence checks.
- **Risks:** Filters assume normalized/canonical paths; prefix semantics can be misused if caller passes non-clean paths.
- **Study notes:** `SingleEntryFilter` uses early-stop optimization; `PrefixFilter` appends `/` to avoid false positives like `/foo` vs `/foobar`.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/mountinfo/mountinfo_freebsdlike.go`
- **Purpose:** FreeBSD/Darwin-specific `Statfs_t` to `Info` field mapping.
- **Important symbols/configuration:** `getMountinfo(entry)` populates `Mountpoint`, `FSType`, `Source`.
- **Dependencies:** `unix.ByteSliceToString`, struct fields `Mntonname`, `Fstypename`, `Mntfromname`.
- **Integration role:** Adapter used by BSD parser to unify output type.
- **Risks:** Only subset of `Info` fields is populated on these OSes.
- **Study notes:** Keeps platform differences isolated to small conversion functions.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/mountinfo/mountinfo_linux.go`
- **Purpose:** Linux parser and `/proc` mountinfo acquisition logic.
- **Important symbols/configuration:** `GetMountsFromReader`, `parseMountTable`, `PidMountInfo` (deprecated), `unescape`; thread-locking around `/proc/thread-self`; fallback to `/proc/self/task/<tid>/...` then `/proc/self/...`.
- **Dependencies:** `bufio.Scanner`, `/proc` filesystem, `runtime.LockOSThread`, `unix.Gettid`, parsing/strconv/strings.
- **Integration role:** Main Linux backend for all mount listing and fallback mount detection.
- **Risks:** Parsing sensitivity to malformed lines; kernel/version edge cases (`cifs` space bug handling); deprecated API may linger in callers.
- **Study notes:** Parser intentionally finds `-` separator from the end to survive legacy space-containing fields; `unescape` handles octal escapes used in mountinfo paths.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/mountinfo/mountinfo_openbsd.go`
- **Purpose:** OpenBSD-specific `Statfs_t` to `Info` mapping.
- **Important symbols/configuration:** `getMountinfo(entry)` uses OpenBSD field names `F_mntonname`, `F_fstypename`, `F_mntfromname`.
- **Dependencies:** `unix.ByteSliceToString`.
- **Integration role:** OpenBSD adapter for shared BSD parser path.
- **Risks:** Same partial-population caveat as other BSD-like mappings.
- **Study notes:** Exists because OpenBSD struct field names differ from FreeBSD/Darwin.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/mountinfo/mountinfo_unsupported.go`
- **Purpose:** Stub backend for non-Windows/non-Linux/non-BSD/non-Darwin targets.
- **Important symbols/configuration:** `errNotImplemented`, `parseMountTable` and `mounted` return that error.
- **Dependencies:** `runtime.GOOS/GOARCH` for error message text.
- **Integration role:** Explicit failure mode on unsupported platforms.
- **Risks:** Callers must handle errors; assuming universal support will break portability.
- **Study notes:** Clear signal path for feature gating by OS.

## `sources/virtualization-containers/podman/vendor/github.com/moby/sys/mountinfo/mountinfo_windows.go`
- **Purpose:** Minimal Windows stub backend.
- **Important symbols/configuration:** `parseMountTable` returns `(nil, nil)`; `mounted` returns `(false, nil)`.
- **Dependencies:** None.
- **Integration role:** Keeps API callable on Windows without hard errors.
- **Risks:** Silent “no mounts / not mounted” semantics can mask unsupported behavior if caller expects Linux-like data.
- **Study notes:** Intentional non-error behavior differs from `mountinfo_unsupported.go`; portability logic should account for this.

