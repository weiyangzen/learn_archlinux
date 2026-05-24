# Research: sources/base-system/systemd/src/udev/ata_id/ata_id.c

Source group: `group-008871-74b546ab493f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/udev/ata_id/ata_id.c`

### Purpose
`ata_id` is a udev helper that probes an ATA/ATAPI block device and emits a stable identifier or `KEY=VALUE` properties (with `--export`) for udev rule consumption (`ID_ATA`, `ID_MODEL`, `ID_SERIAL`, feature flags, SATA/WWN/rotation metadata).

### Important symbols and configuration
- `COMMAND_TIMEOUT_MSEC` = 30s for SG_IO commands.
- CLI globals:
  - `arg_export` (`-x/--export`) toggles environment-style output.
  - `arg_device` is the required single device path argument.
- Probe path:
  - `disk_scsi_inquiry_command()` sends SCSI INQUIRY (SG_IO v4, fallback v3).
  - `disk_identify_command()` sends ATA PASS-THROUGH(12) IDENTIFY DEVICE (`0xEC`).
  - `disk_identify_packet_device_command()` sends ATA PASS-THROUGH(16) IDENTIFY PACKET DEVICE (`0xA1`).
  - `disk_identify()` orchestrates inquiry + safe command selection by peripheral type, rejects all-zero identify payloads.
- Endianness/data cleanup helpers:
  - `disk_identify_get_string()`, `disk_identify_fixup_string()`
  - `disk_identify_fixup_uint16()` via `unaligned_read_le16`/`unaligned_write_ne16`.
- Main flow:
  - `run()` parses args, opens device, prefers SG_IO identify path, falls back to `HDIO_GET_IDENTITY`, normalizes strings, prints either exported properties or `model[_serial]`.

### Dependencies
- Kernel/user ABI headers: `linux/bsg.h`, `scsi/sg.h`, `linux/hdreg.h`, `sys/ioctl.h`.
- systemd internal utilities:
  - logging/error: `log.h`, `errno-util.h`
  - CLI/help: `options.h`, `help-util.h`, `format-table.h`
  - udev sanitization: `udev-util.h`, `device-nodes.h`
  - misc infra: `fd-util.h`, `strv.h`, `unaligned.h`, `main-func.h`.

### Integration role
- Acts as a low-level metadata producer in the udev pipeline.
- Exports normalized, rule-friendly identifiers/features used by persistent naming and policy rules.
- Includes ATAPI safety gating (SCSI INQUIRY first) to avoid dangerous opcode collisions on optical-class devices.

### Risks / edge cases
- Hardware/driver variability: SG_IO v4/v3 behavior and sense-data interpretation can differ; fallback coverage is partial.
- Safety depends on correct peripheral type reporting; malformed inquiry data could misroute command selection.
- Feature-bit interpretation assumes valid identify words; some firmware returns inconsistent/reserved values.
- All-zero IDENTIFY rejection avoids bogus output but may hide marginal device states.
- `HDIO_GET_IDENTITY` fallback may be unavailable on some modern stacks.

### Study notes
- Key safety rationale is in comments around the INQUIRY pre-check (historical bug around accidental blank-media behavior).
- Review output mapping in `run()` for udev property contracts (`ID_ATA_*`, `ID_WWN*`, `ID_TYPE`, `ID_BUS`).
- If extending fields, follow existing pattern: fixup selected words first, then decode/print sanitized values.

