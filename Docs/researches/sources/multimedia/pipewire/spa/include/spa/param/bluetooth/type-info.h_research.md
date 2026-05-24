# Research: sources/multimedia/pipewire/spa/include/spa/param/bluetooth/type-info.h

Source group: `group-025558-f3cf2b7f886a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/include/spa/param/bluetooth/audio.h`

- **Purpose**: Defines the canonical Bluetooth audio codec enum IDs for SPA parameters.
- **Important symbols/configuration**:
  - `enum spa_bluetooth_audio_codec` is grouped by profile/family:
    - A2DP codecs start at `SPA_BLUETOOTH_AUDIO_CODEC_START` and auto-increment.
    - HFP codecs are explicitly offset to `0x100` (`CVSD`, `MSBC`, `LC3_SWB`, `LC3_A127`).
    - BAP starts at `0x200` (`LC3`).
    - ASHA starts at `0x300` (`G722`).
  - `extern "C"` and include guards ensure C/C++ compatibility and safe multiple inclusion.
- **Dependencies**: None besides standard C/C++ preprocessing; this is a base definition header.
- **Integration role**: Provides stable integer codec IDs used by other SPA/PipeWire layers (type info, params, negotiation code).
- **Risks**:
  - Enum value stability is ABI/API sensitive; changing existing numeric values would break compatibility.
  - New codecs must be placed carefully to avoid value collisions across profile ranges.
- **Study notes**:
  - The explicit range partitioning (`0x100`, `0x200`, `0x300`) is a key design signal: codec ID namespace is intentionally segmented by Bluetooth use case.

## `sources/multimedia/pipewire/spa/include/spa/param/bluetooth/type-info.h`

- **Purpose**: Maps Bluetooth codec enum values to SPA type-info metadata and string names.
- **Important symbols/configuration**:
  - `SPA_TYPE_INFO_BluetoothAudioCodec` and `SPA_TYPE_INFO_BLUETOOTH_AUDIO_CODEC_BASE` define the enum type namespace string.
  - `spa_type_bluetooth_audio_codec[]` maps each `SPA_BLUETOOTH_AUDIO_CODEC_*` constant to:
    - `SPA_TYPE_Int`
    - a stable symbolic name like `"…:sbc"`, `"…:aptx_hd"`, `"…:lc3"`.
  - Array terminator sentinel: `{ 0, 0, NULL, NULL }`.
- **Dependencies**:
  - Includes [`audio.h`](/home/sansha/Github/learn_archlinux/sources/multimedia/pipewire/spa/include/spa/param/bluetooth/audio.h).
  - Also relies on SPA core type system definitions (`struct spa_type_info`, `SPA_TYPE_Int`, `SPA_TYPE_INFO_ENUM_BASE`) from other headers.
- **Integration role**: Bridges numeric codec IDs to introspection/serialization-friendly names used by SPA param/type utilities.
- **Risks**:
  - Must stay synchronized with `audio.h`; missing or mismatched entries can cause unresolved/incorrect type-name lookups.
  - String key changes can break config/interoperability where symbolic names are expected.
- **Study notes**:
  - This file is declarative metadata; behavior depends on generic SPA type-info consumers elsewhere.
  - The one-to-one mapping pattern suggests updates should be made in lockstep with enum additions.

