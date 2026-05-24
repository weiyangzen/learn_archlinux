# Research: sources/multimedia/sof/src/include/module/ipc4/base-config.h

Source group: `group-025863-29bf2c634803`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/include/module/ipc4/base-config.h`

**Purpose**
Defines IPC4 base audio/module configuration ABI types shared with Intel IOT middleware/host IPC code. This is a wire-format header: enums, packed structs, bitfields, and size macros for module instance config, pin formats, and generic module params.

**Important symbols / configuration**
- `enum ipc4_sampling_frequency`, `ipc4_bit_depth`, `ipc4_channel_config`, `ipc4_sample_type`, `ipc4_stream_type`: canonical numeric values used on IPC boundaries.
- `struct ipc4_audio_format`: core stream format descriptor (`sampling_frequency`, `depth`, `ch_map`, `ch_cfg`, interleaving, channel count, valid bits, sample type).
- `struct ipc4_base_module_cfg`: base per-module runtime sizing (`cpc`, `ibs`, `obs`, `is_pages`) plus `audio_fmt`.
- `struct ipc4_input_pin_format` / `ipc4_output_pin_format`: per-pin frame size + format.
- `struct ipc4_base_module_cfg_ext`: variable-length pin-format payload (`pin_formats[]`) with `nb_input_pins`/`nb_output_pins` (max 8 each in comments).
- `ipc4_calc_base_module_cfg_ext_size(in_pins, out_pins)`: helper for serialized payload sizing.
- `enum ipc4_base_module_params`: common 16-bit param IDs (`IPC4_MOD_INST_PROPS=0xFE`, `IPC4_MOD_INST_ENABLE=0x3000`).
- `struct ipc4_module_instance_props`: large response layout for module instance properties, including queue/pin info.
- `union ipc4_cfg_param_id_data`: compact 32-bit transport for short config (`data16` + 14-bit `id`).

**Dependencies**
- Only standard include: `<stdint.h>`.
- Relies on compiler support for `__attribute__((packed, aligned(4)))` and C bitfields.
- ABI compatibility dependence on external host/middleware definitions (explicitly “copied as-is”).

**Integration role**
- Acts as a foundational IPC4 contract header likely included by both DSP firmware modules and IPC handling code.
- Enables consistent serialization/deserialization of module configs and runtime property queries across host/firmware boundary.

**Risks / gotchas**
- Header itself warns ABI is non-portable due to bitfields; layout/endian/compiler differences are a risk.
- `packed` + `aligned(4)` combinations can still be compiler-sensitive; strict ABI tests are needed.
- Flexible array `pin_formats[]` is untyped bytes; parsing must strictly follow documented input-then-output pin struct order and `pin_index` semantics.
- Comment/enum mismatch risk: legacy naming/values (e.g., duplicate surround index aliases) may confuse consumers if assumptions are implicit.

**Study notes**
- Treat this file as ABI spec, not style reference.
- Validate structure sizes/offsets in tooling/tests when changing compilers/targets.
- Cross-check all enum numeric values against host driver expectations before extending stream types or channel configs.


