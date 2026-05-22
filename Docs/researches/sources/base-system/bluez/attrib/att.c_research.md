# Research: sources/base-system/bluez/attrib/att.c

## Purpose
Implements ATT protocol marshalling/unmarshalling: error-string mapping, data list allocation, and full request/response PDU encode/decode routines.

## Important symbols/config
- Helpers:
  - `put_uuid_le`, `get_uuid`: UUID endian conversion between BlueZ UUID structs and ATT wire format.
  - `att_data_list_alloc/free`: allocate/free row-based decoded attribute payloads.
  - `att_ecode2str`: maps ATT/application error codes to human-readable strings.
- Core encode/decode coverage:
  - service/group discovery (`read_by_grp`, `find_by_type`, `find_info`)
  - characteristic reads (`read`, `read_blob`, `read_by_type`)
  - writes (`write_cmd`, `write_req`, `prep_write`, `exec_write`, signed writes)
  - server events (`notification`, `indication`, `confirmation`)
  - MTU exchange (`enc/dec_mtu_req/resp`)
- Defensive checks are common: opcode checks, minimum lengths, list divisibility checks.

## Dependencies
- GLib allocators, BlueZ UUID conversion helpers, and shared utility endian helpers (`get_le16`, `put_le16`, `bswap_128`).
- Signed writes depend on `bt_crypto_sign_att` from shared crypto.

## Integration role
Protocol engine used by both client wrappers (`gattrib.c`) and higher-level GATT procedures (`gatt.c`, CLI tools). It is the central wire-format implementation for legacy BlueZ attrib stack.

## Risks
- `dec_prep_write_resp` checks `ATT_OP_PREP_WRITE_REQ` instead of `ATT_OP_PREP_WRITE_RESP` (likely opcode validation bug).
- Several encode functions do not fully enforce `len` bounds before writes; safety relies on caller MTU/buffer correctness.
- Some decode paths accept partially constrained lengths (caller must still validate semantic expectations).

## Study notes
This file is the best place to audit protocol correctness. Any ATT interoperability bug often traces to length/opcode validation logic here.
