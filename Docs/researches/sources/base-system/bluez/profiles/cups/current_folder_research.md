# Folder Research: sources/base-system/bluez/profiles/cups

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 5
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/profiles/cups/cups.h`

- Status: `OK`
- Shared interface header for the BlueZ CUPS Bluetooth backend profile code. It centralizes backend exit-code semantics and cross-module function prototypes for service discovery and print transport implementations.
- - `enum { CUPS_BACKEND_OK ... CUPS_BACKEND_RETRY }`: CUPS backend return contract. `CUPS_BACKEND_RETRY` is explicitly BlueZ-specific retry signaling.

### `sources/base-system/bluez/profiles/cups/hcrp.c`

- Status: `OK`
- Implements Hardcopy Cable Replacement Profile (HCRP) print transport over Bluetooth L2CAP for the BlueZ CUPS backend, including control-channel credit/status PDUs and data-channel streaming.
- - HCRP PDU constants:

### `sources/base-system/bluez/profiles/cups/main.c`

- Status: `OK`
- Primary executable for BlueZ’s CUPS backend (`bluetooth` backend behavior): printer discovery/listing, IEEE 1284 device-id lookup, URI parsing, SDP service resolution, and dispatch to SPP/HCRP print engines.
- - Core state:

### `sources/base-system/bluez/profiles/cups/sdp.c`

- Status: `OK`
- Service Discovery Protocol helper module that resolves Bluetooth print transport endpoints for HCRP and SPP.
- - `sdp_search_hcrp(...)`:

### `sources/base-system/bluez/profiles/cups/spp.c`

- Status: `OK`
- Implements Serial Port Profile (SPP) print fallback over Bluetooth RFCOMM for the CUPS backend.
- - Public entry: `spp_print(bdaddr_t *src, bdaddr_t *dst, uint8_t channel, int fd, int copies, const char *cups_class)`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
