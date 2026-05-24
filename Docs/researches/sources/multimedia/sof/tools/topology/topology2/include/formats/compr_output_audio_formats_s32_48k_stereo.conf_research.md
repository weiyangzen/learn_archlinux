# Research: sources/multimedia/sof/tools/topology/topology2/include/formats/compr_output_audio_formats_s32_48k_stereo.conf

Source group: `group-026219-aa7736eba39b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology2/include/formats/compr_input_audio_formats.conf`
- **Purpose:** Reusable compressed-pipeline input format set for components like host-copier, decoder, module-copier.
- **Key config/symbols:** `num_input_audio_formats 40`; `CombineArrays.Object.Base.input_audio_format`; rates `{8000, 44100, 48000, 96000, 192000}`; bit-depth variants `8/16/32` with valid depths `8/16/24/32`; mono-specific entries use `$CHANNEL_MAP_MONO`, `$CHANNEL_CONFIG_MONO`; 8-bit explicitly uses `$SAMPLE_TYPE_UNSIGNED_INTEGER`.
- **Dependencies:** Topology2 config DSL (`CombineArrays`, `Object.Base`) and macro definitions for sample type/channel mapping.
- **Integration role:** Acts as a capability declaration include for compressed input pins; likely pulled into multiple pipeline templates.
- **Risks:** `num_input_audio_formats` must match expanded combinations (here effectively `8 entries × 5 rates = 40`); mixed “mono-fixed” vs generic entries can unintentionally widen channel acceptance.
- **Study notes:** Distinguish this as broad/multi-format include vs specialized single-format includes below.

### `sources/multimedia/sof/tools/topology/topology2/include/formats/compr_input_audio_formats_s32_48k.conf`
- **Purpose:** Narrow input format include (comment says micsel use-case), S32-only profile.
- **Key config/symbols:** `num_input_audio_formats 10`; two input format objects, both `in_bit_depth 32`, `in_valid_bit_depth 32`; rates list still includes 5 rates (not only 48k despite filename).
- **Dependencies:** Same topology macros/DSL; mono macros in first object.
- **Integration role:** Restricts component input to 32-bit samples while still permitting multiple sample rates.
- **Risks:** Filename suggests “48k” but config allows `{8k, 44.1k, 48k, 96k, 192k}`; potential confusion during maintenance.
- **Study notes:** Expansion appears `2 × 5 = 10`, matching declared count.

### `sources/multimedia/sof/tools/topology/topology2/include/formats/compr_input_output_formats_src_s32_to_48k.conf`
- **Purpose:** SRC-specific format contract: broad S32 input-rate support, fixed 48k output.
- **Key config/symbols:** `num_input_audio_formats 28` over 14 input rates (8k through 192k incl. 11.025k, 12k, etc.) with S32 valid32; `num_output_audio_formats 2` fixed `out_rate 48000`, S32 valid32, with mono and stereo outputs.
- **Dependencies:** Same topology DSL/macros, especially mono map/config for first input/output entries.
- **Integration role:** Declares SRC conversion boundary (`many rates -> 48k`) for compressed pipelines.
- **Risks:** Very strict output format (only 48k, only S32) may reject otherwise valid downstream expectations; count mismatch would break manifest assumptions.
- **Study notes:** Clear “normalization” include: this is the only file here defining both input and output in one unit.

### `sources/multimedia/sof/tools/topology/topology2/include/formats/compr_output_audio_formats.conf`
- **Purpose:** Broad reusable compressed output format set (host-copier, decoder).
- **Key config/symbols:** `num_output_audio_formats 40`; `CombineArrays.Object.Base.output_audio_format`; same 5-rate set and depth variants as input counterpart; 8-bit unsigned explicitly marked; mono-mapped plus generic entries.
- **Dependencies:** Topology DSL and shared macros (`$SAMPLE_TYPE_UNSIGNED_INTEGER`, `$CHANNEL_MAP_MONO`, `$CHANNEL_CONFIG_MONO`).
- **Integration role:** Output capability include paired with generalized compressed components.
- **Risks:** Generic entries without explicit channel constraints may over-advertise compatibility; declared count depends on expansion logic (`8 × 5`).
- **Study notes:** Symmetric design with `compr_input_audio_formats.conf` helps keep input/output capability matrices aligned.

### `sources/multimedia/sof/tools/topology/topology2/include/formats/compr_output_audio_formats_s32.conf`
- **Purpose:** Reduced output profile for S32-only components (comment: module-copier).
- **Key config/symbols:** `num_output_audio_formats 10`; S32/valid32 only; five rates; mono-specific + generic object form.
- **Dependencies:** Same DSL/macros; mono mapping in first object.
- **Integration role:** Constrains output negotiation to 32-bit while keeping common rate set.
- **Risks:** If paired with non-S32 consumer, negotiation failure likely; count relies on array expansion (`2 × 5`).
- **Study notes:** Useful midpoint between “fully broad” and “single fixed format” profiles.

### `sources/multimedia/sof/tools/topology/topology2/include/formats/compr_output_audio_formats_s32_48k_stereo.conf`
- **Purpose:** Single fixed output format (comment: micsel single format output).
- **Key config/symbols:** `num_output_audio_formats 1`; exactly `2ch / 48000 / 32-bit / valid32`; uses `Object.Base` (no combinatorial expansion).
- **Dependencies:** Topology object schema only; no channel-map macro fields here.
- **Integration role:** Hard constraint include for components/pipelines that must emit stereo 48k S32 only.
- **Risks:** Maximum interoperability restriction; any consumer expecting mono or non-48k will fail negotiation.
- **Study notes:** Contrasts with `CombineArrays`-based files: this one is explicit, deterministic, and least ambiguous.

