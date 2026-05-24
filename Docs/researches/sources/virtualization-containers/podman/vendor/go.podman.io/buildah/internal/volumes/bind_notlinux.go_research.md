# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/volumes/bind_notlinux.go

Source group: `group-035580-7d6b87b0ca4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/volumes/bind_linux.go`

**Purpose**
- Linux-specific secure helper to materialize a bind-mountable path from inside a chroot (`bindFromChroot`).
- Opens a path via `open.InChroot`, bind-mounts `/proc/self/fd/<fd>` onto a temp file/dir, and returns that temp mountpoint.

**Important symbols / behavior**
- `bindFromChroot(root, path, tmp) (string, error)`: core function.
- Directory-first open (`O_DIRECTORY|O_RDONLY`), fallback to file open (`O_RDWR`) on `ENOTDIR`.
- Type-aware temp target creation:
  - directory -> `os.MkdirTemp`
  - non-directory -> `os.CreateTemp` then close.
- Verifies post-mount identity (`Dev`/`Ino`) against original `fstat`.
- Extensive deferred cleanup gates via `succeeded` flag:
  - close fd, remove temp target, unmount on partial failure.

**Dependencies**
- Internal: `go.podman.io/buildah/internal/open` (`InChroot`).
- Storage/mount: `go.podman.io/storage/pkg/mount`.
- Syscalls: `golang.org/x/sys/unix`.
- Logging: `logrus`.

**Integration role**
- Used by higher-level mount parsing to sanitize subpaths under mounted contexts/cache roots before handing mounts to OCI runtime config.

**Risks / caveats**
- Linux-only syscall/mount behavior.
- Requires mount capability and `/proc/self/fd` semantics.
- Correct cleanup depends on callers also unmounting/removing returned temp mountpoint.
- Error string in inode/device mismatch wraps `err` which may be stale/nil at that point.

**Study notes**
- This is a path-traversal hardening pattern: open-in-chroot + fd bind mount + inode check.
- Compare with any caller cleanup paths to ensure no leaked temp mounts.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/volumes/bind_notlinux.go`

**Purpose**
- Non-Linux stub for `bindFromChroot`.

**Important symbols / behavior**
- `bindFromChroot(...)` always returns `errors.New("not available on this system")`.

**Dependencies**
- Only standard `errors`.

**Integration role**
- Satisfies cross-platform build with build tags; prevents accidental use of Linux-specific bind hardening on unsupported platforms.

**Risks / caveats**
- Any feature path relying on chroot-subpath sanitization will fail on non-Linux at runtime.
- Portability behavior is explicit failure, not degraded fallback.

**Study notes**
- Callers should surface clear UX when this path is hit on non-Linux.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/volumes/volumes.go`

**Purpose**
- Central parser/orchestrator for `--mount` and `--volume` handling in Buildah internals.
- Builds OCI `specs.Mount` entries and tracks side effects requiring cleanup (mounted images, intermediate bind mounts, overlay dirs, cache locks).

**Important symbols / configuration**
- Constants:
  - `TypeTmpfs`, `TypeCache`
  - cache infra: `buildahCacheDir`, `BuildahCacheLockfile`, `BuildahCacheLockfileDir`.
- Errors: `errBadMntOption`, `errBadOptionArg`, `errBadOptionNoArg`, `errBadVolDest`, `errBadVolSrc`, `errDuplicateDest`.
- Core functions:
  - `CacheParent()`: per-rootless-UID cache parent in temp dir.
  - `GetBindMount(...)`: parse `type=bind`, resolve context/from image/stage, validate opts, optional sanitizing bind via `bindFromChroot`, optional overlay conversion.
  - `GetCacheMount(...)`: parse `type=cache`, create/reuse cache dir, ownership/mode mapping, optional `sharing=locked` lockfile, optional overlay for image-backed cache.
  - `GetTmpfsMount(...)`: parse `type=tmpfs`.
  - `getMounts(...)`: parse mount list, dispatch by `type`, dedupe destination, aggregate cleanup artifacts.
  - `GetVolumes(...)`: merge `--volume` with `--mount`, enforce duplicate-destination rejection.
  - `UnlockLockArray(...)`: lock cleanup helper.
  - `convertToOverlay(...)`: overlay mount strategy for dirs/files.
  - `mountIsReadWrite(...)`: last-option-wins `ro`/`rw` semantics.

**Dependencies**
- OCI/specs: `opencontainers/runtime-spec/specs-go`.
- Storage/image lifecycle: `go.podman.io/storage`, `internalUtil.LookupImage`, `image.Mount`, `UnmountImage`.
- Path eval/validation: `copier.Eval`, `common/pkg/parse.ValidateVolume*`.
- Overlay: `buildah/pkg/overlay`.
- SELinux: `go-selinux` (default relabel behavior for cache mounts).
- ID mapping/ownership: `idtools`, `util.GetHostIDs`.
- Locking: `storage/pkg/lockfile`.
- Cleanup/mount ops: `storage/pkg/mount`, `os`.

**Integration role**
- Forms mount spec and side-effect metadata for run/build execution paths.
- Encodes BuildKit parity choices (default `rbind`, cache default writable/shared, default cache mode/uid/gid).
- Bridges CLI-ish mount syntax to secure host/container mount realization.

**Risks / caveats**
- Many deferred cleanup branches; regression risk is leaked mounts/overlays/locks/images if error handling changes.
- Parsing is duplicated with other parser code (`FIXME` comment), creating drift risk.
- `mountType` variable in `getMounts` is reused across loop iterations; if a later mount omits `type=`, it inherits previous type (intentional or subtle behavior to verify).
- Security-sensitive path handling depends on `copier.Eval` + `bindFromChroot`; non-Linux behavior differs.
- Cache locking only for `sharing=locked`; incorrect release paths can deadlock concurrent builds.

**Study notes**
- Validate lifecycle contract at call sites: returned `mountedImages`, `intermediateMounts`, `overlayMounts`, and `targetLocks` must always be cleaned.
- Good candidate for focused tests:
  - duplicate destination conflicts across `--volume` + `--mount`
  - mixed mount types with omitted `type=`
  - `from=` stage/image flows
  - cache `sharing=locked` lock release on failure paths
  - non-directory overlay behavior (`convertToOverlay`).

