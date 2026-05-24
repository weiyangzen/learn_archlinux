# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/mount/sharedsubtree_linux.go

Source group: `group-037581-0879552e6dba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/mount/flags.go`
- **Purpose:** Central parser/normalizer for mount option strings (`fstab`-style), including tmpfs-specific validation and deduplication.
- **Important symbols/config:**
  - `flags` map: option name -> `{clear bool, flag int}`; models set/clear semantics (`ro` vs `rw`, `suid` vs `nosuid`).
  - `validFlags`: allowed tmpfs key/value options (`size`, `mode`, `uid`, etc., plus empty key).
  - `propagationFlags`: bind/propagation options treated as mutually exclusive class.
  - `MergeTmpfsOptions`: reverse-scan dedupe; keeps last effective occurrence per flag class/key.
  - `ParseOptions`: splits option CSV into bitmask + remaining data string.
  - `ParseTmpfsOptions`: validates parsed data entries against `validFlags`.
- **Dependencies:** `fmt`, `strings`; platform constants from `flags_*`.
- **Integration role:** Shared option handling layer used by mount entry points before syscall/C bindings.
- **Risks:** 
  - `MergeTmpfsOptions` prepending (`append([]string{...}, newOptions...)`) is O(n²) for large option lists.
  - Validation is intentionally strict for tmpfs; unknown keys hard-fail.
- **Study notes:** Last option wins; propagation options are collapsed via special collision key `-1`.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/mount/flags_freebsd.go`
- **Purpose:** FreeBSD constant bindings for mount flags.
- **Important symbols/config:** Maps generic names (`RDONLY`, `NOSUID`, `REMOUNT`, etc.) to `unix.MNT_*`; unsupported Linux-style flags are defined as `0`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Enables shared parsing/business logic to compile on FreeBSD with degraded feature set where unsupported.
- **Risks:** Zero-valued unsupported flags make some options effectively no-op instead of explicit error.
- **Study notes:** `mntDetach = unix.MNT_FORCE` differs semantically from Linux lazy detach.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/mount/flags_linux.go`
- **Purpose:** Linux constant bindings for full mount and propagation feature set.
- **Important symbols/config:** Defines all main flags and recursive variants (`RBIND`, `RPRIVATE`, `RSHARED`, etc.), plus `mntDetach = unix.MNT_DETACH`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Core platform backend constants consumed by parser and Linux mounter.
- **Risks:** None obvious in mapping; behavior depends on kernel support/namespace permissions.
- **Study notes:** `RBIND`/recursive propagation are expressed as bitwise combinations with `MS_REC`.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/mount/flags_unsupported.go`
- **Purpose:** Fallback constants for non-Linux/non-FreeBSD builds.
- **Important symbols/config:** All flags set to `0`; build tag `!linux && !freebsd`.
- **Dependencies:** None.
- **Integration role:** Keeps package buildable on unsupported OSes even though runtime mount ops panic elsewhere.
- **Risks:** Silent no-op flag values can mask unsupported semantics at compile-time.
- **Study notes:** Contains `RELATIVE` (not used in other files), likely compatibility leftover/typo artifact.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/mount/mount.go`
- **Purpose:** Public mount/unmount orchestration and error wrapper type.
- **Important symbols/config:**
  - `mountError` with `Error`, `Cause`, `Unwrap`.
  - `Mount`: skips mounting if target already mounted unless remount requested.
  - `ForceMount`: always attempts mount.
  - `Unmount`/`ForceUnmount`: call `unmount(..., mntDetach)`.
  - `RecursiveUnmount`: depth-first-ish by mountpoint length.
- **Dependencies:** `cmp`, `slices`, `strconv`, `strings`, `logrus`; internal `Mounted`, `GetMounts`, `mount`, `unmount`.
- **Integration role:** Main API surface consumed by higher layers.
- **Risks:**
  - `RecursiveUnmount` uses `HasPrefix`, so `/foo` matches `/foobar` (path-boundary false positives).
  - Length-based sorting approximates depth but is path-string heuristic.
- **Study notes:** Deprecated `ForceUnmount` is intentionally identical to `Unmount`.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/mount/mounter_freebsd.go`
- **Purpose:** FreeBSD+cgo mount implementation via `nmount(2)`.
- **Important symbols/config:**
  - Build tag `freebsd && cgo`.
  - `allocateIOVecs` builds C iovec array from key/value option sequence.
  - `mount(...)` converts parsed `data` into `nmount` iov pairs; special-cases `bind` to `nullfs`.
- **Dependencies:** cgo (`sys/mount.h`, etc.), `strings`, `unsafe`, `fmt`.
- **Integration role:** Platform-specific executor behind shared APIs.
- **Risks:**
  - Correctness depends on option encoding expected by `nmount`.
  - cgo path increases complexity and portability constraints.
- **Study notes:** Frees all C strings via deferred `C.free`; bind mounts are represented as `fstype=nullfs,target=<device>`.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/mount/mounter_linux.go`
- **Purpose:** Linux syscall mount executor with remount/propagation/read-only-bind handling.
- **Important symbols/config:**
  - `ptypes`, `pflags`: propagation masks.
  - `broflags`: `MS_BIND|MS_RDONLY` triggers second remount step.
  - `isremount`: treats `MS_REMOUNT` or empty/`none` device as remount-compatible request.
  - `mount(...)`: initial mount/remount-with-data, then propagation remount, then bind-ro remount.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Critical implementation for Linux container/storage workflows.
- **Risks:** Multi-step mount sequence can partially apply state if later step fails.
- **Study notes:** Propagation changes are done with `source=""`, `fstype=""`, and filtered flags (`pflags`).

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/mount/mounter_unsupported.go`
- **Purpose:** Stub for unsupported platforms.
- **Important symbols/config:** Build tag `!linux && !(freebsd && cgo)`; `mount` panics.
- **Dependencies:** None.
- **Integration role:** Compile-time placeholder only.
- **Risks:** Runtime panic if invoked on unsupported targets.
- **Study notes:** Combined with zeroed flags files to keep API shape portable.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/mount/mountinfo.go`
- **Purpose:** Thin adapter around `moby/sys/mountinfo`.
- **Important symbols/config:** `type Info = mountinfo.Info`, `Mounted` var alias, `GetMounts()` wrapper with nil filter.
- **Dependencies:** `github.com/moby/sys/mountinfo`.
- **Integration role:** Abstracts mount table inspection used by `Mount`, `RecursiveUnmount`, shared-subtree helpers.
- **Risks:** Behavior/format tied to external library and kernel mountinfo availability.
- **Study notes:** Uses alias type, so upstream struct fields/methods are directly exposed.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/mount/sharedsubtree_linux.go`
- **Purpose:** Helpers to enforce Linux shared-subtree propagation modes.
- **Important symbols/config:** `MakeShared`, `MakeRShared`, `MakePrivate`, `MakeRPrivate`, `MakeSlave`, `MakeRSlave`, `MakeUnbindable`, `MakeRUnbindable`, all calling `ensureMountedAs`.
- **Dependencies:** Internal `Mounted`, `mount`, and propagation constants.
- **Integration role:** Convenience layer for mount namespace/propagation setup in container runtimes.
- **Risks:** If target path is not already a mount, it self-bind-mounts (`mount(mnt,mnt,"none",BIND,"")`), which may surprise callers.
- **Study notes:** Final propagation change is done as remount-style call with empty source.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/mount/unmount_unix.go`
- **Purpose:** Unix unmount implementation with retry/backoff.
- **Important symbols/config:** Retries up to 50 times on `EBUSY` with 50ms sleep; treats `EINVAL` and `nil` as success.
- **Dependencies:** `time`, `golang.org/x/sys/unix`.
- **Integration role:** Shared unmount backend for non-Windows builds.
- **Risks:** `EINVAL` is assumed to mean “not mounted”; comment acknowledges it can also indicate invalid flags.
- **Study notes:** Max wait ~2.5s before returning wrapped `mountError`.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/mount/unmount_unsupported.go`
- **Purpose:** Windows stub for unmount.
- **Important symbols/config:** Build tag `windows`; `unmount` panics.
- **Dependencies:** None.
- **Integration role:** Placeholder to satisfy package build on Windows.
- **Risks:** Runtime panic if called.
- **Study notes:** Mirrors unsupported strategy used by `mount` stubs.

