# Research: sources/virtualization-containers/moby/vendor/github.com/moby/sys/mountinfo/mountinfo_freebsdlike.go

Source group: `group-033844-353ded07c8ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/mountinfo/LICENSE`
- **Purpose:** Declares Apache License 2.0 terms for this vendored `mountinfo` component.
- **Important clauses:** Copyright + patent grants, redistribution conditions (`LICENSE`/NOTICE retention, modified-file notices), patent termination on litigation, warranty/liability disclaimers.
- **Dependencies/configuration:** Legal artifact, no runtime code dependency.
- **Integration role:** Governs how Moby can ship/modify this vendored package and what downstream redistributors must preserve.
- **Risks:** Compliance risk if NOTICE/attribution obligations are missed when redistributing modified vendor code.
- **Study notes:** For audits, pair this with any package-level `NOTICE` and repository third-party license inventory.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/mountinfo/doc.go`
- **Purpose:** Package-level usage guidance and scope statement (Linux-first, limited BSD/OpenBSD/Windows support).
- **Important symbols/configuration:** Operational recommendations around `Mounted`, path normalization expectations (`Abs` + `EvalSymlinks`), and when *not* to parse mountinfo.
- **Dependencies:** References `os`, `syscall.Stat_t`, and `unix.Statfs` concepts (documentation only).
- **Integration role:** Defines intended call patterns and performance posture for consumers.
- **Risks:** Callers that ignore path normalization or overuse mountinfo parsing may see false negatives, namespace confusion, and avoidable overhead.
- **Study notes:** Treat this as design intent; check implementation parity with documented “don’t parse when unnecessary” guidance.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/mountinfo/mounted_linux.go`
- **Purpose:** Linux mount-point detection with fast-path heuristics before parsing `/proc`.
- **Important symbols/configuration:** `MountedFast`, `mountedByOpenat2`, internal `mountedFast`, `mounted`; uses `openat2(RESOLVE_NO_XDEV)` then `stat` fallback.
- **Dependencies:** `golang.org/x/sys/unix` (`Openat2`, flags/errors), `os`, `filepath`, `normalizePath`, `mountedByMountinfo`.
- **Integration role:** Performance-critical front door for `Mounted` on Linux; trades certainty vs speed via `(mounted, sure, err)`.
- **Risks:** On kernels lacking/limiting `openat2`, certainty drops; `stat` path misses bind mounts (false negatives) unless fallback parsing is used.
- **Study notes:** `Mounted` is safer API for callers who do not want to reason about the `sure` flag.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/mountinfo/mounted_unix.go`
- **Purpose:** Shared Unix helpers for path normalization, stat-based mount detection, and mountinfo fallback.
- **Important symbols/configuration:** Build tags `linux||freebsd||openbsd||darwin`; `mountedByStat`, `normalizePath`, `mountedByMountinfo`.
- **Dependencies:** `unix.Lstat`, `filepath.Abs/EvalSymlinks/Dir`, `os.Stat`, `GetMounts(SingleEntryFilter)`.
- **Integration role:** Common substrate reused by Linux/BSD mounted checks.
- **Risks:** `mountedByStat` cannot detect Linux bind mounts; `normalizePath` requires path to exist and symlink resolution to succeed.
- **Study notes:** Normalization enforces strict canonical paths, consistent with package docs and filter assumptions.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/mountinfo/mountinfo.go`
- **Purpose:** Core public API surface and mount metadata model.
- **Important symbols/configuration:** `GetMounts`, `Mounted`, `Info` struct fields (`ID`, `Parent`, `Major/Minor`, `Root`, `Mountpoint`, options, FS/source).
- **Dependencies:** Delegates to OS-specific `parseMountTable`/`mounted`.
- **Integration role:** Stable abstraction layer so callers avoid OS parsing details.
- **Risks:** `Info` field completeness varies by platform implementation; root path special-cased in `Mounted`.
- **Study notes:** For cross-platform consumers, rely only on fields populated by target OS implementation.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/mountinfo/mountinfo_bsd.go`
- **Purpose:** BSD/darwin mount table parsing via `getfsstat`.
- **Important symbols/configuration:** Build tags `freebsd||openbsd||darwin`; `parseMountTable`, BSD-specific `mounted`.
- **Dependencies:** `unix.Getfsstat`, per-platform `getMountinfo`, shared filter flow.
- **Integration role:** OS backend equivalent of Linux parser, with same filter contract.
- **Risks:** Snapshot timing/races inherent to mount table reads; fallback parsing still used if stat fast path errors.
- **Study notes:** `mountedByStat` is considered reliable for FreeBSD/OpenBSD in comments, unlike Linux bind-mount caveat.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/mountinfo/mountinfo_filters.go`
- **Purpose:** Reusable filtering primitives to reduce mount table scan cost.
- **Important symbols/configuration:** `FilterFunc`, `PrefixFilter`, `SingleEntryFilter`, `ParentsFilter`, `FSTypeFilter`.
- **Dependencies:** `strings` prefix matching.
- **Integration role:** Injected into `GetMounts`/`GetMountsFromReader` to skip/early-stop entries.
- **Risks:** Callers must pass normalized absolute paths; `ParentsFilter` is simple prefix logic and may need careful path boundary reasoning in edge cases.
- **Study notes:** `SingleEntryFilter` enables fast early stop for direct mountpoint existence checks.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/mountinfo/mountinfo_freebsdlike.go`
- **Purpose:** FreeBSD/darwin `Statfs_t` to `Info` adapter.
- **Important symbols/configuration:** Build tags `freebsd||darwin`; `getMountinfo`.
- **Dependencies:** `unix.ByteSliceToString` and `Statfs_t` fields (`Mntonname`, `Fstypename`, `Mntfromname`).
- **Integration role:** Platform field mapping used by BSD parser loop.
- **Risks:** Only a subset of `Info` is populated here (no Linux-like IDs/options).
- **Study notes:** Consumers needing rich metadata cannot assume Linux-level detail on these OSes.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/mountinfo/mountinfo_linux.go`
- **Purpose:** Linux parser for `/proc/*/mountinfo`, thread-safe proc path selection, and helper utilities.
- **Important symbols/configuration:** `GetMountsFromReader`, `parseMountTable`, `PidMountInfo` (deprecated), `unescape`, `haveProcThreadSelf` cache + `sync.Once`.
- **Dependencies:** `bufio.Scanner`, `runtime.LockOSThread`, `unix.Gettid`, `/proc/thread-self` and fallback `/proc/self/task/<tid>/...`.
- **Integration role:** Main Linux backend powering `GetMounts` and fallback path in mount detection.
- **Risks:** Parsing robustness depends on kernel format assumptions; scanner token limits could matter with extremely long lines; legacy-space workaround for old CIFS quirks; `unescape` error text has minor formatting oddities.
- **Study notes:** Thread locking is critical: ensures `/proc/thread-self`/`task/<tid>` stays tied to live thread during read.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/mountinfo/mountinfo_openbsd.go`
- **Purpose:** OpenBSD-specific `Statfs_t` to `Info` mapping.
- **Important symbols/configuration:** `getMountinfo` with OpenBSD field names (`F_mntonname`, `F_fstypename`, `F_mntfromname`).
- **Dependencies:** `unix.ByteSliceToString`.
- **Integration role:** Used by BSD parser to normalize OpenBSD struct layout into shared `Info`.
- **Risks:** Same metadata sparsity as other BSD-like adapters.
- **Study notes:** Separate file exists because OpenBSD struct field names differ from FreeBSD/darwin.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/mountinfo/mountinfo_unsupported.go`
- **Purpose:** Fallback backend for non-Windows, non-Linux/BSD/darwin targets.
- **Important symbols/configuration:** Build tag negation; `errNotImplemented`; stub `parseMountTable`/`mounted`.
- **Dependencies:** `runtime` for GOOS/GOARCH in error text.
- **Integration role:** Explicitly surfaces unsupported-platform behavior to callers.
- **Risks:** Feature unavailable; callers must handle deterministic “not implemented” errors.
- **Study notes:** Better than silent success for unsupported Unix-like targets.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/sys/mountinfo/mountinfo_windows.go`
- **Purpose:** Windows stub implementation.
- **Important symbols/configuration:** `parseMountTable` returns `(nil, nil)`; `mounted` returns `(false, nil)`.
- **Dependencies:** None.
- **Integration role:** Keeps API callable on Windows without hard failure.
- **Risks:** Silent “no mounts / not mounted” semantics can hide unsupported behavior if callers expect parity with Linux.
- **Study notes:** Distinct from `mountinfo_unsupported.go`; Windows intentionally avoids returning errors here.

