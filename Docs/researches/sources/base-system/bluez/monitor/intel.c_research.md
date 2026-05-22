# Research: sources/base-system/bluez/monitor/intel.c

## Purpose
Large vendor-specific decoder for Intel Bluetooth controllers. It parses Intel OCF commands, legacy and TLV version responses, vendor events, and extended telemetry TLV streams.

## Important Symbols / Config
- Lookup table APIs:
- `intel_vendor_ocf(uint16_t ocf)`
- `intel_vendor_evt(const void *data, int *consumed_size)`
- Command descriptor table: `vendor_ocf_table[]` with parser callbacks and size constraints.
- Event descriptor tables:
- `vendor_evt_table[]` for regular Intel vendor events.
- `vendor_prefix_evt_table[]` for prefixed extended events.
- Intel prefix constants: `intel_vendor_prefix[] = {0x87, 0x80}`.
- TLV decoding:
- `struct intel_version_tlv`, `intel_version_tlv_table[]`.
- `struct intel_tlv`, `intel_ext_subevent_table[]`, `process_ext_subevent()`.

## Dependencies
- Generic monitor helpers: `packet.h`, `display.h`, `vendor.h`, util readers.
- Lower decoders: `lmp.h`, `ll.h` for embedded trace payloads.
- Bluetooth headers for opcode helpers.

## Integration Role
- Acts as Intel plugin for the vendor-dispatch layer.
- Converts complex firmware diagnostics and telemetry into high-value operational metrics (errors, retries, packet types, latencies, RSSI/SNR counters, SCO quality counters).
- Supports both older event formats and newer prefixed/extended telemetry subevents.

## Risks
- High complexity and many hardcoded IDs/lengths increase maintenance burden.
- Unknown or malformed TLVs/events are partially dumped; future firmware additions require table updates.
- Some handlers assume minimum payload sizes from table metadata; upstream mismatch could surface decode errors.

## Study Notes
- Version handling has dual path: legacy fixed 10-byte response vs modern TLV response.
- Extended telemetry parser is defensive: checks subevent lengths and buffer boundaries before decode.
- Nonzero-value filtering for many counters reduces noise in typical traces.
