# Research: `sources/base-system/bluez/tools/parser/rfcomm.c`

## Purpose
Parses RFCOMM frames, decodes multiplexer control channel (MCC) commands, tracks DLCI/channel metadata, and dispatches RFCOMM data channels to higher protocols (OBEX/PPP/SAP) based on SDP-derived mappings.

## Important Symbols / Config
- `GET_DLCI(addr)`: computes DLCI from address bitfields.
- `rfcomm_dump(...)`: top-level parser handling short vs long RFCOMM headers, control type dispatch.
- `uih_frame(...)`: handles UIH frames; control channel routes to `mcc_frame`, data channel routes by `get_proto(...)`.
- MCC handlers: `mcc_test`, `mcc_fcon`, `mcc_fcoff`, `mcc_msc`, `mcc_rpn`, `mcc_rls`, `mcc_pn`, `mcc_nsc`.
- Protocol routing constants from SDP UUIDs (`SDP_UUID_OBEX`, `SDP_UUID_LAN_ACCESS_PPP`, `SDP_UUID_SIM_ACCESS`).

## Dependencies
- Internal: `parser.h`, `rfcomm.h`, `sdp.h`.
- Uses parser-managed state tables: protocol mappings and per-DLCI frame lifecycle (`del_frame` on `DISC`).

## Integration Role
- Sits between L2CAP RFCOMM payload and application protocols in the decode chain.
- Responsible for invoking `obex_dump`, `ppp_dump`, or `sap_dump` when channel mapping is known.

## Risks / Edge Cases
- Multiple handlers rely on packed struct reinterpretation and strict layout assumptions; malformed frames can mislead decoding.
- Comments indicate assumptions about optional fields (`break_signals`, RPN content length).
- Limited defensive checks before deep field access in some MCC paths.
- Unknown protocol channel data may be dropped depending on filter settings.

## Study Notes
- PF bit in UIH data frames is used for credit-based flow control display.
- RFCOMM control decoding is concise but pragmatic: robust enough for diagnostics, not strict validation.
