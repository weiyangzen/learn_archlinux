# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chrootarchive/archive_windows.go

Source group: `group-037561-013de3ea418f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chrootarchive/archive.go`
- **Purpose:** Public chroot-aware tar/untar entrypoints and helpers for copy/extract operations with ID mapping and optional hashing.
- **Important symbols/configuration:** `NewArchiver`, `NewArchiverWithChown`, `Untar`, `UntarWithRoot`, `UntarUncompressed`, `untarHandler`, `Tar`, `CopyFileWithTarAndChown`, `CopyWithTarAndChown`, `UntarPathAndChown`. `TarOptions.InUserNS` defaults from `unshare.IsRootless()`.
- **Dependencies:** `archive`, `idtools`, `fileutils`, `unshare`, stdlib `tar`, `sync`.
- **Integration role:** Central cross-platform facade; delegates platform-specific isolation to `newUnpackDestination` + `invokeUnpack`/`invokePack`.
- **Risks:** Security depends on correct `root` usage (`UntarWithRoot` exists for symlink race hardening). Hash wrapper in `CopyFileWithTarAndChown` reads first tar entry only (appropriate for single-file flow, risky if format assumptions change). Uses `sync.WaitGroup.Go` (requires newer Go toolchain).
- **Study notes:** `untarHandler` ensures destination exists/chowned to mapped root IDs before extraction; decompression is optional and centralized.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chrootarchive/archive_darwin.go`
- **Purpose:** macOS implementation without chroot sandboxing.
- **Important symbols/configuration:** `unpackDestination{dest}`, no-op `newUnpackDestination`, direct `archive.Unpack`, direct `archive.TarWithOptions`.
- **Dependencies:** `archive`.
- **Integration role:** Satisfies shared API with minimal behavior differences.
- **Risks:** `root` is ignored for packing; no root confinement on macOS.
- **Study notes:** `Close()` is no-op since no root fd is held.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chrootarchive/archive_unix.go`
- **Purpose:** Non-darwin/non-windows isolated unpack/pack via reexec + chroot/pivot.
- **Important symbols/configuration:** Build tag `!windows && !darwin`; `untar()`/`tar()` reexec entrypoints; fd constants `tarOptionsDescriptor=3`, `rootFileDescriptor=4`; `newUnpackDestination`; `invokeUnpack`; `invokePack`.
- **Dependencies:** `reexec`, `archive`, `unix`, package-level `json` alias (from `jsoniter.go`), stdlib process/pipe/path primitives.
- **Integration role:** Implements secure boundary by passing root fd and options to child process, avoiding large argv for exclude lists.
- **Risks:** Complex fd/pipe choreography; deadlock avoidance relies on explicit drain of decompressor output on failures. Relative-path conversion must remain correct for containment.
- **Study notes:** Uses `/proc/self/fd/N` string protocol for Linux and fallback logic for FreeBSD (`Fchdir` on fd).

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chrootarchive/archive_windows.go`
- **Purpose:** Windows implementation without chroot; handles long paths.
- **Important symbols/configuration:** no-op `chroot`, no-op destination wrapper, `invokeUnpack` with `longpath.AddPrefix`, direct `TarWithOptions`.
- **Dependencies:** `archive`, `longpath`.
- **Integration role:** Preserves API while skipping Linux-style sandbox mechanics.
- **Risks:** No process-isolated extraction boundary; behavior/security differs from Unix chroot model.
- **Study notes:** Explicit comments document why reexec/chroot is skipped.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chrootarchive/chroot_linux.go`
- **Purpose:** Linux chroot implementation preferring `pivot_root` in a private mount namespace.
- **Important symbols/configuration:** `chroot(path)` capability checks, `realChroot(path)` fallback; `CAP_SYS_ADMIN` vs `CAP_SYS_CHROOT`; `unix.Unshare(CLONE_NEWNS)`, `mount.MakeRPrivate("/")`, bind-mount, `unix.PivotRoot`.
- **Dependencies:** `moby/sys/capability`, `storage/pkg/mount`, `golang.org/x/sys/unix`, `os/user`, `net`.
- **Integration role:** Security-critical isolation layer used by reexec extract/apply/tar flows.
- **Risks:** Many privileged syscalls with subtle cleanup paths; fallback path correctness is critical. NSS preloading (`user.Lookup`, `net.LookupHost`) is defensive against loading libraries from untrusted chroot.
- **Study notes:** After pivot, old root is made private and detached to prevent visibility/propagation.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chrootarchive/chroot_unix.go`
- **Purpose:** Generic Unix (non-linux/darwin/windows) chroot wrapper.
- **Important symbols/configuration:** `realChroot`, `chroot` delegates to it.
- **Dependencies:** `unix`.
- **Integration role:** Keeps interface parity for other Unix platforms.
- **Risks:** Simpler than Linux path; no namespace/pivot protections.
- **Study notes:** Minimal implementation: `Chroot` + `Chdir("/")`.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chrootarchive/diff.go`
- **Purpose:** Public layer-apply APIs.
- **Important symbols/configuration:** `ApplyLayer` (decompressing path), `ApplyUncompressedLayer` (raw path), both call `applyLayerHandler`.
- **Dependencies:** `archive`.
- **Integration role:** Stable API surface; platform-specific behavior is in `diff_*`.
- **Risks:** Correctness/security delegated to platform handlers.
- **Study notes:** Both return applied layer byte size.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chrootarchive/diff_darwin.go`
- **Purpose:** macOS `applyLayerHandler`.
- **Important symbols/configuration:** Optional `DecompressStream`; `archive.UnpackLayer(dest, layer, options)`.
- **Dependencies:** `archive`, stdlib temp/path/os.
- **Integration role:** Direct in-process layer unpack for darwin.
- **Risks:** Creates temp dir but does not pass it via `TMPDIR`; cleanup happens but temp dir appears unused by unpack call.
- **Study notes:** Wraps errors with destination context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chrootarchive/diff_unix.go`
- **Purpose:** Unix non-darwin apply-layer via reexec in chroot.
- **Important symbols/configuration:** `applyLayer()` reexec entrypoint; `applyLayerResponse{LayerSize}` JSON contract; options passed through env var `OPT`; `applyLayerHandler` marshals options and runs `storage-applyLayer`.
- **Dependencies:** `reexec`, `archive`, `system.Umask`, `unshare`, package `json`.
- **Integration role:** Applies filesystem diffs in isolated child process and returns structured result.
- **Risks:** Env-based JSON (`OPT`) has size/encoding assumptions; relies on successful chroot and proper umask restoration.
- **Study notes:** In user namespaces, forces `options.InUserNS=true`; drains stdin padding in child with `flush`.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chrootarchive/diff_windows.go`
- **Purpose:** Windows `applyLayerHandler` with long-path normalization.
- **Important symbols/configuration:** `longpath.AddPrefix(dest)`; optional decompression; `archive.UnpackLayer(dest, layer, nil)`.
- **Dependencies:** `archive`, `longpath`.
- **Integration role:** Windows-specific direct apply path.
- **Risks:** Ignores passed `options` (passes `nil`), so behavior may diverge from other platforms. Temp dir is created/removed but not wired into unpack behavior.
- **Study notes:** Error formatting is older `%s` style (not `%w` wrapping).

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chrootarchive/init_unix.go`
- **Purpose:** Reexec command registration and small utilities.
- **Important symbols/configuration:** `init()` registers `"storage-applyLayer"`, `"storage-untar"`, `"storage-tar"`; `fatal(err)`; `flush(r)`.
- **Dependencies:** `reexec`.
- **Integration role:** Bootstraps child command dispatch used by Unix isolation flow.
- **Risks:** If registration names drift from callers, all reexec flows break.
- **Study notes:** `fatal` writes raw error text to stderr then exits 1.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chrootarchive/jsoniter.go`
- **Purpose:** Provides package-level `json` implementation on Unix non-darwin.
- **Important symbols/configuration:** `var json = jsoniter.ConfigCompatibleWithStandardLibrary`.
- **Dependencies:** `github.com/json-iterator/go`.
- **Integration role:** Shared encoder/decoder used across `archive_unix.go` and `diff_unix.go` without changing callsites.
- **Risks:** Behavioral differences vs stdlib JSON are minimized but still possible in edge cases.
- **Study notes:** Build-tag scoped so darwin/windows use stdlib imports in their own files.

