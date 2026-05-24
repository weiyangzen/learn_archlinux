# Research: sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo_unsupported.go

Source group: `group-028920-63aa51be84d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/LICENSE](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/LICENSE)
- **Purpose:** Declares Apache License 2.0 terms for this vendored `mountinfo` package.
- **Important terms:** Copyright + patent grants, redistribution conditions, NOTICE handling, trademark limits, warranty/liability disclaimers.
- **Dependencies:** None in code; legal dependency for compliant redistribution.
- **Integration role:** Governs how containerd can vendor/modify/distribute this code.
- **Risks:** Non-compliance risk if license text/attribution/NOTICE requirements are not preserved.
- **Study notes:** Section 4 (Redistribution) and Section 3 (Patent termination on litigation) are the most operationally important.

### [sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/doc.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/doc.go)
- **Purpose:** Package-level usage guidance and performance caveats.
- **Important guidance:** Linux-first design; paths for filters must be absolute, symlink-resolved, cleaned.
- **Dependencies discussed:** `/proc/*/mountinfo`, `os.Lstat`, `unix.Statfs`, unmount error handling (`EINVAL`).
- **Integration role:** Sets expected caller behavior and when *not* to parse mountinfo.
- **Risks:** Callers ignoring normalization guidance can get false negatives/mismatches.
- **Study notes:** Explicitly recommends syscall-based checks over mountinfo parsing in common pre/post mount/unmount flows.

### [sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mounted_linux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mounted_linux.go)
- **Purpose:** Linux mount-point detection with fast paths plus fallback.
- **Important symbols:** `MountedFast`, `mountedByOpenat2`, `mountedFast`, internal `mounted`.
- **Dependencies:** `golang.org/x/sys/unix` (`Openat2`, `RESOLVE_NO_XDEV`, errno values), path normalization helper.
- **Integration role:** Fast detection path for `Mounted`; avoids full mountinfo parse when possible.
- **Risks:** On kernels without usable `openat2`, fallback `stat` can miss bind mounts; callers must honor `sure` flag from `MountedFast`.
- **Study notes:** `EXDEV` from `openat2` is interpreted as “crossed mount boundary => mount point”.

### [sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mounted_unix.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mounted_unix.go)
- **Purpose:** Shared Unix helpers for stat-based detection, path normalization, and mountinfo fallback.
- **Important symbols:** `mountedByStat`, `normalizePath`, `mountedByMountinfo`.
- **Dependencies:** `unix.Lstat`, `filepath.Abs`, `filepath.EvalSymlinks`, `os.Stat`, `GetMounts(SingleEntryFilter(...))`.
- **Integration role:** Core utility layer reused by Linux/BSD mount checks.
- **Risks:** `mountedByStat` cannot detect Linux bind mounts; `normalizePath` fails on missing/broken symlink targets.
- **Study notes:** Strongly enforces real-path existence before checking mount status.

### [sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo.go)
- **Purpose:** Public API surface and cross-platform `Info` model.
- **Important symbols:** `GetMounts`, `Mounted`, `Info` struct fields (ID/Parent/dev numbers/path/options/fs metadata).
- **Dependencies:** Delegates to platform-specific `parseMountTable`/`mounted`.
- **Integration role:** Stable entry points consumed by higher-level runtime/storage code.
- **Risks:** `Info` field completeness varies by platform implementation.
- **Study notes:** Root path short-circuit in `Mounted` avoids unnecessary syscall/parse work.

### [sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo_bsd.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo_bsd.go)
- **Purpose:** BSD/Darwin mount table parsing and mounted-path check flow.
- **Important symbols:** `parseMountTable`, BSD `mounted` override.
- **Dependencies:** `unix.Getfsstat`, platform `getMountinfo`, shared filters/stat helpers.
- **Integration role:** Non-Linux backend for `GetMounts` and `Mounted`.
- **Risks:** Two-pass `Getfsstat` count/read can race with mount changes; potential snapshot inconsistency.
- **Study notes:** Fast path relies on `mountedByStat` and only falls back if that errors.

### [sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo_filters.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo_filters.go)
- **Purpose:** Filter combinators for selective mountinfo parsing.
- **Important symbols:** `FilterFunc`, `PrefixFilter`, `SingleEntryFilter`, `ParentsFilter`, `FSTypeFilter`.
- **Dependencies:** `strings.HasPrefix`.
- **Integration role:** Performance/control mechanism for `GetMounts` and `mountedByMountinfo`.
- **Risks:** Assumes normalized absolute paths; unnormalized input can over/under-match.
- **Study notes:** `SingleEntryFilter` supports early termination (`stop=true`) for efficient exact lookup.

### [sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo_freebsdlike.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo_freebsdlike.go)
- **Purpose:** FreeBSD/Darwin adapter from `Statfs_t` to `Info`.
- **Important symbols:** `getMountinfo`.
- **Dependencies:** `unix.ByteSliceToString`, `unix.Statfs_t` fields `Mntonname`, `Fstypename`, `Mntfromname`.
- **Integration role:** Platform field mapping used by BSD parser.
- **Risks:** Only populates subset of `Info`; Linux-specific fields remain zero/empty.
- **Study notes:** Minimal projection intentionally limits cross-platform assumptions.

### [sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo_linux.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo_linux.go)
- **Purpose:** Linux `/proc/*/mountinfo` parsing, thread-safe proc path selection, and unescape logic.
- **Important symbols:** `GetMountsFromReader`, `parseMountTable`, `PidMountInfo` (deprecated), `unescape`, `haveProcThreadSelfOnce`.
- **Dependencies:** `bufio.Scanner`, `/proc/thread-self` vs `/proc/self/task/<tid>`, `runtime.LockOSThread`, `unix.Gettid`.
- **Integration role:** Primary Linux implementation backing public `GetMounts`.
- **Risks:** Parsing robustness depends on kernel field format; scanner token limits could matter on extreme line lengths; `PidMountInfo` is deprecated; error-format strings in `unescape` appear malformed (`%q` with missing arg).
- **Study notes:** Uses OS-thread lock so `/proc/thread-self` maps to the active thread namespace consistently during read.

### [sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo_openbsd.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo_openbsd.go)
- **Purpose:** OpenBSD-specific `Statfs_t` to `Info` mapping.
- **Important symbols:** `getMountinfo`.
- **Dependencies:** OpenBSD field names `F_mntonname`, `F_fstypename`, `F_mntfromname`.
- **Integration role:** Platform adapter used by BSD parser under OpenBSD build.
- **Risks:** Same partial `Info` population caveat as other BSD-like adapters.
- **Study notes:** Exists because OpenBSD struct field names differ from FreeBSD/Darwin.

### [sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo_unsupported.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo_unsupported.go)
- **Purpose:** Explicit fallback for unsupported non-Windows, non-Unix targets.
- **Important symbols:** `errNotImplemented`, stub `parseMountTable`, stub `mounted`.
- **Dependencies:** `runtime.GOOS/GOARCH` for error message.
- **Integration role:** Compile-time portability guard with clear failure mode.
- **Risks:** Feature unavailable on these targets by design.
- **Study notes:** Better failure semantics than silent noop for unsupported Unix-like platforms.

### [sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo_windows.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/vendor/github.com/moby/sys/mountinfo/mountinfo_windows.go)
- **Purpose:** Windows stub implementation.
- **Important symbols:** `parseMountTable` returns `(nil, nil)`, `mounted` returns `(false, nil)`.
- **Dependencies:** None.
- **Integration role:** Allows callers to run on Windows without hard errors.
- **Risks:** Silent “no mounts / not mounted” semantics can mask unsupported behavior if callers expect Linux-like guarantees.
- **Study notes:** Comment explicitly chooses no-error behavior; callers should branch by platform if strict correctness is required.

