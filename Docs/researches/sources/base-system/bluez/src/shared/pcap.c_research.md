# Research: sources/base-system/bluez/src/shared/pcap.c

## Purpose
Minimal PCAP reader utility for BlueZ capture playback/analysis paths, including PPI parsing support.

## Important symbols/config
- File/global headers: `pcap_hdr`, `pcap_pkt`, `pcap_ppi`.
- API: `pcap_open/ref/unref`, `pcap_get_type`, `pcap_get_snaplen`, `pcap_read`, `pcap_read_ppi`.
- Validates classic PCAP magic/version (2.4).

## Dependencies
- File I/O (`open`, `read`, `close`), endian helpers from `util.h`.

## Integration role
Shared helper for packet trace tooling in BlueZ (offline parsing).

## Risks
- No byte-order swapping for alternate-endian pcaps; only native magic accepted.
- `pcap_read_ppi` assumes record has at least PPI header and can underflow in malformed-length edge cases if upstream length checks are bypassed.

## Study notes
- Uses intrusive refcounting for shared parser ownership.
