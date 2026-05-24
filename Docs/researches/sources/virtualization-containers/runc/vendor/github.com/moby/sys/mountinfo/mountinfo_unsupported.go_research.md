# Research: sources/virtualization-containers/runc/vendor/github.com/moby/sys/mountinfo/mountinfo_unsupported.go

Source group: `group-037108-efaa0628a59c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/mountinfo/LICENSE`
- **Purpose:** Third-party licensing for vendored `moby/sys/mountinfo` code (Apache 2.0).
- **Important symbols/configuration:** Apache 2.0 grants copyright + patent license; redistribution requires preserving notices and license text.
- **Dependencies:** Legal/compliance dependency, not runtime code.
- **Integration role:** Governs how this vendored package can be used, modified, and redistributed inside `runc`.
- **Risks:** Compliance risk if NOTICE/license obligations are missed in redistribution.
- **Study notes:** Section 3 patent termination and Section 4 redistribution conditions are the operationally important parts for downstream packaging.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/mountinfo/doc.go`
- **Purpose:** Package-level behavior contract and usage guidance for mount inspection.
- **Important symbols/configuration:** Linux-first semantics; path requirements for filters (absolute, symlink-resolved, cleaned); explicit anti-patterns where mountinfo parsing is unnecessary.
- **Dependencies:** References `/proc/*/mountinfo`, `os.Stat/Lstat`, `unix.Statfs` at conceptual level.
- **Integration role:** Sets correct caller expectations for `GetMounts`/`Mounted` usage and performance tradeoffs.
- **Risks:** Caller misuse if paths are not normalized; unnecessary parsing can cause avoidable overhead.
- **Study notes:** The “do not parse mountinfo for X” list is key to understanding why fast-path APIs exist.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/mountinfo/mounted_linux.go`
- **Purpose:** Linux mountpoint detection with fast-path logic and fallback.
- **Important symbols/configuration:** `MountedFast`, `mountedByOpenat2`, `mountedFast`, `mounted`; `openat2` with `RESOLVE_NO_XDEV`; root path short-circuit.
- **Dependencies:** `golang.org/x/sys/unix` (`Openat2`, flags), `os`, `filepath`.
- **Integration role:** Primary Linux decision path for `Mounted`; prefers cheap detection before full table parse.
- **Risks:** On kernels lacking/limiting `openat2`, falls back to `stat` which misses bind mounts (possible false negatives unless `sure` true).
- **Study notes:** `MountedFast` returns `(mounted, sure, err)`; callers must honor `sure`.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/mountinfo/mounted_unix.go`
- **Purpose:** Shared Unix helpers for path normalization and stat-based mount detection.
- **Important symbols/configuration:** `mountedByStat`, `normalizePath`, `mountedByMountinfo`; build tags include linux/freebsd/openbsd/darwin.
- **Dependencies:** `unix.Lstat`, `filepath.Abs/EvalSymlinks/Dir`, `os.Stat`.
- **Integration role:** Supplies reusable primitives used by Linux and BSD-like platform-specific flows.
- **Risks:** `mountedByStat` cannot detect Linux bind mounts; `normalizePath` resolves symlinks (behavior-sensitive for callers expecting link paths).
- **Study notes:** `normalizePath` enforces existence via `os.Stat`, so non-existent path errors are intentional API behavior.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/mountinfo/mountinfo.go`
- **Purpose:** Public package API surface and mount metadata model.
- **Important symbols/configuration:** `GetMounts`, `Mounted`, and `Info` struct fields (`ID`, `Parent`, `Major/Minor`, `Mountpoint`, `FSType`, etc.).
- **Dependencies:** Delegates to platform-specific `parseMountTable`/`mounted`.
- **Integration role:** Stable abstraction layer used by consumers; hides OS-specific parsing internals.
- **Risks:** `Info` field completeness varies by platform implementation; callers must not assume all Linux fields are meaningful on BSD/Windows stubs.
- **Study notes:** `Mounted("/")` is hardcoded true; all other logic is delegated.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/mountinfo/mountinfo_bsd.go`
- **Purpose:** BSD/darwin mount table parsing and mounted-path flow.
- **Important symbols/configuration:** `parseMountTable` via `unix.Getfsstat`; filter skip/stop handling; `mounted` stat-first fallback.
- **Dependencies:** `golang.org/x/sys/unix` `Getfsstat`; shared helpers `normalizePath`, `mountedByStat`, `mountedByMountinfo`.
- **Integration role:** Platform backend equivalent to Linux parser, with BSD-native syscalls.
- **Risks:** Limited `Info` population (depends on `getMountinfo`); behavior differs from Linux mountinfo richness.
- **Study notes:** Filter is applied after `getMountinfo`, consistent with Linux pattern.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/mountinfo/mountinfo_filters.go`
- **Purpose:** Reusable filtering primitives for selective mount table parsing.
- **Important symbols/configuration:** `FilterFunc`, `PrefixFilter`, `SingleEntryFilter`, `ParentsFilter`, `FSTypeFilter`.
- **Dependencies:** `strings` prefix checks.
- **Integration role:** Performance and query-shaping layer used by `GetMounts` and helpers (`mountedByMountinfo` uses `SingleEntryFilter`).
- **Risks:** Filters assume normalized absolute paths; incorrect input can silently under-match/over-match.
- **Study notes:** `PrefixFilter` uses `m.Mountpoint+"/"` and `prefix+"/"` to avoid `/foo` matching `/foobar`.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/mountinfo/mountinfo_freebsdlike.go`
- **Purpose:** FreeBSD/darwin adapter converting `Statfs_t` to package `Info`.
- **Important symbols/configuration:** `getMountinfo` maps `Mntonname`, `Fstypename`, `Mntfromname`.
- **Dependencies:** `golang.org/x/sys/unix` byte-slice string conversion.
- **Integration role:** OS-specific field extraction used by BSD parser.
- **Risks:** Only a subset of `Info` is filled, reducing parity with Linux fields.
- **Study notes:** Minimal mapping indicates intentional cross-platform API with variable data depth.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/mountinfo/mountinfo_linux.go`
- **Purpose:** Linux parser for `/proc/*/mountinfo`, thread-safe file selection, and unescape logic.
- **Important symbols/configuration:** `GetMountsFromReader`, `parseMountTable`, `PidMountInfo` (deprecated), `unescape`; `haveProcThreadSelfOnce`; `runtime.LockOSThread`.
- **Dependencies:** `bufio.Scanner`, `os`, `runtime`, `strconv`, `strings`, `sync`, `golang.org/x/sys/unix`.
- **Integration role:** Core Linux implementation behind `GetMounts`; handles kernel/version/proc-layout differences.
- **Risks:** Scanner line-length limit could fail on extremely long mountinfo lines; parser tolerates some numeric parse errors by ignoring them; manual separator search works around historical CIFS space bug but increases complexity.
- **Study notes:** `parseMountTable` prefers `/proc/thread-self/mountinfo`, then `/proc/self/task/<tid>/mountinfo`, then `/proc/self/mountinfo` for namespace edge cases.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/mountinfo/mountinfo_openbsd.go`
- **Purpose:** OpenBSD adapter converting `Statfs_t` to `Info`.
- **Important symbols/configuration:** `getMountinfo` maps `F_mntonname`, `F_fstypename`, `F_mntfromname`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** OpenBSD-specific equivalent to freebsd/darwin mapping.
- **Risks:** Same partial-field limitation as other BSD-like adapters.
- **Study notes:** Struct field names differ from freebsd/darwin, requiring separate file rather than shared build target.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/mountinfo/mountinfo_unsupported.go`
- **Purpose:** Explicit behavior for non-supported non-Windows platforms.
- **Important symbols/configuration:** `errNotImplemented`; stub `parseMountTable`/`mounted` return that error.
- **Dependencies:** `fmt`, `runtime`.
- **Integration role:** Prevents silent success on unknown GOOS/GOARCH; surfaces unsupported status.
- **Risks:** Callers must handle runtime “not implemented” errors gracefully.
- **Study notes:** Error includes `GOOS/GOARCH`, useful for diagnostics in cross-compiles.

## `sources/virtualization-containers/runc/vendor/github.com/moby/sys/mountinfo/mountinfo_windows.go`
- **Purpose:** Windows stub behavior.
- **Important symbols/configuration:** `parseMountTable` returns `(nil, nil)` intentionally; `mounted` returns `(false, nil)`.
- **Dependencies:** None beyond package scope.
- **Integration role:** Keeps API callable on Windows without hard failure.
- **Risks:** Silent no-data semantics can mask unsupported expectations unless caller checks platform behavior.
- **Study notes:** This differs from `mountinfo_unsupported.go` (erroring); Windows is treated as a shallow supported target.

