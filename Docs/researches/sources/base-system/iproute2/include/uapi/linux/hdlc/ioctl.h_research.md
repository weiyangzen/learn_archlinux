# Research: sources/base-system/iproute2/include/uapi/linux/hdlc/ioctl.h

Source group: `group-003329-d5e5d15c6c67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iproute2/include/uapi/linux/hdlc/ioctl.h`

### Purpose
UAPI header defining constants and config structs used with HDLC-related `ioctl` control paths (synchronous serial, TE1, raw HDLC, Frame Relay, Cisco HDLC, X.25-over-HDLC). It is an ABI contract between userspace tools (e.g., `sethdlc`-style utilities) and kernel drivers.

### Important symbols / configuration surface
- `GENERIC_HDLC_VERSION` (`4`): explicit sync/version marker for userspace tooling compatibility.
- Clock mode enums:
  - `CLOCK_*` (`DEFAULT`, `EXT`, `INT`, `TXINT`, `TXFROMRX`) for DTE/DCE timing behavior.
- Line encoding enums:
  - `ENCODING_*` (`NRZ`, `NRZI`, `FM_*`, `MANCHESTER`).
- FCS/parity enums:
  - `PARITY_*` includes none + CRC16/CRC32 variants with different initial values/CCITT flavor.
- Frame Relay LMI enums:
  - `LMI_*` (`NONE`, `ANSI`, `CCITT`, `CISCO`).
- Config structs (ABI payloads):
  - `sync_serial_settings`, `te1_settings`
  - `raw_hdlc_proto`
  - `fr_proto`, `fr_proto_pvc`, `fr_proto_pvc_info`
  - `cisco_proto`
  - `x25_hdlc_proto`
- `PPP` note: ioctl expects zero-length config payload currently.

### Dependencies
- Uses `IFNAMSIZ` in `fr_proto_pvc_info.master`; relies on upstream include chain to provide it.
- Guarded by `#ifndef __ASSEMBLY__` for C-only type definitions.
- As a UAPI header, depends on strict layout stability (`unsigned int/short` fields and field order).

### Integration role
- Consumed by userspace network tooling in iproute2 ecosystem and by kernel HDLC/framer drivers implementing ioctl handlers.
- Provides shared symbolic values so CLI/config tools can map user options to driver-level protocol parameters.
- Acts as low-level control-plane schema for legacy WAN/serial interfaces.

### Risks / pitfalls
- ABI fragility: changing field types/order breaks userspace/kernel compatibility.
- Architecture/layout concerns: fixed-width intent is implicit (`unsigned int/short`), not `__u32/__u16`; portability assumptions depend on Linux UAPI conventions.
- Semantic mismatch risk: clocking/encoding/parity enums are hardware/driver-dependent; unsupported combinations may fail at runtime.
- Potential include-order hazard if `IFNAMSIZ` is not visible before this header.

### Study notes
- Treat this file as an ABI definition, not just internal headers.
- When tracing behavior, pair with kernel HDLC ioctl handlers to see which struct fields are actually honored per driver.
- Verify how iproute2/sethdlc validates and serializes each struct before ioctl calls; many errors surface only at driver boundary.

