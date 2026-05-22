# Research: `sources/base-system/bluez/monitor/ll.c`

## Purpose
Decodes BLE Link Layer packets and LL Control PDUs from simulated/air captures: advertising/data packet headers, CRC validation, and detailed LLCP opcode-specific field rendering.

## Important symbols/config
- Per-access-address CRC context:
  - `struct channel_data channel_list[MAX_CHANNEL]`
  - `set_crc_init(...)` and `get_crc_init(...)`.
- Primary entry points:
  - `ll_packet(uint16_t frequency, const void *data, uint8_t size, bool padded)`
  - `llcp_packet(const void *data, uint8_t size, bool padded)`
- Decode tables:
  - `llcp_table[]` maps LLCP opcode -> name/parser/size policy.
- Notable handlers:
  - advertising connect request parser captures `access_addr` + `crc_init`.
  - feature/version/PHY/CIS/periodic-sync/clock-accuracy decoders.

## Dependencies
- `crc.h` (`crc24_calculate`, `crc24_bit_reverse`), `bt.h` LL structure definitions.
- Display/packet helper APIs for address, features, errors, bitfields.

## Integration role
Used by monitor simulator path (`packet_simulator`) and LL/airtrace decode flows to turn raw LE PHY frames into human-readable protocol details.

## Risks
- State map has fixed depth (`MAX_CHANNEL=16`), potentially dropping old access addresses in noisy/multi-session captures.
- LLCP table has suspicious opcode mapping overlap at tail (`BT_LL_CIS_RSP` also labeled `LL_FEATURE_EXT_RSP`), worth verification against spec/constants.
- Unknown `crc_init` produces warning and limits confidence in checksum validation.

## Study notes
- Decode path is strict on header sizes and CRC; malformed captures are explicitly flagged.
- `padded` flag affects fixed-size enforcement for LLCP payload checks.

