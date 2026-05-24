# Research: sources/multimedia/sof/tools/topology/topology2/include/dais/hw_config_simple.conf

Source group: `group-026218-b356b1d3bf9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology2/include/dais/alh.conf`
- **Purpose:** Defines `Class.Dai."ALH"` for ALH DAI topology objects (instance-scoped DAI endpoint with HW-config linkage).
- **Important symbols/config:** `instance` uniqueness, `dai_index` (`token_ref "dai.word"`), `direction` enum (`playback|capture|duplex`), `dai_type` (`"ALH"`), `rate/channels`, backend link `id`, `default_hw_config_id`.
- **Dependencies:** Relies on token namespaces (`dai.word`, `dai.string`, `alh.word`, `sof_dai_tokens.string`) and alsatplg class/attribute machinery.
- **Integration role:** Supplies ALH DAI metadata consumed by topology generation and backend DAI link matching to machine driver IDs.
- **Risks:** `default_hw_config_id` is defined twice; mandatory list uses `format` and `ch` while `format` is not defined here and channel field is `channels` (possible schema mismatch unless inherited/aliased elsewhere).
- **Study notes:** Verify inherited/common DAI attributes and token maps to confirm whether `format`/`ch` are expected aliases.

### `sources/multimedia/sof/tools/topology/topology2/include/dais/dmic.conf`
- **Purpose:** Defines `Class.Dai."DMIC"` for Intel digital microphone capture DAI.
- **Important symbols/config:** Mandatory `num_pdm_active`, `dai_index`; immutable `dai_type` + `direction`; defaults (`direction "capture"`, `sample_rate 48000`, `fifo_word_length 32`, clock/duty defaults, `driver_version 1`).
- **Dependencies:** Uses `intel_dmic.word` tokens; designed to pair with `hw_config` and `pdm_config` objects.
- **Integration role:** Encodes firmware-side DMIC interface parameters and platform clock/PDM topology binding.
- **Risks:** Mixed attribute declaration styles (quoted vs unquoted names) are likely accepted but reduce consistency/readability.
- **Study notes:** Cross-check with DMIC PDM config class to ensure controller IDs and active-PDM count are coherent.

### `sources/multimedia/sof/tools/topology/topology2/include/dais/hda.conf`
- **Purpose:** Defines `Class.Dai."HDA"` for HDA playback/capture DAI endpoints.
- **Important symbols/config:** Mandatory `id`, `dai_index`; `direction` enum; defaults `rate 48000`, `ch 2`, `default_hw_config_id 0`, fixed `dai_type "HDA"`.
- **Dependencies:** Generic DAI class system + machine-driver link ID matching.
- **Integration role:** Maps SOF HDA DAIs to backend link IDs for codec/display audio paths.
- **Risks:** `!immutable` lists `type` but class defines `dai_type`; usage comments mention `stream_name` that is not defined in this class (possible external/inherited field).
- **Study notes:** Confirm whether `stream_name` and `type` are handled by shared/base DAI definitions.

### `sources/multimedia/sof/tools/topology/topology2/include/dais/hw_config_simple.conf`
- **Purpose:** Minimal `Class.Base."hw_config"` for DAIs needing only ID + name hardware config records.
- **Important symbols/config:** Constructor key `id`; mandatory `name`; unique `instance`.
- **Dependencies:** Used by HDA/SDW/DMIC-style DAI objects referenced via `default_hw_config_id`.
- **Integration role:** Provides small HW-config objects referenced by DAI classes during topology assembly.
- **Risks:** No defaults; correctness depends on callers always supplying consistent `name`/`id`.
- **Study notes:** Compare against non-simple HW config variants for SSP/SAI feature fields (mclk/bclk/tdm).

### `sources/multimedia/sof/tools/topology/topology2/include/dais/mic_config.conf`
- **Purpose:** Defines `Class.Base."vendor_mic_config"` for NHLT-style per-mic vendor metadata (location, geometry, angle, bands).
- **Important symbols/config:** Constructor `mic_id`; large mandatory set including type/location/offsets/bands/angles; `mic_type` and `location` enums documented in comments.
- **Dependencies:** Consumed by NHLT/mic-array description flows; no explicit token refs here.
- **Integration role:** Supplies static microphone physical/acoustic descriptors likely embedded into firmware/topology metadata.
- **Risks:** `DefineAttribute."frequency_low_band"` appears twice; `frequency_high_band` is mandatory but not defined (clear inconsistency).
- **Study notes:** This file likely needs correction before relying on strict schema validation.

### `sources/multimedia/sof/tools/topology/topology2/include/dais/mic_extension.conf`
- **Purpose:** Defines `Class.Base."mic_extension"` for extra mic characteristics.
- **Important symbols/config:** Constructor `id`; mandatory `snr` and `sensitivity`, both documented as 16.16 fixed-point.
- **Dependencies:** Expected companion to mic config/NHLT-related structures.
- **Integration role:** Adds quantitative mic quality/calibration-like metadata beyond base geometry fields.
- **Risks:** No ranges/constraints declared for fixed-point values.
- **Study notes:** Validate expected numeric scaling and signedness in consumer code.

### `sources/multimedia/sof/tools/topology/topology2/include/dais/pdm_config.conf`
- **Purpose:** Defines `Class.Base."pdm_config"` for DMIC PDM controller lane/polarity/clock-edge settings.
- **Important symbols/config:** Constructor `ctrl_id` (`intel_dmic_pdm.short`); mandatory enable/polarity/edge/skew fields; defaults enable both mics with zero polarity/edge/skew.
- **Dependencies:** Token namespace `intel_dmic_pdm.short`; used by DMIC DAI objects.
- **Integration role:** Binds logical DMIC capture to low-level PDM controller behavior.
- **Risks:** Mandatory fields also have defaults; behavior depends on parser order (default fill vs mandatory validation).
- **Study notes:** Confirm whether omitted mandatory fields pass due to defaults in this topology compiler path.

### `sources/multimedia/sof/tools/topology/topology2/include/dais/sai.conf`
- **Purpose:** Defines `Class.Dai."SAI"` for SAI DAI endpoints (NXP-style clocking via `mclk_id` token).
- **Important symbols/config:** Mandatory `id`, `sample_bits`, `dai_index`; direction enum; fixed `dai_type "SAI"`; defaults `mclk_id 0`, `default_hw_config_id 0`.
- **Dependencies:** `dai.word`, `dai.string`, `nxp_sai.short` token refs + shared DAI infrastructure.
- **Integration role:** Represents backend SAI links and clock-source selection for topology-generated pipelines.
- **Risks:** `sample_bits` is mandatory but not defined in this class body (likely inherited or missing declaration).
- **Study notes:** Check common DAI include(s) for shared `sample_bits` definition and HW-config class used by SAI.

### `sources/multimedia/sof/tools/topology/topology2/include/dais/ssp.conf`
- **Purpose:** Defines `Class.Dai."SSP"` for Intel SSP DAIs with richer transport options.
- **Important symbols/config:** Mandatory `id`, `sample_bits`, `dai_index`; optional `bclk_delay`, `mclk_id`, `io_clk`, `version`; `quirks` maps `"lbm_mode"` to tuple value `64`; `tdm_padding_per_slot` string bool.
- **Dependencies:** Token namespaces `intel_ssp.word/short/bool`, generic `dai.*`, and macro constants (`$SSP_BLOB_VERSION_*`, `$SSP_BLOB_VERSION`) from top-level topology.
- **Integration role:** Central SSP interface schema for machine-link mapping and SSP blob versioning.
- **Risks:** Defaults include `clks_control` and `frame_pulse_width` though no corresponding `DefineAttribute` appears here; macro dependency can break parsing if `$SSP_BLOB_VERSION` is unset.
- **Study notes:** Inspect shared includes/macros to confirm undeclared-default fields and blob version contract.

