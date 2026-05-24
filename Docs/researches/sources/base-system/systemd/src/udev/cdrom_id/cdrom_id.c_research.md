# Research: sources/base-system/systemd/src/udev/cdrom_id/cdrom_id.c

Source group: `group-008872-417bac8d4218`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/udev/cdrom_id/cdrom_id.c`

### Purpose
`cdrom_id` is a udev helper that probes an optical drive node and prints `ID_CDROM*` key-value properties to stdout for udev environment import. It also optionally performs media lock/unlock/eject actions.

### Important symbols and configuration
- `Context`: central probe state (fd, drive features, media feature/state, session/track counters, last session offset).
- `Feature` enum: maps MMC profile/feature codes (CD/DVD/BD/HDDVD/MO/MRW) plus synthetic entries used for capability fallback.
- `MediaState` enum: `blank`, `appendable`, `complete`, `other`.
- CLI flags:
- `-l/--lock-media`
- `-u/--unlock-media`
- `-e/--eject-media`
- `-d/--debug`
- Probing pipeline in `run()`:
- `open_drive()` with EBUSY retry/jitter
- `cd_capability_compat()` via legacy `CDROM_GET_CAPABILITY`
- `cd_media_compat()` for quick media presence
- `cd_inquiry()` MMC device check
- `cd_profiles()` (or `cd_profiles_old_mmc()` fallback)
- `cd_media_toc()` and `cd_media_info()` for detailed media/session/track metadata
- Output path:
- `print_feature()` + `feature_to_string[]` lookup
- `print_properties()` emits final `ID_CDROM*` properties.

### Dependencies
- Kernel/userspace interfaces:
- Linux CD-ROM ioctls (`linux/cdrom.h`)
- SCSI generic `SG_IO` (`scsi/sg.h`)
- MMC command constants (`GPCMD_*`)
- Systemd shared utilities:
- logging (`log_*`)
- option parsing (`options.h`, `OptionParser`)
- allocation/helpers (`GREEDY_REALLOC`, `safe_close`, unaligned reads, string tables, etc.).

### Integration role
This binary is part of udev device property generation for optical drives. Its stdout properties drive higher-level automount/policy behavior and media-type-specific logic in userspace. It also supports hardware button/eject event workflows by managing door lock state.

### Risks and edge cases
- Hardware variance:
- pre-MMC2 devices require fallback logic; unsupported commands are expected.
- Some drives/media misreport blank/complete state; code compensates heuristically (notably DVD-RW/DVD+RW/DVD-RAM).
- SG_IO error handling:
- returns mixed negative errno and positive SCSI sense-derived codes; callers must preserve semantics.
- Large/variable response lengths:
- defensive truncation in GET CONFIGURATION and TOC parsing avoids overrun, but may lose details.
- Silent best-effort behavior:
- several probe steps are intentionally non-fatal; output may be partial but still marked `ID_CDROM=1`.
- Concurrency/device readiness:
- open retries for `EBUSY`; transient race conditions around tray/media changes can still affect consistency.

### Study notes
- `scsi_cmd` abstraction is the core pattern: init, set bytes, run, decode sense.
- Distinguish “drive capability” vs “current media profile”:
- capability comes from both legacy ioctl and MMC profile list
- media profile/state is current disc-dependent.
- Property emission has compatibility aliases (`ID_CDROM_DVD_RW`, `ID_CDROM_DVD_R_DL`, etc.) layered on raw features.
- Good next deep-dive points: where udev rules consume these `ID_CDROM*` fields, and how this behavior compares with `blkid`/udisks probing paths.

