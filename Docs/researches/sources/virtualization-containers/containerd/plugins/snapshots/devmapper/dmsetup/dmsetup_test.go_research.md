# Research: sources/virtualization-containers/containerd/plugins/snapshots/devmapper/dmsetup/dmsetup_test.go

Source group: `group-028611-bc0dab50230f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/plugins/snapshots/devmapper/dmsetup/dmsetup.go`

**Purpose**
- Linux-only wrapper around `dmsetup` CLI for thin-pool/thin-device lifecycle used by containerd’s devmapper snapshotter.
- Converts command output/errors into typed Go structures and `unix.Errno` values for higher-level control flow.

**Important symbols / configuration**
- Constants: `DevMapperDir=/dev/mapper/`, `SectorSize=512`, thin-pool defaults `lowWaterMark=32768`, `skipZeroing=skip_block_zeroing`.
- Core lifecycle funcs: `CreatePool`, `ReloadPool`, `CreateDevice`, `ActivateDevice`, `CreateSnapshot`, `DeleteDevice`, `RemoveDevice`, `SuspendDevice`, `ResumeDevice`.
- Query funcs: `Info` (`DeviceInfo` parse), `Status` (`DeviceStatus` parse), `Table`, `Version`.
- Utility funcs: `GetFullDevicePath`, `BlockDeviceSize`, `DiscardBlocks`, `isInUse`.
- Error handling:
  - `ErrInUse` for discard protection.
  - `dmsetup()` executes CLI and maps stderr text to `unix.Errno` via `tryGetUnixError` + `parseDmsetupError`.
  - `RemoveDevice` special-cases `ENXIO` as benign (deferred already removed).

**Dependencies**
- Stdlib: `os/exec`, `os`, `io`, `fmt`, `strconv`, `strings`, `errors`.
- Kernel errno/types: `golang.org/x/sys/unix`.
- Internal discard helper: `plugins/snapshots/devmapper/blkdiscard`.

**Integration role**
- Acts as the lowest-level device-mapper command boundary for the snapshotter stack.
- Provides stable Go API and errno semantics so upper layers can implement idempotency/retry/dependency handling without parsing raw CLI text each time.

**Risks**
- Error parsing is text-based and locale/output-format sensitive; changes in `dmsetup` message wording can break errno mapping.
- `BlockDeviceSize` uses `SeekEnd`; assumes path behaves like a seekable block-backed file/device.
- `Status` parsing uses `strings.Split(output, " ")` (single-space split), potentially fragile with variable whitespace.
- `Info` allocates by number of split lines; unexpected empty lines could affect parse behavior.
- Relies on external binary availability/permissions (`dmsetup`, root-capable environment).

**Study notes**
- Thin mapping string formats are embedded here; understanding `thin-pool`/`thin` target syntax is key to debugging provisioning issues.
- `parseDmsetupError` explicit “not found” => `ENXIO` shortcut is important for deferred remove semantics.
- `DiscardBlocks` intentionally blocks discard on open devices (`OpenCount != 0`) to avoid unsafe mutation.

---

## FILE: `sources/virtualization-containers/containerd/plugins/snapshots/devmapper/dmsetup/dmsetup_test.go`

**Purpose**
- Linux integration test suite validating the `dmsetup` wrapper against real loopback-backed thin-pool operations.
- Verifies success paths plus errno behavior (`EEXIST`, `ENODATA`, `EBUSY`) and basic status/info parsing.

**Important symbols / configuration**
- Build/runtime constraints: `//go:build linux`, `testutil.RequiresRoot(t)` (must run as root).
- Test constants: `testPoolName`, `testDeviceName`, `deviceID`, `snapshotID`.
- End-to-end flow in `TestDMSetup`:
  1. Create loop devices from 16MiB temp images.
  2. `CreatePool` and `ReloadPool`.
  3. Device/snapshot create-delete lifecycle.
  4. Activate/status/suspend/resume/discard/remove.
  5. Pool removal and version query.
- Helper: `createLoopbackDevice` uses `mount.AttachLoopDevice` and `go-units` for image sizing.

**Dependencies**
- containerd: `core/mount`, `pkg/testutil`.
- Third-party: `github.com/docker/go-units`, `testify/assert`, `testify/require`.
- Kernel errno checks via `golang.org/x/sys/unix`.

**Integration role**
- Serves as contract tests for CLI wrapping + parser behavior in `dmsetup.go`.
- Ensures wrapper returns expected errno values used by higher-level snapshotter logic.

**Risks**
- Environment-sensitive: requires root, loop device support, `dmsetup`, and device-mapper kernel features; flaky/non-runnable in many CI sandboxes.
- Hardcoded expectations (for example table/status shapes like `Length == 2`) depend on chosen test sizes and dm target behavior.
- Primarily happy-path + selected errors; does not deeply fuzz malformed command output parsing.

**Study notes**
- Good reference for intended API usage ordering and teardown semantics.
- The tests confirm typed errno mapping is not cosmetic; callers are expected to branch on exact `unix.Errno` values.

