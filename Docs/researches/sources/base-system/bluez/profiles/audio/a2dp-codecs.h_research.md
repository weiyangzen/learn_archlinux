# Research: sources/base-system/bluez/profiles/audio/a2dp-codecs.h

## Purpose
Defines A2DP codec constants, bit masks, vendor identifiers, helper macros, and packed codec capability payload structs used by BlueZ audio profile code when parsing/building AVDTP media codec capabilities.

## Important symbols and config
- Core codec IDs: `A2DP_CODEC_SBC`, `A2DP_CODEC_MPEG12`, `A2DP_CODEC_MPEG24`, `A2DP_CODEC_ATRAC`, `A2DP_CODEC_VENDOR`.
- SBC capability masks and defaults: sampling/channel/block/subband/allocation bitfields, min/max bitpool, and “MQ/HQ” bitpool presets.
- MPEG and AAC masks/macros: channel/layer/frequency/bitrate index constants; helpers like `MPEG_GET_BITRATE`, `AAC_GET_BITRATE`, `AAC_SET_FREQUENCY`.
- Vendor codec IDs and capability flags:
  - aptX (`APTX_VENDOR_ID`, `APTX_CODEC_ID`), FastStream, aptX LL, aptX HD, LDAC, Opus (Google variant).
- Vendor header structure and conversion macros:
  - `a2dp_vendor_codec_t`, `A2DP_GET_VENDOR_ID`, `A2DP_GET_CODEC_ID`, `A2DP_SET_VENDOR_ID_CODEC_ID`.
- Endianness-sensitive bitfield structs (`#if __BYTE_ORDER ...`):
  - `a2dp_sbc_t`, `a2dp_mpeg_t`, `a2dp_aac_t`, `a2dp_aptx_t`, `a2dp_faststream_t`, `a2dp_aptx_ll_t`.
- Additional packed structs: `a2dp_aptx_ll_new_caps_t`, `a2dp_aptx_hd_t`, `a2dp_ldac_t`, `a2dp_opus_g_t`.

## Dependencies
- Standard headers: `<endian.h>`, `<stdint.h>`.
- Consumed by BlueZ A2DP logic (`a2dp.c`, endpoint implementations/media plugins) to interpret opaque codec capability blobs.

## Integration role
Acts as a protocol description layer between AVDTP service capabilities and concrete codec interpretation. It centralizes binary layout and constants so capability negotiation in higher-level A2DP code stays codec-agnostic.

## Risks and edge cases
- Heavy reliance on compiler bitfield packing + endian conditionals; portability bugs can appear on non-standard toolchains/architectures.
- Fixed-size assumptions in callers (e.g., capability length checks) must match these structs exactly; mismatch can cause malformed negotiation.
- Vendor codec macro use requires strict byte-order handling; wrong conversion breaks remote matching.

## Study notes
- For debugging negotiation failures, inspect the caller’s capability length checks first, then verify vendor ID/codec ID extraction with `A2DP_GET_*` macros.
- `A2DP_SET_VENDOR_ID_CODEC_ID` is useful when crafting synthetic capabilities in tests.
