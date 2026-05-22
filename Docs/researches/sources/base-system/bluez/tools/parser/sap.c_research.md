# Research: `sources/base-system/bluez/tools/parser/sap.c`

## Purpose
Decodes Bluetooth SIM Access Profile (SAP) messages and their parameter TLVs, including status/result/transport interpretation and parameter padding handling.

## Important Symbols / Config
- SAP message IDs (`SAP_CONNECT_REQ` ... `SAP_SET_TRANSPORT_PROTOCOL_RESP`).
- Parameter IDs (`SAP_PARAM_ID_*`) and semantic mapping helpers (`msg2str`, `param2str`, etc.).
- `PADDING4(x)`: aligns parameter values to 4-byte boundaries per protocol requirement.
- `parse_parameters(...)`: iterates parameter blocks and decodes known value types.
- `sap_dump(...)`: entrypoint; reads SAP header (`msg`, `params`, reserved) then parses parameters.

## Dependencies
- Internal parser helpers from `parser.h` for frame reads, indentation, and raw dumps.

## Integration Role
- Invoked from RFCOMM data channel when SDP mapping indicates SAP service UUID.
- Provides human-readable decode for telephony/SIM control exchanges.

## Risks / Edge Cases
- Loop assumes minimum trailing bytes (`frm->len > 3`); malformed lengths can desynchronize cursor.
- Unknown parameters are dumped raw, then cursor advanced by declared length, trusting sender correctness.
- `CARD_READER_STATUS` is interpreted through `result2str`; protocol variants may need richer decoding.

## Study Notes
- Parser treats APDU/ATR blobs as opaque by default and emits raw hex for payload inspection.
- Padding skip logic is explicit and important for correct TLV chaining.
