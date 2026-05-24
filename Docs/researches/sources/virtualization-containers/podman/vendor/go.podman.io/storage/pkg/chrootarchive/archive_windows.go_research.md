# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chrootarchive/archive_windows.go

Source group: `group-035753-98492f4690e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chrootarchive/archive.go`
- **Purpose:** Public entrypoints for tar/untar/copy operations that route extraction/packing through platform-specific `chrootarchive` isolation logic.
- **Important symbols/config:** `NewArchiver`, `NewArchiverWithChown`, `Untar`, `UntarWithRoot`, `UntarUncompressed`, `untarHandler`, `Tar`, and `*WithTarAndChown` helpers. `untarHandler` defaults `options.InUserNS` from `unshare.IsRootless()`, creates destination with mapped root IDs, optionally decompresses, then calls `invokeUnpack`.
- **Dependencies:** `archive`, `fileutils`, `idtools`, `unshare`, stdlib tar/io/os/path/filepath/sync.
- **Integration role:** Adapts generic storage archiver behavior to safer unpack flow (`newUnpackDestination` + `invokeUnpack`) and platform shims (`archive_*` files).
- **Risks:** TOCTOU/symlink escape concerns are mitigated but only strongly when using `UntarWithRoot`; hash-path for `CopyFileWithTarAndChown` uses concurrent pipe/tar read and can surface subtle stream errors; behavior depends on provided UID/GID maps.
- **Study notes:** Read with `archive_unix.go` to understand actual sandboxing boundary; `CopyFileWithTarAndChown` hashes only file payload from first tar entry.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chrootarchive/archive_darwin.go`
- **Purpose:** macOS implementation shim for pack/unpack where chroot restriction is not implemented.
- **Important symbols/config:** `unpackDestination{dest}`, no-op `newUnpackDestination`, `invokeUnpack` directly calls `archive.Unpack`, `invokePack` ignores `root`.
- **Dependencies:** `archive`, stdlib `io`.
- **Integration role:** Keeps API parity with other platforms while disabling root confinement semantics.
- **Risks:** `root` argument is effectively advisory only on macOS; weaker containment model than Linux/Unix reexec path.
- **Study notes:** Security posture differs significantly from Linux path; consumers should not assume chroot/pivot isolation on Darwin.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chrootarchive/archive_unix.go`
- **Purpose:** Non-Windows/non-Darwin implementation for isolated tar unpack/pack via reexec helper processes.
- **Important symbols/config:** `untar()` and `tar()` reexec entrypoints, FD constants `tarOptionsDescriptor=3`, `rootFileDescriptor=4`, `procPathForFd`, `newUnpackDestination`, `invokeUnpack`, `invokePack`.
- **Dependencies:** `archive`, `reexec`, `golang.org/x/sys/unix`, stdlib process/IO/path/flag/runtime.
- **Integration role:** Core safety mechanism: parent process passes tar options and root FD to reexec child; child chroots then unpacks/packs.
- **Risks:** Correctness depends on FD passing and proc-fd path handling (special FreeBSD branch); failures require draining input streams to avoid deadlocks (explicitly handled); path normalization around `filepath.Rel` must remain strict.
- **Study notes:** `json` is package-level alias from `jsoniter.go` under same build tags, not stdlib import here; review command I/O wiring when debugging hung extract/pack jobs.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chrootarchive/archive_windows.go`
- **Purpose:** Windows shim where chroot sandboxing is unavailable.
- **Important symbols/config:** No-op `newUnpackDestination` and `chroot`, direct `archive.Unpack`/`archive.TarWithOptions`, destination wrapped by `longpath.AddPrefix`.
- **Dependencies:** `archive`, `longpath`, stdlib `io`.
- **Integration role:** Preserves same exported API while using in-process unpack/pack semantics.
- **Risks:** No process-level root confinement; relies on archive path handling and Windows long-path normalization.
- **Study notes:** Compare with Darwin: both skip chroot sandboxing, but Windows adds long path prefixing.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chrootarchive/chroot_linux.go`
- **Purpose:** Linux-specific root confinement using `pivot_root` when possible, with fallback to `chroot`.
- **Important symbols/config:** `chroot(path)` capability checks (`CAP_SYS_ADMIN`, `CAP_SYS_CHROOT`), mount namespace unshare, `mount.MakeRPrivate("/")`, bind-mount fallback, pivot temp dir lifecycle, old-root unmount, `realChroot`.
- **Dependencies:** `github.com/moby/sys/capability`, `go.podman.io/storage/pkg/mount`, `golang.org/x/sys/unix`, stdlib net/user/os/path.
- **Integration role:** Security-critical primitive used by reexec unpack/apply-layer/tar paths.
- **Risks:** Complex cleanup paths around pivot mount/unmount; fallback behavior changes isolation guarantees; capability-dependent branch behavior can vary across runtimes.
- **Study notes:** NSS preloading (`user.Lookup`, `net.LookupHost`) is a hardening detail to avoid dynamic lib loads from untrusted chroot.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chrootarchive/chroot_unix.go`
- **Purpose:** Generic non-linux/non-darwin/non-windows chroot implementation.
- **Important symbols/config:** `realChroot` and `chroot` both do `unix.Chroot` + `unix.Chdir("/")`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Minimal fallback platform support to satisfy shared interfaces.
- **Risks:** No Linux pivot-root hardening; behavior depends on platform chroot semantics.
- **Study notes:** Intentionally simple, used only under restrictive build tags.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chrootarchive/diff.go`
- **Purpose:** Public layer-application wrappers.
- **Important symbols/config:** `ApplyLayer` (decompress=true), `ApplyUncompressedLayer` (decompress=false, caller options).
- **Dependencies:** `archive`, stdlib `io`.
- **Integration role:** Thin API facade dispatching to platform-specific `applyLayerHandler`.
- **Risks:** Option defaults and decompression assumptions delegated to platform handlers.
- **Study notes:** Naming is slightly counterintuitive: doc says “can only be uncompressed” but `ApplyLayer` enables decompression in handler.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chrootarchive/diff_darwin.go`
- **Purpose:** macOS layer-apply handler.
- **Important symbols/config:** cleans path, optional `archive.DecompressStream`, creates temp dir under `os.Getenv("temp")`, calls `archive.UnpackLayer`.
- **Dependencies:** `archive`, stdlib io/os/path/fmt.
- **Integration role:** Non-reexec in-process layer extraction path for Darwin.
- **Risks:** Uses environment key `"temp"` (case/value reliability); temp dir is created/removed but not clearly wired into unpack behavior except through environment side effects.
- **Study notes:** Error messages include layer/dest context, useful for incident triage.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chrootarchive/diff_unix.go`
- **Purpose:** Unix (not Windows/Darwin) layer-apply via reexec in chrooted context.
- **Important symbols/config:** `applyLayer()` reexec entrypoint, `applyLayerResponse{LayerSize}`, `OPT` env var carrying JSON TarOptions, `system.Umask(0)` during unpack, temporary extraction dir under `/`, `applyLayerHandler` orchestration.
- **Dependencies:** `archive`, `reexec`, `system`, `unshare`, stdlib bytes/json runtime/flag/path.
- **Integration role:** Main hardened layer-application path used by storage backends on Linux/Unix.
- **Risks:** Environment-based option passing (`OPT`) can fail on malformed JSON/size; child process boundary complicates debugging; rootless mode mutates `options.InUserNS`.
- **Study notes:** Flush of stdin after unpack mirrors untar path to consume padded streams and avoid pipe stalls.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chrootarchive/diff_windows.go`
- **Purpose:** Windows layer-apply handler without reexec/chroot.
- **Important symbols/config:** cleans and long-path-prefixes `dest`, optional decompression, temp dir under `os.Getenv("temp")`, `archive.UnpackLayer(dest, layer, nil)`.
- **Dependencies:** `archive`, `longpath`, stdlib io/os/path/fmt.
- **Integration role:** Windows-compatible direct extraction implementation.
- **Risks:** Ignores passed `options` (`nil` passed to `UnpackLayer`), so caller expectations about tar options may not hold on Windows.
- **Study notes:** Temp dir lifecycle mirrors Darwin, but options handling differs from Unix path.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chrootarchive/init_unix.go`
- **Purpose:** Registers reexec command handlers and common helper utilities for Unix builds.
- **Important symbols/config:** `init()` registers `"storage-applyLayer"`, `"storage-untar"`, `"storage-tar"`; `fatal(err)` writes stderr and exits; `flush` drains reader to `io.Discard`.
- **Dependencies:** `reexec`, stdlib fmt/io/os.
- **Integration role:** Required bootstrap for `reexec.Command(...)` names used across archive/diff Unix files.
- **Risks:** Missing registration would break runtime commands with opaque failures; `fatal` exits process immediately (expected in helper binaries).
- **Study notes:** `flush` is part of deadlock avoidance strategy for padded/compressed streams.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chrootarchive/jsoniter.go`
- **Purpose:** Provides package-local `json` API backed by json-iterator for Unix builds.
- **Important symbols/config:** `var json = jsoniter.ConfigCompatibleWithStandardLibrary`.
- **Dependencies:** `github.com/json-iterator/go`.
- **Integration role:** Enables all `json.NewDecoder/Encoder`, `json.Marshal/Unmarshal` calls in Unix files without importing stdlib `encoding/json` directly.
- **Risks:** Behavioral differences from stdlib JSON can surface at edges, though compatibility config minimizes this.
- **Study notes:** Build-tag limited to `!windows && !darwin`; platform files that use `json` rely on this symbol being compiled in.

