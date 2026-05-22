# Research: `sources/base-system/bluez/src/shared/bap-debug.c`

## Purpose
Implements LE Audio BAP LTV debug decoders for capabilities, codec configuration, and metadata. Converts raw LTV blobs into readable text via shared util debug callbacks.

## Important Symbols / Configuration
- Decoder entry points:
  - `bt_bap_debug_caps`
  - `bt_bap_debug_config`
  - `bt_bap_debug_metadata`
- Uses static LTV tables (`util_ltv_debugger`) mapping type IDs to parsers.
- Includes bitfield mapping tables for:
  - PAC sampling frequencies
  - frame duration
  - channel counts
  - channel locations
  - audio context values
- Parsing helpers rely on `util_iov_pull_*` and print trailing unknown bytes via hexdump.

## Dependencies
- Shared utility layer (`util_debug`, `util_debug_ltv`, `util_debug_bit`, iov pull helpers).
- Public prototypes from `bap-debug.h`.

## Integration Role
- Used by shared BAP implementation, audio profile media code, monitor packet decoding, and client tooling for human-readable diagnostics.

## Risks / Observations
- `ase_debug_program_info` prints `%*s` using non-null-terminated payload; width is minimum field width, not max length, so this can over-read memory until accidental NUL.
- Some debug strings include embedded newline suffixes while most do not, causing inconsistent formatting.

## Study Notes
- Decoder design is table-driven, easy to extend with new LTV tags.
- Unknown bit masks are surfaced explicitly, which helps detect spec/version mismatches.
