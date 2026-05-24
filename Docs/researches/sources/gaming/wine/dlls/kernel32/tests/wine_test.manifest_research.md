# Research: sources/gaming/wine/dlls/kernel32/tests/wine_test.manifest

Source group: `group-018960-d47914ee6df0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/kernel32/tests/volume.c`

- **Purpose**
  - Comprehensive Wine conformance test suite for `kernel32` volume/storage APIs plus related NT/IOCTL behavior.
  - Verifies Win32-visible semantics, error codes, buffer sizing rules, path normalization, mount-point/symlink interactions, and selected device-level storage controls.

- **Important symbols and configuration**
  - Dynamic API bindings from `kernel32.dll`: `pFindFirstVolumeA`, `pGetVolumePathNamesForVolumeName[A/W]`, `pCreateSymbolicLinkA`, `pGetVolumeInformationByHandleW`, `pGetDiskSpaceInformationA`, etc.
  - Packed helper structs with size assertions for DVD ioctl payloads:
    - `COMPLETE_DVD_LAYER_DESCRIPTOR` (`C_ASSERT == 22`)
    - `COMPLETE_DVD_MANUFACTURER_DESCRIPTOR` (`C_ASSERT == 2053`)
  - SCSI/DVD constants and canned CDBs:
    - `inquiry_cmd` (`0x12` INQUIRY), `read_cmd` (`0x28` READ(10))
    - `SCSISTAT_*`, `SCSI_SENSE_*`, `READ_ONLY_DIRECT_ACCESS_DEVICE`.
  - Heavy use of Wine test macros: `ok`, `todo_wine`, `broken`, `skip`, `win_skip`, `trace`.

- **Dependencies**
  - Win32 headers/APIs (`winbase`, `winioctl`, volume/path/mount APIs).
  - NT-native APIs (`NtQueryInformationFile`, `NtFsControlFile`, `NtDeviceIoControlFile`, `NtQueryVolumeInformationFile`).
  - DDK/storage headers (`ntddscsi.h`, `ntddstor.h`, `ntddcdvd.h`, `mountmgr.h`, `ntifs.h`).
  - Runtime environment expectations: drive letters, `C:\`, mount manager, optional CDROM, optional `\\.\PhysicalDrive0`, permission to create mount points/symlinks.

- **Integration role**
  - Acts as a regression/conformance contract for Wine’s `kernel32` volume subsystem.
  - Covers both high-level API behavior and low-level device ioctls to catch mismatches that real Windows apps/drivers rely on.
  - `START_TEST(volume)` centralizes all subtests; this file is a major compatibility signal for path/volume semantics.

- **Risks / fragility areas**
  - Environment-sensitive assumptions: often hardcodes `C:\`, NTFS-like geometry (`BytesPerSector==512`, `SectorsPerAllocationUnit==8`), and Windows directory existence.
  - Privilege/device variance: mounting folders, querying physical drives, CDROM ioctls can fail by permissions/VM/hardware.
  - Version divergence is explicitly encoded (`broken`, `todo_wine`), so behavior expectations are intentionally non-uniform across OS versions.
  - Some tests are skipped because of known crashes on legacy Windows (`if (0)` blocks), highlighting API edge instability.

- **Study notes**
  - Good reference for exact Windows error mapping under malformed path/buffer inputs (`ERROR_FILENAME_EXCED_RANGE`, `ERROR_INVALID_NAME`, etc.).
  - Demonstrates mount-point vs symlink resolution differences and recursive path-resolution edge cases.
  - Shows expected IOCTL structure contracts and output-size behavior for storage/SCSI paths.
  - `check_disk_space_information_()` captures invariants for `DISK_SPACE_INFORMATION` and is useful when implementing `GetDiskSpaceInformationA`.

## `sources/gaming/wine/dlls/kernel32/tests/wine_test.manifest`

- **Purpose**
  - Minimal assembly manifest used by tests.

- **Important symbols and configuration**
  - `<assemblyIdentity version="1.0.0.0" name="Wine.Test"/>`.

- **Dependencies**
  - XML manifest schema `urn:schemas-microsoft-com:asm.v1`; no additional policy/dependency declarations in this file.

- **Integration role**
  - Provides a stable test assembly identity for the Wine test binary/context.

- **Risks / study notes**
  - Very low complexity; risk is mainly accidental identity/name/version changes affecting manifest-based lookup or test packaging assumptions.

