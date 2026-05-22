# diskspace.h Research

## Purpose
Defines mountpoint accounting types and declares disk-space check APIs.

## Important Symbols And Config
- Enums: `mount_used_level`, `mount_fsinfo`.
- Struct: `alpm_mountpoint_t` (mount path, block counters, fsinfo state, readonly bit, fs stats).
- APIs: `_alpm_check_diskspace`, `_alpm_check_downloadspace`.
- Include guard: `ALPM_DISKSPACE_H`.

## Dependencies
- Conditional system mount/stat includes and `alpm.h`.

## Integration Role
- Shared interface used by transaction/download code to enforce space constraints.

## Risks
- ABI sensitivity from platform-specific filesystem stat type definitions.

## Study Notes
- Encapsulates cross-platform mount stat payload behind `FSSTATSTYPE`.
