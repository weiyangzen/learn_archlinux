# Research: `sources/base-system/bluez/tools/parser/ppp.c`

## Purpose
Detects and parses PPP-over-RFCOMM payloads, optionally emits `pppdump`-compatible records, performs SLIP-style unescaping, and decodes PPP HDLC framing metadata.

## Important Symbols / Config
- `ppp_traffic` static flag: once magic patterns are detected, parser treats stream as PPP.
- Magic signatures: `ppp_magic1/2/3` used by `check_for_ppp_traffic(...)`.
- `ppp_dump(...)`: main entry; writes optional external dump stream then scans/reassembles frame boundaries (`0x7e`).
- `unslip_frame(...)`: de-escapes `0x7d` escaped payload bytes and delegates to `hdlc_dump(...)`.
- `hdlc_dump(...)`: prints HDLC header/FCS/protocol then raw payload.

## Dependencies
- Internal parser runtime: `parser.h`, frame reassembly (`add_frame`), dump helpers.
- OS I/O: `write`, `fileno`, `htons/htonl` style conversions.

## Integration Role
- Invoked from RFCOMM decoder for LAN Access / Dial-Up Networking SDP UUID mappings.
- Bridges Bluetooth trace data to traditional PPP tooling via `pppdump_fd` side-channel.

## Risks / Edge Cases
- Parser depends on heuristic magic-pattern detection; nonstandard starts may be emitted as raw until detection.
- `unslip_frame` allocates temporary buffers per frame; high-rate traces may incur allocation overhead.
- Payload and framing validation are minimal (FCS printed, not verified).
- Local macros `PPP_U8/U16/U32` are defined but unused, indicating stale code paths.

## Study Notes
- Handles fragmented streams by buffering with `add_frame` before delimiter-based slicing.
- Direction text (`DCE`/`DTE`) is inferred from `frm->in`.
