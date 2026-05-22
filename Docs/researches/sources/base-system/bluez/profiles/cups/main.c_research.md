# Research: sources/base-system/bluez/profiles/cups/main.c

## Purpose
Primary executable for BlueZ’s CUPS backend (`bluetooth` backend behavior): printer discovery/listing, IEEE 1284 device-id lookup, URI parsing, SDP service resolution, and dispatch to SPP/HCRP print engines.

## Important symbols/config
- Core state:
  - `struct cups_device { bdaddr, name, id }`
  - globals: `device_list`, `loop`, `conn`, `doing_disco`.
- XML parsing for SDP record text:
  - `ATTRID_1284ID` (`0x0300`) and `sdp_xml_parse_record()` extracting IEEE 1284 ID.
- D-Bus/BlueZ workflows:
  - `device_get_ieee1284_id()` uses `org.bluez.Device1.DiscoverServices` (HCRP UUID filter).
  - `device_is_printer()`/`parse_device_properties()` filter by class bits (`major=0x06` and imaging bit).
  - discovery signal filter handles `DeviceFound`, `DeviceDisappeared`, and `PropertyChanged(Discovering)`.
- Public CLI behaviors in `main()`:
  - no args: list printers.
  - `--get-deviceid <bdaddr>`: print IEEE 1284 ID.
  - print job mode: `printer-uri job-id user title copies options [file]`.
- Protocol selection:
  - explicit URI suffix `/spp` or `/hcrp`.
  - auto mode prefers HCRP then falls back to SPP.

## Dependencies
- GLib (`GSList`, `GMainLoop`, `GMarkup` parser).
- D-Bus + `gdbus` integration against BlueZ system bus.
- BlueZ SDP APIs (`sdp_connect`, service search helpers from `sdp.c`).
- Print transports from `spp.c` and `hcrp.c` via `cups.h`.

## Integration role
This file is the orchestration layer:
1. Discovery plane: emits CUPS “direct …” device lines with URI and optional 1284 ID.
2. Capability resolution plane: obtains transport params via SDP.
3. Data plane handoff: invokes `spp_print` or `hcrp_print` and maps errors to CUPS backend status with retry/failover behavior.

## Risks
- URI parsing likely bug: validates `uri` from `DEVICE_URI` but decodes Bluetooth address from `argv[0] + 12`, which can diverge.
- BlueZ API surface appears mixed/legacy (`org.bluez.Manager`, `Adapter1`, `Device1`, `GetProperties` style usage); fragile across BlueZ versions.
- Signal-handling branches reference `action` without declaration in shown code, dependent on compile-time macro paths.
- Discovery/control flow uses blocking D-Bus calls (`send_with_reply_and_block`), which can hang under bus/service issues.
- Memory hygiene is mostly explicit, but list teardown in `discovery_completed()` frees only list links, not every allocated `cups_device` payload.

## Study notes
- Start tracing from `main()` argument modes to separate discovery-only and print-job execution.
- For field failures, compare class mode (`CLASS` env) vs standalone queue behavior; retry and failover differ intentionally.
- Confirm runtime BlueZ interface compatibility before porting this backend logic.
