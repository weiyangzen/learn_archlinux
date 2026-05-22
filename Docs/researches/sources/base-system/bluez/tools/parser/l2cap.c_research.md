# Research: sources/base-system/bluez/tools/parser/l2cap.c

## Purpose
`l2cap.c` parses/reassembles L2CAP traffic, tracks channel state (CID/PSM/mode), decodes signaling commands, and dispatches upper-layer protocols.

## Important symbols and config
- Reassembly/state tables:
- `handle_table` for ACL-fragment reassembly by connection handle.
- `cid_table[2][CID_TABLE_SIZE]` (`SCID`/`DCID`) storing `(handle,cid,psm,num,mode,ext_ctrl)`.
- State helpers: `add_cid`, `del_cid`, `get_psm`, `set_mode`, `set_ext_ctrl`, etc.
- Signaling decoders: `conn_req/rsp`, `conf_req/rsp`, `disconn_*`, `info_*`, `create/move*`.
- Control-field decoders: `l2cap_ctrl_parse`, `l2cap_ctrl_ext_parse` for ERTM/streaming framing.
- Main functions: `l2cap_parse`, `l2cap_dump`, `l2cap_clear`.

## Dependencies
- `parser.h`, `sdp.h`, `l2cap.h`, `bluetooth/hci.h`.
- Dispatch targets include `att_dump`, `smp_dump`, `sdp_dump`, `rfcomm_dump`, `bnep_dump`, `hidp_dump`, `avctp_dump`, `avdtp_dump`, `cmtp_dump`, `hcrp_dump`, `obex_dump`.
- Uses SDP UUID resolution (`get_proto`) for dynamic protocol mapping.

## Integration role
Central multiplexer between HCI ACL payloads and almost every higher protocol parser. Also owns critical per-channel negotiation state used for later data-frame interpretation.

## Risks
- Global mutable tables with fixed capacities (`HANDLE_TABLE_SIZE=10`, `CID_TABLE_SIZE=32`) can overflow silently under heavy trace multiplexing.
- Manual pointer/length arithmetic is extensive; malformed packets can cascade parsing errors.
- Reassembly assumes orderly fragment arrival semantics.

## Study notes
- CID `0x0001` signaling path is command-driven; CID `0x0004`/PSM `0x1f` map to ATT, CID `0x0006` to SMP.
- L2CAP mode/ext-control negotiated in config options directly affects later control-field decode of data frames.
