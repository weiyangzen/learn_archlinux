# Research: sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/chrootarchive/archive_unix_nolinux.go

Source group: `group-033718-d9da470cafa4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/chrootarchive/archive.go`
- **Purpose:** Public entrypoints for tar unpack/pack with optional chroot safety boundary and optional decompression.
- **Important symbols/config:** `NewArchiver`, `Untar`, `UntarWithRoot`, `UntarUncompressed`, `Tar`, internal `untarHandler`; defaults `options` and `ExcludePatterns`; `dest==root` path creates dir with `options.IDMap.RootPair()` ownership.
- **Dependencies:** `github.com/moby/go-archive`, `compression.DecompressStream`, `github.com/moby/sys/user`.
- **Integration role:** Core API surface consumed by higher-level copy/layer flows; delegates actual platform behavior via `invokeUnpack`/`invokePack`.
- **Risks:** Root/dest trust assumptions are security-sensitive (comments reference CVE-2018-15664); behavior varies with `decompress` flag; correctness depends on downstream path-resolution/chroot code.
- **Study notes:** Track where `TarOptions` fields are populated (especially `IDMap`, excludes, userns flags) before these calls.

### `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/chrootarchive/archive_linux.go`
- **Purpose:** Linux implementation of pack/unpack/layer-apply inside a chrooted, unshared execution context.
- **Important symbols/config:** `doUnpack`, `doPack`, `doUnpackLayer`; uses `goInChroot`; `doUnpackLayer` sets `unix.Umask(0)` before `archive.UnpackLayer("/")`.
- **Dependencies:** `golang.org/x/sys/unix`, `archive.NewTarballer`, `archive.Unpack`, `archive.UnpackLayer`.
- **Integration role:** Backend called by `invokeUnpack`/`invokePack` and layer handlers on Unix/Linux.
- **Risks:** Channel-based handoff can block if callback panics; global-ish umask changes rely on FS unshare isolation; unpacking at `/` assumes chroot root correctness.
- **Study notes:** Verify `goInChroot` isolation guarantees for goroutine/thread interactions and error propagation.

### `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/chrootarchive/archive_unix.go`
- **Purpose:** Unix path mediation between host paths and chroot-relative paths.
- **Important symbols/config:** `invokeUnpack`, `invokePack`, `resolvePathInChroot`; trailing-slash preservation for pack source.
- **Dependencies:** `filepath.Rel`, `strings`.
- **Integration role:** Mandatory path gate before Linux/non-Linux Unix backend pack/unpack.
- **Risks:** Comment explicitly says implementation is buggy/load-bearing; `filepath.Rel`-based logic may permit odd traversal semantics; assumes non-empty root.
- **Study notes:** High-priority audit target: test `root/path` edge cases (`..`, symlinked roots, cleaned vs non-cleaned inputs).

### `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/chrootarchive/archive_unix_nolinux.go`
- **Purpose:** Non-Linux Unix fallback using `reexec` child processes + `chroot` syscall to perform pack/unpack/layer apply.
- **Important symbols/config:** command constants (`packCmd`, `unpackCmd`, `unpackLayerCmd`), `init` registrations, `reexecMain`, `recvOptions`, `doUnpack/doPack/doUnpackLayer`, in-chroot handlers.
- **Dependencies:** `github.com/moby/sys/reexec`, `syscall.Chroot`, `encoding/json`, `os.Pipe`, `unix.Umask`.
- **Integration role:** Platform-specific execution engine where Linux `unshare` path is unavailable.
- **Risks:** IPC over fd 3 + JSON serialization must stay protocol-compatible; stderr/stdout multiplexing in `doUnpackLayer` is fragile; goroutine in `doPack` mutates outer `err` variable (potential race smell).
- **Study notes:** Review child process lifecycle and error-message hygiene; validate behavior under partial writes/EOF and large option payloads.

### `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/chrootarchive/archive_windows.go`
- **Purpose:** Windows-specific pack/unpack behavior without chroot; handles long-path normalization.
- **Important symbols/config:** `longPathPrefix`, `addLongPathPrefix`, `invokeUnpack`, `invokePack`.
- **Dependencies:** `archive.Unpack`, `archive.TarWithOptions`.
- **Integration role:** Windows implementation behind same top-level API, bypassing sandbox/chroot model.
- **Risks:** No chroot isolation equivalent; correctness depends on path-prefix handling (UNC and already-prefixed paths).
- **Study notes:** Confirm all Windows callers pass volume-qualified paths and consistent slash normalization.

### `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/chrootarchive/chroot_linux.go`
- **Purpose:** Primitive to execute a function with unshared FS/mount namespace and switched root.
- **Important symbols/config:** `goInChroot(path, fn)` using `unshare.Go(unix.CLONE_FS|unix.CLONE_NEWNS, setup, fn)`; setup calls `mount.MakeRSlave("/")` then `mounttree.SwitchRoot(path)`.
- **Dependencies:** `github.com/moby/go-archive/internal/unshare`, `internal/mounttree`, `github.com/moby/sys/mount`, `x/sys/unix`.
- **Integration role:** Security/isolation foundation for Linux archive operations.
- **Risks:** Namespace/mount propagation semantics are subtle; incorrect setup could leak mount side effects or fail isolation.
- **Study notes:** Study `unshare.Go` and `mounttree.SwitchRoot` implementations next to validate thread affinity and cleanup behavior.

### `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/chrootarchive/diff.go`
- **Purpose:** Public API to apply layer diffs (compressed or uncompressed) to destination.
- **Important symbols/config:** `ApplyLayer` (decompress=true), `ApplyUncompressedLayer` (decompress=false, caller options).
- **Dependencies:** Delegates to `applyLayerHandler`.
- **Integration role:** Entrypoint for container layer extraction in this package.
- **Risks:** Misuse of compressed/uncompressed variant can fail at runtime; defaults may hide missing caller options.
- **Study notes:** Compare with callers in image/layer code to see which variant is used and why.

### `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/chrootarchive/diff_unix.go`
- **Purpose:** Unix implementation of layer-apply handler with optional decompression and userns-aware options.
- **Important symbols/config:** `applyLayerHandler`; sets `options.InUserNS=true` when `userns.RunningInUserNS()`; ensures non-nil `ExcludePatterns`; `filepath.Clean(dest)` then `doUnpackLayer`.
- **Dependencies:** `compression.DecompressStream`, `github.com/moby/sys/userns`, `archive.TarOptions`.
- **Integration role:** Bridges API-level layer apply to platform backend.
- **Risks:** Mutates caller-provided `options` object; relies on downstream chroot/path safety; behavior differs in user namespace.
- **Study notes:** Track `InUserNS` effects inside `archive.UnpackLayer` for permission/ownership semantics.

### `sources/virtualization-containers/moby/vendor/github.com/moby/go-archive/chrootarchive/diff_windows.go`
- **Purpose:** Windows layer-apply handler with optional decompression and long-path normalization.
- **Important symbols/config:** `applyLayerHandler`; `dest = addLongPathPrefix(filepath.Clean(dest))`; calls `archive.UnpackLayer(dest, layer, nil)`.
- **Dependencies:** `compression.DecompressStream`, `archive.UnpackLayer`.
- **Integration role:** Windows path for layer extraction, parallel to Unix handler.
- **Risks:** Ignores passed `options` (`nil` passed to `UnpackLayer`), so feature parity may differ; error message includes `%s` for `layer` reader (not always meaningful).
- **Study notes:** Confirm whether ignoring `TarOptions` is intentional and whether it impacts ownership/filter behavior on Windows.

