# Research: sources/base-system/bluez/lib/bluetooth/sdp.h

## Purpose
Defines core SDP protocol constants, UUID/service class identifiers, attribute IDs, PDU IDs/errors, and primary data structures (`uuid_t`, `sdp_record_t`, `sdp_data_t`).

## Important Symbols and Config
- Transport/config constants: `SDP_UNIX_PATH`, response timeout, request/response buffer sizes, `SDP_PSM`.
- Protocol/service identifiers: numerous `*_UUID` and `*_SVCLASS_ID` macros.
- Attribute IDs: generic and profile-specific ranges including language base and user-visible strings.
- Data type descriptors: `SDP_UINT*`, `SDP_UUID*`, `SDP_TEXT_STR*`, `SDP_SEQ*`, `SDP_ALT*`.
- PDU IDs and service-registration extensions: `SDP_SVC_*`, `SDP_ERROR_RSP`.
- Error codes: `SDP_INVALID_*`.
- Core structs: `sdp_pdu_hdr_t`, `uuid_t`, `sdp_list_t`, `sdp_lang_attr_t`, `sdp_profile_desc_t`, `sdp_buf_t`, `sdp_record_t`, `sdp_data_t`.
- Type-check helpers: `SDP_IS_UUID`, `SDP_IS_SEQ`, `SDP_IS_ALT`, `SDP_IS_TEXT_STR`.

## Dependencies
- Includes BlueZ base type definitions (`uint128_t`, `bdaddr_t`) through `bluetooth/bluetooth.h`.

## Integration Role
- Shared contract header for all SDP encode/decode and service record APIs.
- Used by both the implementation (`sdp.c`) and external callers through `sdp_lib.h`.

## Risks
- Large macro namespace with overlapping numeric values by profile context can confuse non-specialist callers.
- Packed protocol semantics and descriptor constants must stay aligned with parser/generator logic.

## Study Notes
- Best treated as SDP vocabulary + data model schema, not behavior.
- Attribute macro aliases show intentional reuse across profile domains.
