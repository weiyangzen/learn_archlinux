# Research: sources/multimedia/sof/tools/rimage/src/include/rimage/cavs/cavs_ext_manifest.h

Source group: `group-026162-1fcdc82dcb42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/tools/rimage/src/include/rimage/cavs/cavs_ext_manifest.h`

### Purpose
Defines the binary layout and capability bitfields for a cAVS “extended manifest” used by `rimage` tooling. It models manifest header + per-module configuration entries, including scheduling and pin/audio format capabilities.

### Important symbols and configuration
- `EXTENDED_MANIFEST_MAGIC_HEADER_ID` (`0x31454124`), version macros:
  - `EXTENDED_MANIFEST_VERSION_MAJOR`
  - `EXTENDED_MANIFEST_VERSION_MINOR`
- `FW_MAX_EXT_MODULE_NUM` (`48`): upper bound for extended module entries.
- Core packed types:
  - `struct fw_ext_man_cavs_header`: global extended manifest metadata (`id`, byte `len`, version, module count).
  - `struct fw_ext_mod_config_header`: per-module metadata (GUID, module version tuple, `module_type`, init settings size, counts for scheduling/pins).
  - `struct mod_scheduling_caps`: frame length + supported scheduling multiples.
  - `struct fw_pin_description`: pin direction/stream/audio constraints.
- Capability bitmasks via unions/bitfields:
  - `mod_multiples`, `mod_pin_caps`, `mod_sample_rates`, `mod_sample_sizes`, `mod_sample_containers`, `mod_channel_config`.
- Enums defining classification:
  - `mod_pin_direction`, `mod_stream_type`, `mod_type`.
- `struct uuid_t` for UUID/GUID-like identifier representation.

### Dependencies
- Relies on fixed-width integer types (`uint{8,16,32}_t`), so requires standard integer headers in includer chain.
- No direct function dependencies; this is a pure ABI/format definition header.
- Uses `__attribute__((packed))` heavily to enforce byte-exact layout.

### Integration role
- Serves as a contract between manifest producer/packer (`rimage`) and consumer/firmware parser for cAVS extended manifest sections.
- Enables module capability advertisement (rates/channels/formats/scheduling) in a compact serialized form.
- Likely included by code that serializes/deserializes firmware image metadata.

### Risks / sharp edges
- Bitfield layout is compiler/ABI sensitive; packed bitfield ordering can vary across toolchains/endianness assumptions.
- `enum` underlying size is implementation-defined in C; embedding enums in packed structs may risk ABI mismatch if not compiler-constrained.
- Comment typo/metadata mismatch risk (`ext_module_config_length` comment says size of header only).
- No explicit static asserts for struct sizes/offsets in this file.
- Sample rate names include uncommon values (`18900`, `37800`) that may need validation against spec intent.

### Study notes
- Verify where this header is consumed and whether size/offset checks exist (`static_assert`/runtime validation).
- Trace manifest writer/reader paths for endian handling and enum serialization assumptions.
- Confirm cAVS spec mapping for each channel/rate bit and module type enum values to avoid semantic drift.


