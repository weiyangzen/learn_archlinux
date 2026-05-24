# Research: sources/virtualization-containers/buildah/copier/copier_windows_test.go

Source group: `group-027250-e213a32dc3cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/copier/copier.go`
- **Purpose:** Core filesystem copy engine used by Buildah for `Eval`, `Stat`, `Get`, `Put`, `Mkdir`, `Mkfile`, `Remove`, `Ensure`, and `ConditionalRemove`, with optional chroot isolation and tar-stream transfer.
- **Important symbols/config:**
  - `requestType` + `request`/`response` structs define an internal RPC protocol.
  - `copier()` routes to `copierWithSubprocess` (reexec + chroot) or `copierWithoutSubprocess`.
  - `extendedGlob()` adds `**` recursive glob support and sorts output for determinism.
  - `resolvePath()` bounds traversal to `root` and resolves symlinks (best-effort, explicitly not race-safe).
  - `GetOptions`/`PutOptions` expose behavior switches: wildcard policy, symlink deref, xattrs, setuid/setgid/sticky stripping, ownership/mode mapping, archive expansion, rename rules, cross-device skip, timestamp forcing.
- **Dependencies:** `go.podman.io/storage` (`archive`, `fileutils`, `idtools`, `reexec`), `go.podman.io/image` (`compression`, `types`), stdlib tar/json/path/syscall, and xattr/syscall helpers in sibling files.
- **Integration role:** This is the package’s control plane and data plane: request normalization, path safety shaping, tar production/extraction, and metadata mapping all converge here.
- **Risks:**
  - `resolvePath()` is intentionally not TOCTOU-safe; concurrent FS mutation can change outcomes.
  - Complex symlink/root rewriting paths are high regression risk across platforms.
  - `looksLikeAbs(candidate string)` indexes `candidate[0]` and assumes non-empty input.
  - `copierWithoutSubprocess` has an `os.Exit(1)` path during absolute-glob rewrite failure (surprising in library code).
- **Study notes:** Trace one end-to-end flow (`Get` and `Put`) first, then map option flags to branches in `copierHandlerGetOne` and `copierHandlerPut`.

## FILE: `sources/virtualization-containers/buildah/copier/copier_linux_test.go`
- **Purpose:** Linux-specific behavior tests for permission handling and `NoCrossDevice`.
- **Important symbols/config:**
  - `getWrapped()`/`getWrappedMain()` run `Get` via `reexec` and optionally drop capabilities.
  - `TestGetPermissionError*` verifies `IgnoreUnreadable` true/false behavior under dropped `CAP_DAC_*`.
  - `TestGetNoCrossDevice` uses mount namespace + tmpfs mount to confirm subtree content skipping.
- **Dependencies:** `moby/sys/capability`, `x/sys/unix`, `go.podman.io/storage/pkg/mount`, `reexec`.
- **Integration role:** Validates critical runtime semantics that only appear on Linux privilege/mount models.
- **Risks:** Requires root/capability semantics and mount namespace; flaky behavior possible in restricted CI/containerized runners.
- **Study notes:** Good reference for real-world unreadable-path and mount-boundary expectations.

## FILE: `sources/virtualization-containers/buildah/copier/copier_test.go`
- **Purpose:** Main cross-platform behavioral test suite covering nearly all public copier operations.
- **Important symbols/config:**
  - Shared fixtures: `makeArchive`, `makeContextFromArchive`, `testArchives`, `expectedError`.
  - Exhaustive option matrix tests for `Get`/`Put` (`Rename`, wildcard behavior, xattrs stripping, symlink deref, `Parents`, timestamp forcing, overwrite policies, device handling).
  - Path/safety-focused tests: `cleanerReldirectory`, remove via symlinked paths, ensure/conditional-remove semantics.
  - Regression test for trailing-null tar streams (`TestTarPut*`, issue #6573 comment).
- **Dependencies:** `testify`, `reexec`, `idtools`, `types.OptionalBool`, stdlib tar/fs/walk.
- **Integration role:** Defines contract surface for package behavior and edge-case semantics.
- **Risks:** Large matrix tests can mask intent; failures may be hard to localize without narrowing by case name.
- **Study notes:** Start with `testGetMultiple` cases to understand wildcard/exclude/include/rename interactions.

## FILE: `sources/virtualization-containers/buildah/copier/copier_unix_test.go`
- **Purpose:** Unix build-tag wrapper tests that rerun shared test logic with `canChroot=true`.
- **Important symbols/config:** `Test*Chroot` wrappers gate on `uid==0`; Unix ownership assertion expects `UID/GID == 0` in stat results.
- **Dependencies:** Shared test helpers from `copier_test.go`.
- **Integration role:** Verifies parity between direct mode and subprocess+chroot mode on Unix.
- **Risks:** Root-only coverage; non-root CI skips these branches.
- **Study notes:** Confirms chroot path rewriting logic should match non-chroot semantics.

## FILE: `sources/virtualization-containers/buildah/copier/copier_windows_test.go`
- **Purpose:** Windows-specific ownership expectation helper.
- **Important symbols/config:** `checkStatInfoOwnership()` asserts unsupported ownership reports as `-1/-1`.
- **Dependencies:** `testify/require`.
- **Integration role:** Normalizes stat ownership assertions for Windows where POSIX uid/gid is unavailable.
- **Risks:** Minimal coverage; only ownership assertion differs here.
- **Study notes:** Ownership behavior is delegated to platform syscall layer.

## FILE: `sources/virtualization-containers/buildah/copier/hardlink_not_uint64.go`
- **Purpose:** Platform-specific conversion of `syscall.Stat_t` device/inode into uniform `uint64` fields.
- **Important symbols/config:** `makeHardlinkDeviceAndInode` cast path for darwin + linux mips variants.
- **Dependencies:** `syscall.Stat_t`.
- **Integration role:** Supports hardlink dedup key generation in `hardlinkChecker`.
- **Risks:** Build-tag correctness is essential; wrong selection would break hardlink detection.
- **Study notes:** Pair with `hardlink_uint64.go` to see ABI normalization strategy.

## FILE: `sources/virtualization-containers/buildah/copier/hardlink_uint64.go`
- **Purpose:** Same as above for platforms where `Stat_t.Dev/Ino` are already `uint64`.
- **Important symbols/config:** Direct assignment without casts.
- **Dependencies:** `syscall.Stat_t`.
- **Integration role:** Hardlink identity key constructor.
- **Risks:** Same build-tag sensitivity.
- **Study notes:** Confirms architecture portability handling is intentionally split by tags.

## FILE: `sources/virtualization-containers/buildah/copier/hardlink_unix.go`
- **Purpose:** Unix hardlink tracking to emit tar hardlink entries instead of duplicate regular-file payloads.
- **Important symbols/config:**
  - `hardlinkChecker` stores first-seen path by `(device,inode)` in `sync.Map`.
  - `Check()` only for regular files with `Nlink > 1`.
- **Dependencies:** `syscall.Stat_t`, `sync.Map`.
- **Integration role:** Used by `copierHandlerGetOne` for tar optimization/semantic preservation.
- **Risks:** Only effective when filesystem reports link counts/inodes reliably.
- **Study notes:** Read alongside Get path generation to understand link target naming impact.

## FILE: `sources/virtualization-containers/buildah/copier/hardlink_windows.go`
- **Purpose:** No-op hardlink checker for non-linux/non-darwin builds.
- **Important symbols/config:** `Check()` always empty; `Add()` no-op.
- **Dependencies:** none beyond `os.FileInfo`.
- **Integration role:** Keeps shared Get logic compiling where Unix inode semantics aren’t used here.
- **Risks:** Hardlink collapsing disabled on these targets.
- **Study notes:** Intentional capability downgrade by platform.

## FILE: `sources/virtualization-containers/buildah/copier/mknod_int.go`
- **Purpose:** Wrapper for `unix.Mknod` using `int` device arg on non-Windows, non-FreeBSD.
- **Important symbols/config:** `mknod(path, mode, dev int)`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Called by `Put` for char/block device archive entries.
- **Risks:** Requires privileges; error paths in `Put` must handle this.
- **Study notes:** Complements FreeBSD variant signature adaptation.

## FILE: `sources/virtualization-containers/buildah/copier/mknod_uint64.go`
- **Purpose:** FreeBSD-specific `mknod` wrapper adapting dev type to `uint64`.
- **Important symbols/config:** casts `int` -> `uint64`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Platform ABI compatibility for device node creation in `Put`.
- **Risks:** Same privilege constraints.
- **Study notes:** Small but critical for FreeBSD buildability.

## FILE: `sources/virtualization-containers/buildah/copier/syscall_unix.go`
- **Purpose:** Unix syscall abstraction layer for chroot, ownership, times, special files, and device checks.
- **Important symbols/config:**
  - `canChroot = os.Getuid()==0`.
  - `chroot()` performs `Chdir(root) -> Chroot(root) -> Chdir("/")`.
  - `lutimes()` defaults zero times to `now`.
  - `owner()` reads uid/gid from `Stat_t`.
  - `sameDevice()` compares `Stat_t.Dev` conservatively.
- **Dependencies:** `x/sys/unix`, `syscall`.
- **Integration role:** Backend used by `copier.go` to keep core logic mostly platform-agnostic.
- **Risks:** Privilege-dependent branches; failure ordering during chroot transitions is sensitive.
- **Study notes:** Important for understanding why tests toggle `canChroot`.

## FILE: `sources/virtualization-containers/buildah/copier/syscall_windows.go`
- **Purpose:** Windows syscall abstraction with graceful no-op/ENOSYS behavior where unsupported.
- **Important symbols/config:**
  - `canChroot=false`, `chroot()` no-op.
  - `mkfifo`/`mknod` return `ENOSYS`.
  - `chmod/chown/lchown` suppress `EWINDOWS` errors.
  - `lutimes()` skips symlinks and sets times via `windows.UtimesNano`.
  - `owner()` unsupported (`-1,-1,ENOSYS`).
- **Dependencies:** `x/sys/windows`, `syscall`.
- **Integration role:** Allows shared copier code to run on Windows with degraded POSIX features.
- **Risks:** Silent suppression of `EWINDOWS` may hide unsupported-op assumptions.
- **Study notes:** Explains Windows test ownership expectations and missing device/symlink semantics.

## FILE: `sources/virtualization-containers/buildah/copier/xattrs.go`
- **Purpose:** Extended-attribute preservation/filtering for supported Unix-like platforms.
- **Important symbols/config:**
  - `relevantAttributes`: `security.capability`, `security.ima`, `user.*`.
  - `irrelevantAttributes`: excludes `user.overlay.*` even if otherwise relevant.
  - Dynamic ERANGE retry loops with capped max size (64 MiB).
  - `Lsetxattrs` special-cases rootless failure on `security.ima` as warning.
- **Dependencies:** `x/sys/unix`, `storage/pkg/unshare`, `logrus`.
- **Integration role:** Hooked into `Get` (read into PAX records) and `Put` (restore from PAX).
- **Risks:** Large xattr blobs can fail at cap; rootless IMA handling is lossy by design.
- **Study notes:** Track `SCHILY.xattr.` namespace use in tar headers in `copier.go`.

## FILE: `sources/virtualization-containers/buildah/copier/xattrs_test.go`
- **Purpose:** Tests relevance filtering and xattr read/write behavior including ERANGE retry logic.
- **Important symbols/config:**
  - `init()` sets tiny initial buffers to force growth paths.
  - `TestXattrIsRelevant` validates allow/deny patterns.
  - `TestXattrs` round-trips `user.*` attributes; skips on `ENOTSUP`.
- **Dependencies:** `testify`, `syscall`.
- **Integration role:** Guards metadata-preservation behavior and error handling.
- **Risks:** Environment-dependent (filesystem xattr support).
- **Study notes:** Good starting point for validating portability assumptions in xattr layer.

## FILE: `sources/virtualization-containers/buildah/copier/xattrs_unsupported.go`
- **Purpose:** Fallback stubs when xattrs are unsupported by platform tags.
- **Important symbols/config:** `xattrsSupported=false`, `Lgetxattrs`/`Lsetxattrs` no-op.
- **Dependencies:** none.
- **Integration role:** Keeps higher-level logic simple by providing null implementation.
- **Risks:** Metadata silently dropped on unsupported platforms.
- **Study notes:** Behavior is explicit and tested via build tags rather than runtime checks.

