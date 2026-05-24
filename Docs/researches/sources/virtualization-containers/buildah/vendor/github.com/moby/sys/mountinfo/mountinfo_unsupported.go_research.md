# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/sys/mountinfo/mountinfo_unsupported.go

Source group: `group-027775-cdf5cc9dd4e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/mountinfo/LICENSE`
- Purpose: Third-party licensing for vendored `moby/sys/mountinfo` code under Apache License 2.0.
- Important symbols/configuration: Defines legal terms (`Work`, `Derivative Works`, `Contribution`), copyright/patent grants, redistribution conditions, warranty/liability disclaimers.
- Dependencies: Legal compliance process rather than runtime code.
- Integration role: Governs how this vendored package can be redistributed/modified inside Buildah.
- Risks: Packaging/compliance risk if LICENSE/NOTICE obligations are missed in downstream redistribution.
- Study notes: Section 4 redistribution clauses and Section 3 patent termination are the key operational/legal points.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/mountinfo/doc.go`
- Purpose: Package-level behavior and usage guidance for mount inspection.
- Important symbols/configuration: Describes `GetMounts`, filter expectations (absolute, symlink-resolved, clean paths), and when not to parse mountinfo.
- Dependencies: Linux `/proc/*/mountinfo`; mentions syscall/device-stat alternatives.
- Integration role: Sets caller expectations and performance guidance for all exported APIs.
- Risks: Misuse from unnormalized paths or unnecessary mountinfo parsing can cause incorrect results/perf overhead.
- Study notes: The “don’t parse mountinfo unless needed” section is a practical decision tree.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/mountinfo/mounted_linux.go`
- Purpose: Linux mountpoint detection with fast-path logic and fallback.
- Important symbols/configuration: `MountedFast`, `mountedByOpenat2`, `mountedFast`, `mounted`; special-cases `/`.
- Dependencies: `golang.org/x/sys/unix` (`openat2`, `RESOLVE_NO_XDEV`, `Lstat` path wrapping), `normalizePath`.
- Integration role: First-line mount check for Linux callers; `Mounted` uses this path then falls back to parsing mountinfo.
- Risks: `openat2` unavailable/unsupported on older kernels; stat-based fallback cannot reliably detect bind mounts; callers must respect `sure` flag from `MountedFast`.
- Study notes: `EXDEV` from `openat2` is used as positive mount boundary signal.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/mountinfo/mounted_unix.go`
- Purpose: Shared Unix helpers for stat-based detection, path normalization, and mountinfo fallback.
- Important symbols/configuration: Build tag `linux || freebsd || openbsd || darwin`; `mountedByStat`, `normalizePath`, `mountedByMountinfo`.
- Dependencies: `unix.Lstat`, `filepath.Abs/EvalSymlinks/Dir`, `GetMounts(SingleEntryFilter(...))`.
- Integration role: Core helper layer reused by Linux/BSD mount detection flows.
- Risks: Stat device comparison misses Linux bind mounts; `normalizePath` enforces existence (`os.Stat`) and can fail on broken/nonexistent paths.
- Study notes: Normalization contract is strict and consistent with docs.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/mountinfo/mountinfo.go`
- Purpose: Public API surface and mount metadata model.
- Important symbols/configuration: `GetMounts`, `Mounted`, and `Info` struct fields (`ID`, `Parent`, `Major/Minor`, `Mountpoint`, `FSType`, etc.).
- Dependencies: Delegates to platform-specific `parseMountTable` and internal `mounted`.
- Integration role: Stable abstraction that hides OS-specific parsing/detection internals.
- Risks: `Mounted` returns errors for nonexistent paths; consumers must handle false/error correctly.
- Study notes: `Info` is broad enough for Linux and partially populated on BSD-like systems.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/mountinfo/mountinfo_bsd.go`
- Purpose: BSD/Darwin mount table parsing and mounted check flow.
- Important symbols/configuration: Build tag `freebsd || openbsd || darwin`; `parseMountTable` via `unix.Getfsstat`; BSD `mounted` path.
- Dependencies: `getMountinfo` platform adapter, optional `FilterFunc`.
- Integration role: Non-Linux implementation backing the same exported API.
- Risks: Partial `Info` population compared to Linux; behavior depends on `getMountinfo` field mapping correctness per OS.
- Study notes: Filter is applied post-conversion similarly to Linux flow.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/mountinfo/mountinfo_filters.go`
- Purpose: Reusable predicates to reduce parsing scope and caller-side filtering.
- Important symbols/configuration: `FilterFunc`, `PrefixFilter`, `SingleEntryFilter`, `ParentsFilter`, `FSTypeFilter`.
- Dependencies: `strings.HasPrefix`.
- Integration role: Performance and ergonomics layer used by `GetMounts` and internal helpers like `mountedByMountinfo`.
- Risks: Prefix logic assumes normalized absolute paths; `ParentsFilter` is simple prefix-based and may be sensitive to path boundary semantics if callers provide non-clean paths.
- Study notes: `SingleEntryFilter` enables early stop for fast lookup patterns.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/mountinfo/mountinfo_freebsdlike.go`
- Purpose: FreeBSD/Darwin `Statfs_t` to `Info` mapper.
- Important symbols/configuration: Build tag `freebsd || darwin`; `getMountinfo`.
- Dependencies: `unix.ByteSliceToString` and struct fields `Mntonname/Fstypename/Mntfromname`.
- Integration role: OS-field adaptation used by BSD parser.
- Risks: Only maps `Mountpoint`, `FSType`, `Source`; other `Info` fields remain zero-values.
- Study notes: Minimal mapping reflects platform data model differences.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/mountinfo/mountinfo_linux.go`
- Purpose: Linux mountinfo parser and procfs source selection logic.
- Important symbols/configuration: `GetMountsFromReader`, `parseMountTable`, `PidMountInfo` (deprecated), `unescape`, `haveProcThreadSelfOnce`.
- Dependencies: `bufio.Scanner`, `/proc/thread-self/mountinfo` fallback chain, `runtime.LockOSThread`, `unix.Gettid`.
- Integration role: Main Linux backend feeding `GetMounts` and mount-based fallbacks.
- Risks: Scanner token-size limits on unusually long lines; parsing robustness depends on separator detection logic; deprecated API still present; malformed escape sequences return hard errors.
- Study notes: Thread lock is critical to keep `/proc/thread-self` stable while reading in multithreaded Go runtimes.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/mountinfo/mountinfo_openbsd.go`
- Purpose: OpenBSD-specific `Statfs_t` to `Info` mapper.
- Important symbols/configuration: `getMountinfo` with OpenBSD field names `F_mntonname/F_fstypename/F_mntfromname`.
- Dependencies: `unix.ByteSliceToString`.
- Integration role: OpenBSD adapter consumed by BSD parser.
- Risks: Same partial-field population limitation as other BSD-like adapters.
- Study notes: Separate file exists because OpenBSD struct field names differ from FreeBSD/Darwin.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/mountinfo/mountinfo_unsupported.go`
- Purpose: Explicit behavior for unsupported non-Windows/non-Unix targets.
- Important symbols/configuration: Build tag excludes windows/linux/freebsd/openbsd/darwin; `errNotImplemented`; stub `parseMountTable` and `mounted`.
- Dependencies: `runtime.GOOS/GOARCH` for error text.
- Integration role: Clear fail-fast path on unsupported platforms.
- Risks: Callers must handle `not implemented` errors to avoid silent feature loss.
- Study notes: Better failure semantics than silent success for unknown targets.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/mountinfo/mountinfo_windows.go`
- Purpose: Windows stub implementation.
- Important symbols/configuration: `parseMountTable` returns `(nil, nil)` intentionally; `mounted` returns `(false, nil)`.
- Dependencies: None.
- Integration role: Keeps API callable on Windows without platform errors.
- Risks: Silent no-op semantics may hide unsupported behavior unless callers explicitly validate returned data.
- Study notes: Contrast with unsupported target file: Windows chooses compatibility over explicit failure.

