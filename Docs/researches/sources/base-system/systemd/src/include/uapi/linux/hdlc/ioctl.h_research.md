# Research: sources/base-system/systemd/src/include/uapi/linux/hdlc/ioctl.h

Source group: `group-008674-61cd5cb5cf20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/include/uapi/linux/hdlc/ioctl.h`

### Purpose
UAPI header defining **configuration constants and payload structs** used by Linux HDLC-related `ioctl` interfaces (sync serial, TE1, raw HDLC, Frame Relay, Cisco HDLC, X.25-over-HDLC). It is part of the userspace/kernel ABI surface.

### Important symbols / configuration
- `GENERIC_HDLC_VERSION` (`4`): explicit sync point with `sethdlc` userspace tool.
- Clock mode macros: `CLOCK_DEFAULT`, `CLOCK_EXT`, `CLOCK_INT`, `CLOCK_TXINT`, `CLOCK_TXFROMRX`.
- Line encoding macros: `ENCODING_*` (`NRZ`, `NRZI`, FM, Manchester, etc.).
- Parity/CRC macros: `PARITY_*` (none, CRC16 variants, CRC32 variants, CCITT/ITU-T variants).
- Frame Relay LMI mode macros: `LMI_*` (`NONE`, `ANSI`, `CCITT`, `CISCO`).
- ABI structs (under `#ifndef __ASSEMBLY__`):
  - `sync_serial_settings`, `te1_settings`
  - `raw_hdlc_proto`
  - `fr_proto`, `fr_proto_pvc`, `fr_proto_pvc_info`
  - `cisco_proto`
  - `x25_hdlc_proto`
- Comment notes PPP requires no extra struct payload (`length = 0` for ioctl).

### Dependencies
- Uses `IFNAMSIZ` in `fr_proto_pvc_info.master`, so compilation expects networking interface-size definitions to be visible via included headers in surrounding build context.
- Guarded as UAPI (`include/uapi/...`) and assembly-safe via `__ASSEMBLY__`.

### Integration role
Acts as a **shared contract** between kernel drivers/subsystems and userspace configuration tools. Consumers pass these structs as ioctl arguments; drivers interpret fields exactly as defined here.

### Risks / gotchas
- Numeric macros are ABI values; changing them breaks userspace compatibility.
- Struct layout/alignment is ABI-significant; field reordering/type changes are unsafe.
- No enum typing, so invalid integer values are easy to pass unless validated by caller/driver.
- Version coupling (`GENERIC_HDLC_VERSION`) implies userspace tooling may reject mismatched expectations.

### Study notes
- Cross-read with the corresponding ioctl command-number definitions and HDLC driver handling code to map each struct to specific ioctl ops.
- Verify where `IFNAMSIZ` is pulled in for this header in the local include chain.
- For behavior details (timeouts/retries/windows/LMI semantics), inspect protocol-specific kernel handlers; this file defines shape, not policy.

