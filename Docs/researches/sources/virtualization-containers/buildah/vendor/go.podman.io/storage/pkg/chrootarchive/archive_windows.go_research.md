# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chrootarchive/archive_windows.go

Source group: `group-028024-870b751c9002`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chrootarchive/archive.go`
- **Purpose**: Public entrypoints for tar/untar/copy helpers that route unpacking through `chrootarchive` logic instead of plain `archive`.
- **Important symbols/config**: `NewArchiver`, `NewArchiverWithChown`, `Untar`, `UntarWithRoot`, `UntarUncompressed`, `untarHandler`, `Tar`, `Copy*WithTarAndChown`, `UntarPathAndChown`.
- **Dependencies**: `archive` (pack/unpack/decompress), `idtools` (UID/GID map handling), `fileutils.Exists`, `unshare.IsRootless`, `filepath.Clean`, `os.Pipe`, `archive/tar`, `sync`.
- **Integration role**: Normalizes options, ensures destination exists with mapped ownership, delegates platform-specific unpack/pack via `newUnpackDestination` + `invokeUnpack`/`invokePack`.
- **Risks**: `Untar` with `root=dest` is less strict than `UntarWithRoot`; symlink race concerns are explicitly called out (CVE-2018-15664 context). Hashing path in `CopyFileWithTarAndChown` depends on tar stream being readable as expected (first header + body).
- **Study notes**: Read this as orchestration layer; real sandboxing/chroot behavior lives in `archive_unix.go` + `chroot_*`.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chrootarchive/archive_darwin.go`
- **Purpose**: macOS implementation; no chroot sandbox path.
- **Important symbols/config**: `unpackDestination{dest}`, `newUnpackDestination` no-op, `invokeUnpack` direct `archive.Unpack`, `invokePack` ignores `root`.
- **Dependencies**: `archive` only.
- **Integration role**: Satisfies shared API while bypassing root restriction semantics.
- **Risks**: Comment explicitly states root restriction is unimplemented on macOS; behavior differs from Unix/Linux security model.
- **Study notes**: Compare with `archive_unix.go` to understand security/containment gap across platforms.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chrootarchive/archive_unix.go`
- **Purpose**: Non-Windows/non-macOS unpack/pack through reexec helpers to isolate operations under chroot/pivot logic.
- **Important symbols/config**: build tag `!windows && !darwin`; `unpackDestination{root *os.File, dest string}`; descriptors `tarOptionsDescriptor=3`, `rootFileDescriptor=4`; reexec entrypoints `untar()` and `tar()`; wrappers `invokeUnpack`, `invokePack`.
- **Dependencies**: `unix` syscalls, `reexec`, `archive`, `flag`, `runtime.LockOSThread`, `filepath`, `io.Pipe`, package-level `json` variable.
- **Integration role**: Converts root/dest to relative-in-root paths, passes options via pipe/JSON to child process, feeds archive stream through stdin/stdout.
- **Risks**: FD/proc-path handling is platform-sensitive; failure paths must drain decompressor output (`io.Copy(io.Discard, decompressedArchive)`) to avoid deadlock (`xz` writer hang). Root must be non-empty for pack.
- **Study notes**: Key file for understanding containment and process-boundary error propagation.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chrootarchive/archive_windows.go`
- **Purpose**: Windows implementation with no chroot sandbox.
- **Important symbols/config**: `newUnpackDestination` no-op, `chroot` stub, `invokeUnpack` uses `longpath.AddPrefix`, `invokePack` direct tar call.
- **Dependencies**: `archive`, `longpath`.
- **Integration role**: Provides API compatibility while handling Windows long path requirements.
- **Risks**: No containment boundary (explicit by design).
- **Study notes**: Path normalization via `longpath` is the main platform-specific behavior here.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chrootarchive/chroot_linux.go`
- **Purpose**: Linux chroot implementation preferring `pivot_root` isolation, with fallback to plain `chroot`.
- **Important symbols/config**: `chroot(path)`, capability checks (`CAP_SYS_ADMIN`, `CAP_SYS_CHROOT`), `unix.Unshare(CLONE_NEWNS)`, `mount.MakeRPrivate`, bind-mount root, `unix.PivotRoot`, cleanup/unmount of old root, `realChroot`.
- **Dependencies**: `github.com/moby/sys/capability`, `go.podman.io/storage/pkg/mount`, `golang.org/x/sys/unix`, `net`, `os/user`.
- **Integration role**: Security-critical primitive used by reexec untar/applyLayer/tar paths.
- **Risks**: Complex cleanup paths around pivot failures/unmounts; relies on capabilities and mount namespace behavior. NSS preload (`user.Lookup`, `net.LookupHost`) is a hardening workaround.
- **Study notes**: This is the most security-sensitive file in the set.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chrootarchive/chroot_unix.go`
- **Purpose**: Fallback Unix chroot implementation for non-Windows/non-Linux/non-macOS.
- **Important symbols/config**: build tag `!windows && !linux && !darwin`; `realChroot`, `chroot` passthrough.
- **Dependencies**: `unix.Chroot`, `unix.Chdir`.
- **Integration role**: Minimal compatibility layer for other Unix variants.
- **Risks**: No Linux pivot/mount-namespace hardening.
- **Study notes**: Straightforward baseline behavior.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chrootarchive/diff.go`
- **Purpose**: Public layer-application API wrappers.
- **Important symbols/config**: `ApplyLayer` (decompress enabled), `ApplyUncompressedLayer` (decompress disabled, caller options).
- **Dependencies**: `archive`, internal `applyLayerHandler`.
- **Integration role**: Stable API over platform-specific `applyLayerHandler` implementations.
- **Risks**: Behavior differences depend entirely on per-platform handlers.
- **Study notes**: Thin dispatch file; real logic is in `diff_*`.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chrootarchive/diff_darwin.go`
- **Purpose**: macOS layer apply path.
- **Important symbols/config**: `applyLayerHandler`, optional `archive.DecompressStream`, `archive.UnpackLayer`, temp dir creation/removal.
- **Dependencies**: `archive`, `os`, `filepath`.
- **Integration role**: Direct in-process unpack implementation.
- **Risks**: Creates temp dir but does not pass/use it explicitly for unpack path in this snippet; no chroot isolation.
- **Study notes**: Mirrors Windows style more than Unix reexec style.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chrootarchive/diff_unix.go`
- **Purpose**: Non-Windows/non-macOS layer apply through reexec + chroot.
- **Important symbols/config**: reexec entry `applyLayer()`, `applyLayerResponse{LayerSize}`, env var `OPT` JSON for options, rootless handling (`InUserNS`), `system.Umask(0)` during apply, temp dir under `/`, `archive.UnpackLayer("/", ...)`.
- **Dependencies**: `reexec`, `archive`, `system`, `unshare`, `runtime`, package-level `json`.
- **Integration role**: Encapsulates privileged unpack in isolated subprocess and returns structured size result via JSON stdout.
- **Risks**: Options passed via env (`OPT`) size/escaping constraints; chroot failure is fatal; stderr/stdout multiplexing in parent error path can make diagnostics noisy.
- **Study notes**: Pair with `init_unix.go` (reexec registration) and `chroot_linux.go` for full execution chain.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chrootarchive/diff_windows.go`
- **Purpose**: Windows layer apply path.
- **Important symbols/config**: `longpath.AddPrefix(dest)`, optional decompression, direct `archive.UnpackLayer(dest, layer, nil)`, temp dir creation/removal.
- **Dependencies**: `archive`, `longpath`, `os`, `filepath`.
- **Integration role**: In-process unpack without sandboxing.
- **Risks**: `options` argument is ignored (`nil` passed to `UnpackLayer`), so caller-provided tar options are not applied here.
- **Study notes**: Check whether dropping `options` is intentional or a parity gap vs Unix/macOS.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chrootarchive/init_unix.go`
- **Purpose**: Registers Unix reexec commands and shared helpers.
- **Important symbols/config**: `reexec.Register("storage-applyLayer", applyLayer)`, `("storage-untar", untar)`, `("storage-tar", tar)`; `fatal(err)`; `flush(r)`.
- **Dependencies**: `reexec`, `os`, `io`.
- **Integration role**: Bootstraps child-command dispatch for subprocess isolation model.
- **Risks**: `fatal` prints raw error text (no structured metadata); acceptable but terse.
- **Study notes**: Essential glue; without this init, `reexec.Command(...)` targets would fail.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chrootarchive/jsoniter.go`
- **Purpose**: Provides package-level `json` implementation alias on Unix (non-Windows/non-macOS).
- **Important symbols/config**: build tag `!windows && !darwin`; `var json = jsoniter.ConfigCompatibleWithStandardLibrary`.
- **Dependencies**: `github.com/json-iterator/go`.
- **Integration role**: Enables all Unix files to call `json.NewEncoder/Decoder`, `json.Marshal/Unmarshal` without importing `encoding/json`.
- **Risks**: Behavioral differences vs stdlib JSON are minimized by compatible config but still an external dependency surface.
- **Study notes**: Explains why Unix files use `json.*` without local import.

