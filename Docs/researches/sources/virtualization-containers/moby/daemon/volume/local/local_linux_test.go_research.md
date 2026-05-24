# Research: sources/virtualization-containers/moby/daemon/volume/local/local_linux_test.go

Source group: `group-032667-10a1447a3076`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/volume/local/local.go`

- Purpose: Core implementation of Docker’s local volume driver (`Root` + `localVolume`), including discovery on daemon start, create/list/get/remove lifecycle, mount refcounting, option persistence, and live-restore bookkeeping.
- Important symbols/config:
  - `Root{path, volumes, quotaCtl, rootUID/rootGID}` is the in-memory registry and filesystem root.
  - `localVolume{rootPath, path, optsFile, opts, active}` tracks one volume’s metadata/state.
  - Constants: `_data` (`volumeDataPathName`) for payload path, `opts.json` for persisted options, `volumes` root dir.
  - `volumeNameRegex = names.RestrictedNamePattern` and `validateName` enforce safe names.
  - `ErrNotFound` for lookup miss.
- Dependencies:
  - Internal: `idtools`, `quota`, `names`, `volume`, `errdefs`.
  - Sys/util: `user.MkdirAllAndChown`, `atomicwriter.WriteFile`, `containerd/log`.
- Integration role:
  - Implements volume driver-facing methods (`Create`, `Remove`, `Get`, `List`, `Scope`, `Name`).
  - Delegates platform behavior to OS-specific methods (`validateOpts`, `setOpts`, `mount`, `unmount`, `postMount`, `restoreIfMounted`).
  - Supports live restore via `LiveRestoreVolume`.
- Risks:
  - `active.count` mismatch can block removal or produce stale mount state; code has defensive logging for zero-decrement bug.
  - Removal safety relies on symlink resolution/prefix check; TODO notes potential ambiguity about checking `_data` vs `rootPath`.
  - `loadOpts` tolerates missing/invalid historical states partially; malformed JSON hard-fails startup for that volume.
- Study notes:
  - Trace flow: `New()` scan/load/restore -> `Create()` mkdir/chown/setOpts -> `Mount()/Unmount()` refcount -> `Remove()` safety gates.
  - `getAddress`/`getPassword` parse comma-delimited `o=` mount options and are reused in Unix mount paths.

## `sources/virtualization-containers/moby/daemon/volume/local/local_linux_test.go`

- Purpose: Linux-only behavior tests for quota enforcement, option validation, and network mount option normalization.
- Important symbols/config:
  - Quota constants: `quotaSize=1MiB`, `quotaSizeLiteral="1M"`.
  - `mandatoryOpts` overridden in test for deterministic validation matrix.
  - Table-driven tests in `TestVolCreateValidation` and `TestVolMountOpts`.
- Dependencies:
  - `daemon/internal/quota` helpers (`CanTestQuota`, `PrepareQuotaTestImage`, `WrapMountTest`).
  - `gotest.tools` assertions; `containerd/errdefs` for error type checks.
- Integration role:
  - Verifies `Root.Create` validation contracts and user-facing errors.
  - Verifies `getMountOptions` resolution behavior for `cifs`/`nfs` and `addr=` handling.
  - Exercises quota path in `postMount` via real write attempts.
- Risks:
  - Some assertions use `assert.ErrorContains(..., "")` (broad match) and may miss precise failure mode changes.
  - Tests mutate package-global `mandatoryOpts`; safe here but can couple tests if parallelization changes.
- Study notes:
  - CIFS rule: port in device URL is rejected; must pass via `o=`.
  - Quota unsupported path is explicitly expected to reject `size` both at create-time and mount-time.

## `sources/virtualization-containers/moby/daemon/volume/local/local_test.go`

- Purpose: Cross-platform/general unit tests for parsing helpers, lifecycle operations, restart reload, name validation, and mount refcount semantics (with root/mount prerequisites for some cases).
- Important symbols/config:
  - `TestGetAddress`, `TestGetPassword` validate option-string parsers.
  - `TestRemove`, `TestInitializeWithVolumes`, `TestCreate`, `TestValidateName` cover core `Root` behavior.
  - `TestCreateWithOpts` (non-Windows, root) validates actual tmpfs mount and persisted opts across restart.
  - `TestReloadNoOpts` checks compatibility with empty/null legacy opts data.
- Dependencies:
  - `mountinfo` for mount inspection.
  - `skip` for platform/privilege gating.
- Integration role:
  - Guards backward compatibility for reload path and volume option persistence.
  - Confirms mount refcount increments/decrements and that mount remains active until final unmount.
- Risks:
  - `TestReloadNoOpts` writes files under `rootDir/test2` and `rootDir/test3` rather than explicit volume `opts.json` paths; intent is clear but path targeting is easy to misread.
  - Some tests are runtime-gated (root required), so CI coverage depends on environment.
- Study notes:
  - Name policy disallows path-like traversal patterns and dot-only names.
  - Reload behavior intentionally tolerates historical `null`/empty opts representations.

## `sources/virtualization-containers/moby/daemon/volume/local/local_unix.go`

- Purpose: Unix implementation for option validation, mount option translation, actual mount/unmount, quota application, mount-state restoration, and creation timestamp extraction.
- Important symbols/config:
  - `validOpts` (`type`, `o`, `device`, `size`) and `mandatoryOpts` define accepted/required combinations.
  - `optsConfig` stores persisted mount/quota settings.
  - `getMountOptions` rewrites network targets (`addr=` and CIFS host resolution).
  - `postMount` applies quota via `quotaCtl.SetQuota`.
- Dependencies:
  - `moby/sys/mount`, `moby/sys/mountinfo`, `docker/go-units`, `net/url`, `net`.
  - Internal `quota`, `errdefs`.
- Integration role:
  - Supplies platform-specific hooks invoked from `local.go` lifecycle methods.
  - Sanitizes mount errors by masking password in failure messages.
  - `restoreIfMounted` supports daemon restart/live restore coherence.
- Risks:
  - DNS-dependent host resolution can fail mount even with otherwise valid config.
  - Password masking is single replacement; unusual formatting might still leak variants.
  - `needsMount` only checks presence of `MountDevice`/`MountType`; unexpected partial opts could create edge behavior.
- Study notes:
  - CIFS device host can be rewritten to IP; NFS device generally stays unchanged unless `addr=` present.
  - Quota validation occurs both at create-time and post-mount enforcement time.

## `sources/virtualization-containers/moby/daemon/volume/local/local_windows.go`

- Purpose: Windows stub implementation where advanced mount options are unsupported; keeps local volume lifecycle API-compatible.
- Important symbols/config:
  - Empty `optsConfig`.
  - `validateOpts` rejects any non-empty opts (`InvalidParameter`).
  - `needsMount=false`; `mount/unmount/postMount/restoreIfMounted` are no-ops.
  - `CreatedAt` uses Windows file creation time (`Win32FileAttributeData.CreationTime`).
- Dependencies:
  - `errdefs`, `pkg/errors`, Windows syscall structs.
- Integration role:
  - Provides platform-specific method set required by shared `local.go` logic without Unix mount/quota behavior.
- Risks:
  - Feature parity gap: users cannot use `type/device/o/size` semantics on Windows.
  - Silent no-op mount helpers can hide assumptions if higher layers expect Unix-like mount side effects.
- Study notes:
  - This file is the reason common code can call platform hooks unconditionally.

