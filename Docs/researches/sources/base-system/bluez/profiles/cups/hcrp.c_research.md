# Research: sources/base-system/bluez/profiles/cups/hcrp.c

## Purpose
Implements Hardcopy Cable Replacement Profile (HCRP) print transport over Bluetooth L2CAP for the BlueZ CUPS backend, including control-channel credit/status PDUs and data-channel streaming.

## Important symbols/config
- HCRP PDU constants:
  - `HCRP_PDU_CREDIT_GRANT` (`0x0001`)
  - `HCRP_PDU_CREDIT_REQUEST` (`0x0002`)
  - `HCRP_PDU_GET_LPT_STATUS` (`0x0005`)
- Status constants include `HCRP_STATUS_SUCCESS` and error codes.
- Packed protocol structs:
  - `hcrp_pdu_hdr`
  - credit grant/request/status payload structs.
- Internal helpers:
  - `hcrp_credit_grant()` initializes flow control.
  - `hcrp_credit_request()` polls available printer credits.
  - `hcrp_get_lpt_status()` queries printer status after long stalls.
  - `hcrp_get_next_tid()` transaction id rollover guard.
- Public entry point: `hcrp_print(...)`.

## Dependencies
- Linux Bluetooth stack headers: `bluetooth.h`, `l2cap.h`, `sdp*.h`.
- POSIX sockets, `read`/`write`, signal handling, and `getsockopt(..., L2CAP_OPTIONS, ...)` for MTU.
- CUPS backend status enum from `cups.h`.

## Integration role
`main.c` selects this path when URI requests `hcrp` or auto-discovery prefers HCRP. `sdp.c` provides `ctrl_psm` + `data_psm`; `hcrp_print` opens two L2CAP sockets (control + data), negotiates credits, and streams print file chunks sized by available credits and MTU.

## Risks
- Protocol parsing trusts `read()` size before `memcpy` into fixed structs; truncated frames are not length-validated.
- `cp.credit` assignment in grant helper is not byte-order converted (`htonl` absent), potentially architecture/interoperability sensitive.
- `sigaction` branch references `action` without local declaration in this file, implying build depends on external conditions/macros.
- Retry behavior differs by CUPS class mode (`CLASS` env), which can mask transient protocol issues as failover events.
- Credit timeout loop (`>300` seconds) can stall jobs for long periods before status reporting.

## Study notes
- Focus on credit accounting (`credit`, `mtu`, `len`) when debugging partial output.
- Control/data socket lifecycle symmetry is good; most early-return paths close both sockets.
- HCRP here is stricter than SPP path and is the preferred protocol in auto mode.
