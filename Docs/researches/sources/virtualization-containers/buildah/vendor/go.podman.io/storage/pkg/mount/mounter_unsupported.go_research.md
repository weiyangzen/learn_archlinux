# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/mount/mounter_unsupported.go

Source group: `group-028044-5831f157faef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/mount/flags.go`
- **Purpose:** Central parser/normalizer for mount option strings (`fstab`-style) into bit flags + data payload.
- **Important symbols/config:** `flags` map (`option -> {clear, flag}`), `validFlags` (allowed tmpfs key options), `propagationFlags` (mutually exclusive propagation class), `MergeTmpfsOptions`, `ParseOptions`, `ParseTmpfsOptions`.
- **Dependencies:** `fmt`, `strings` (`Cut`, `SplitSeq`), platform constants from `flags_*`.
- **Integration role:** Used by higher-level `Mount`/`ForceMount` to transform user options; tmpfs validation guards invalid keys before syscall layer.
- **Risks:** Unknown non-flag options are treated as data in `ParseOptions` (intended, but permissive); propagation collision key `-1` assumes single propagation mode; relies on `SplitSeq` behavior with empty segments; `defaults` is dropped in merge path.
- **Study notes:** `clear` semantics implement inverse options (`rw`, `suid`, `dev`, etc.); reverse iteration in `MergeTmpfsOptions` preserves last-wins behavior while deduplicating.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/mount/flags_freebsd.go`
- **Purpose:** FreeBSD-specific mount flag constant bindings.
- **Important symbols/config:** Maps supported flags to `unix.MNT_*`; many Linux-style flags intentionally set to `0` (`BIND`, propagation flags, `NODEV`, etc.); `mntDetach = unix.MNT_FORCE`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Lets shared parser compile on FreeBSD while silently no-oping unsupported semantics.
- **Risks:** Option strings may parse successfully but do nothing when mapped to `0`, which can hide portability differences.
- **Study notes:** `REMOUNT` maps to `MNT_UPDATE`, matching BSD remount model.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/mount/flags_linux.go`
- **Purpose:** Linux-specific mount flag definitions used by parser and syscall layer.
- **Important symbols/config:** Full set of `MS_*` flags including propagation (`SHARED/PRIVATE/SLAVE/UNBINDABLE` and recursive variants), bind, atime, remount; `mntDetach = unix.MNT_DETACH`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Primary constant source for Linux behavior in `mount`, shared-subtree helpers, and option parsing.
- **Risks:** Correctness tightly coupled to kernel semantics of combined flags (e.g., bind+ro remount sequence).
- **Study notes:** `RBIND`, `R*` propagation flags are precomposed with `MS_REC`.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/mount/flags_unsupported.go`
- **Purpose:** Fallback constants for non-Linux/non-FreeBSD builds.
- **Important symbols/config:** All flags set to `0`; includes build tag `!linux && !freebsd`.
- **Dependencies:** None.
- **Integration role:** Keeps package buildable on unsupported targets while signaling runtime non-implementation elsewhere.
- **Risks:** Parser may accept options but semantics are lost; mount/unmount backends panic on unsupported platforms.
- **Study notes:** Contains `RELATIVE` constant (not used in shown code), likely legacy compatibility artifact.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/mount/mount.go`
- **Purpose:** Public mount/unmount orchestration API and error wrapper type.
- **Important symbols/config:** `mountError` (`Error`, `Cause`, `Unwrap`), `Mount`, `ForceMount`, `Unmount`, `RecursiveUnmount`, deprecated `ForceUnmount`.
- **Dependencies:** `cmp`, `slices`, `strconv`, `strings`; local `ParseOptions`, `Mounted`, `GetMounts`, platform `mount/unmount`.
- **Integration role:** Main entry point other packages call; enforces pre-check “already mounted” except remount paths.
- **Risks:** `Mount` returns `err` directly when target already mounted (`mounted==true` and `err==nil` => returns `nil`), meaning “already mounted” is treated as success; `RecursiveUnmount` prefix matching can include unintended paths if target not normalized.
- **Study notes:** Deepest-first unmount ordering is via mountpoint string length sort.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/mount/mounter_freebsd.go`
- **Purpose:** FreeBSD+cgo implementation of mount syscall path using `nmount`.
- **Important symbols/config:** `allocateIOVecs`, `mount` function, nullfs detection via `"bind"` data token.
- **Dependencies:** cgo C headers (`sys/mount.h`, iovec APIs), Go `unsafe`, `strings`, `fmt`.
- **Integration role:** Converts parsed `data` into alternating key/value iovecs; switches to `nullfs` for bind-like behavior.
- **Risks:** cgo-only build constraint; manual CString allocation/free must remain balanced; simplistic `"bind"` token handling could mis-handle ambiguous data keys.
- **Study notes:** Always starts options with `"fspath", target`; for nullfs uses `"target", device`, otherwise `"from", device`.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/mount/mounter_linux.go`
- **Purpose:** Linux syscall implementation with propagation/remount handling.
- **Important symbols/config:** `ptypes`, `pflags`, `broflags`, `isremount`, `mount`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Executes mount in phases: initial mount/remount-with-data, propagation remount, bind+readonly remount fixup.
- **Risks:** Multi-step operations are partially applied if later steps fail; `isremount` treats `device==""` or `"none"` as remount compatibility behavior, which may be surprising.
- **Study notes:** Uses `oflags := flags &^ ptypes` so propagation bits are applied in dedicated remount call.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/mount/mounter_unsupported.go`
- **Purpose:** Fallback backend when neither Linux nor FreeBSD+cgo backend is available.
- **Important symbols/config:** `mount(...)` panics `"Not implemented"`.
- **Dependencies:** None.
- **Integration role:** Hard runtime stop for unsupported targets.
- **Risks:** Any code path invoking mount on unsupported platforms crashes rather than returning error.
- **Study notes:** Build tag excludes Linux and FreeBSD+cgo only.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/mount/mountinfo.go`
- **Purpose:** Thin adapter around `moby/sys/mountinfo`.
- **Important symbols/config:** `type Info = mountinfo.Info`, `var Mounted = mountinfo.Mounted`, `GetMounts`.
- **Dependencies:** `github.com/moby/sys/mountinfo`.
- **Integration role:** Provides mount table queries used by `Mount`, `RecursiveUnmount`, and shared-subtree helpers.
- **Risks:** Behavior and parsing fidelity delegated entirely to external library.
- **Study notes:** `GetMounts(nil)` requests full mount list without filter.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/mount/sharedsubtree_linux.go`
- **Purpose:** Convenience API for setting Linux mount propagation modes.
- **Important symbols/config:** `MakeShared`, `MakeRShared`, `MakePrivate`, `MakeRPrivate`, `MakeSlave`, `MakeRSlave`, `MakeUnbindable`, `MakeRUnbindable`, `ensureMountedAs`.
- **Dependencies:** local `Mounted`, Linux `mount` backend, propagation constants.
- **Integration role:** Ensures mountpoint exists as mount (self-bind if needed) before applying propagation flags via remount-style call.
- **Risks:** Self-bind side effects when target wasn’t mounted; assumes Linux semantics for `"none"` fs type and empty source in propagation remount.
- **Study notes:** `ensureMountedAs` calls `mount("", mnt, "none", flags, "")` for propagation transition.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/mount/unmount_unix.go`
- **Purpose:** Unix unmount with retry/backoff and normalized error handling.
- **Important symbols/config:** `unmount(target, flags)`, loop up to 50 tries, 50ms sleep on `EBUSY`, ignore `EINVAL`.
- **Dependencies:** `time`, `golang.org/x/sys/unix`, local `mountError`.
- **Integration role:** Used by `Unmount`, `ForceUnmount`, and indirectly `RecursiveUnmount`.
- **Risks:** Treating `EINVAL` as “not mounted” can mask invalid-flag bugs (comment acknowledges this); fixed retry window may be insufficient under heavy contention.
- **Study notes:** Max retry duration is ~2.5s before returning wrapped error.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/mount/unmount_unsupported.go`
- **Purpose:** Windows fallback for unmount backend.
- **Important symbols/config:** `unmount(...)` panics `"Not implemented"`.
- **Dependencies:** None.
- **Integration role:** Ensures compile success with explicit runtime failure on unsupported path.
- **Risks:** Runtime panic if called on Windows.
- **Study notes:** Complements Unix implementation via build tags.

