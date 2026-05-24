# Research: sources/multimedia/sof/tools/topology/topology2/platform/intel/google-rtc-aec-reference.conf

Source group: `group-026222-f95b2cac8444`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/bt-default.conf`
- **Purpose:** Default variable block for Bluetooth SSP topology wiring.
- **Key symbols/config:** `BT_ID/BT_INDEX`, `BT_NAME`, `BT_MCLK`, playback/capture pipeline IDs, PCM metadata (`BT_PCM_ID`, caps names), `BT_LOOPBACK_MODE`.
- **Dependencies & integration:** Consumed by `bt-generic.conf` and SSP config includes to instantiate BT DAI + FE/BE routes.
- **Risks & study notes:** ID/index mismatch with machine driver or firmware DAI index is a common bring-up failure; `BT_LOOPBACK_MODE` changes included SSP clock-role config.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/bt-generic.conf`
- **Purpose:** Full BT duplex pipeline/PCM/route definition (host and SSP sides).
- **Key symbols/config:** Conditional include on `BT_LOOPBACK_MODE`; four pipelines (`BT_PB_*`, `BT_CP_*`), fixed format families (8/16 kHz mono + 48 kHz stereo, 16-bit), duplex PCM caps.
- **Dependencies & integration:** Relies on BT defaults + SSP DAI config files; routes host-copier ↔ SSP dai-copier via shared stream names.
- **Risks & study notes:** Narrow rate/format model may reject unsupported BT profiles; stream-name coupling must exactly match routes.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/bt-ssp-config-lbm.conf`
- **Purpose:** SSP DAI hardware configs for BT when loopback mode is enabled.
- **Key symbols/config:** `quirks "lbm_mode"`, three hw profiles (`BT-SCO-WB`, `BT-SCO-NB`, `BT-A2DP`), DSP_A framing, `clock_source 1`, codec as clock consumer.
- **Dependencies & integration:** Selected only when `BT_LOOPBACK_MODE=true` by `bt-generic.conf`.
- **Risks & study notes:** Clock polarity/frequency combos are strict; A2DP slot settings differ from SCO and must match external endpoint behavior.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/bt-ssp-config.conf`
- **Purpose:** Normal (non-loopback) BT SSP DAI config.
- **Key symbols/config:** Same three BT hw profiles; SCO uses `codec_provider` clocks, A2DP uses consumer clocks; comments note ACE<1.5 `link_config` compatibility.
- **Dependencies & integration:** Default include path when `BT_LOOPBACK_MODE=false`.
- **Risks & study notes:** Mixed provider/consumer clock roles across profiles can break mode switching if board clocks are wired differently.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/compr-default.conf`
- **Purpose:** Default switches and IDs for compressed playback pipelines.
- **Key symbols/config:** Master `COMPRESSED`, per-instance enables (`COMPRESSED_1/_2`), PCM IDs 50/52, pipeline IDs 90/92, deepbuffer DMA ms.
- **Dependencies & integration:** Drives conditional expansion in `compr.conf`.
- **Risks & study notes:** Disabled second instance by default; ID collisions with platform-specific PCMs are possible if reused elsewhere.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/compr.conf`
- **Purpose:** Builds one or two compressed playback FE pipelines with decode + format conversion chain.
- **Key symbols/config:** `host-copier -> decoder -> module-copier -> src(48k) -> micsel(stereo) -> gain -> mixin`; compress PCM flag.
- **Dependencies & integration:** Includes multiple shared format snippets and micsel config; sinks to `$COMPR_PIPELINE_SINK`/`$COMPR_2_PIPELINE_SINK`.
- **Risks & study notes:** In-file warning: SRC forced to 48 kHz is wrong for 96/192 kHz HiRes; verify sink variables are defined upstream.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/deep-buffer-default.conf`
- **Purpose:** Default toggles/names for deep-buffer playback paths.
- **Key symbols/config:** `DEEP_BUF_SPK`, `DEEP_BUF_JACK_RATE`, jack/speaker deep-buffer PCM names.
- **Dependencies & integration:** Used by `deep-buffer.conf` and optional speaker spawn include.
- **Risks & study notes:** Rate defaults to 48 kHz; mismatch with actual route rates causes caps/routing inconsistencies.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/deep-buffer-spk.conf`
- **Purpose:** Additional deep-buffer speaker playback pipeline/PCM instance.
- **Key symbols/config:** `SPEAKER_PCM_CORE_ID`, host-copier + gain + pipeline core pinning, `buffer_size_min` expression using `DEEPBUFFER_FW_DMA_MS`.
- **Dependencies & integration:** Included conditionally from deep-buffer and SDW amp/jack flows.
- **Risks & study notes:** Buffer-size formula depends on `channels_min`; missing/incorrect channel defaults can under/over-allocate.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/deep-buffer.conf`
- **Purpose:** Main deep-buffer jack playback topology with optional speaker clone.
- **Key symbols/config:** Host input format expansion by `PCM_FORMAT_ALL`, output forced to 32-bit, gain+mixin chain, rate-specific caps for 48/96/192 kHz, D0i3 compatibility flag.
- **Dependencies & integration:** Consumes many external vars (`DEEP_BUFFER_PIPELINE_*`, DMA ms, rate, PCM ids); optionally includes `deep-buffer-spk.conf`.
- **Risks & study notes:** Conditional format breadth can diverge from downstream modules; verify route endpoints are defined in parent topology.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/dmic-deep-buffer.conf`
- **Purpose:** Deep-buffer capture PCM for DMIC0.
- **Key symbols/config:** Dedicated host pipeline/PCM id, 2ch and 4ch S32 input, broad output formats, rate-dependent `buffer_size_min`.
- **Dependencies & integration:** Routed from `module-copier.$DMIC0_DAI_PIPELINE_ID.2`; enabled via `DMIC0_DEEP_BUFFER`.
- **Risks & study notes:** Assumes module-copier stage exists in DMIC pipeline; if capture path is altered, this route can dangle.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/dmic-default.conf`
- **Purpose:** Central default variable inventory for DMIC paths.
- **Key symbols/config:** Mic enable bits per PDM, DMIC link/PCM IDs, rates, EQ preset names, WOV toggles/UUID/CPC, enhanced capture flag, deep-buffer capture defaults.
- **Dependencies & integration:** Base config consumed by `dmic-generic`, `dmic-wov`, `dmic1-*`, deep-buffer include.
- **Risks & study notes:** Large number of interdependent IDs/flags; inconsistent overrides are likely source of silent topology build/runtime mismatches.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/dmic-generic.conf`
- **Purpose:** Main DMIC topology builder (Dai objects, capture pipelines, optional WOV, optional enhanced processing).
- **Key symbols/config:** Auto-derives `DMIC0_PCM_CHANNELS` from `NUM_DMICS`; defines DMIC0/1 DAIs; two PASSTHROUGH branches; optional `eqiir/tdfb/drc`; optional deep-buffer and DMIC1 includes.
- **Dependencies & integration:** Pulls many component include files and channel-map constants; anchors most Intel DMIC integrations.
- **Risks & study notes:** High conditional complexity; duplicated/overridden fields (e.g., gain format counts) merit lint checks; route correctness must be validated per flag combination.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/dmic-wov.conf`
- **Purpose:** Wake-on-Voice path using DMIC1 + KPB + WOV detector.
- **Key symbols/config:** Fixed 16 kHz pipelines, `kpb` with multiple output pin bindings (host + detect), WOV module (`WOV_UUID`, `WOV_CPC`), virtual detect sink route.
- **Dependencies & integration:** Included from `dmic-generic` when `INCLUDE_WOV=true`; depends on DMIC1 IDs and WOV variable set.
- **Risks & study notes:** Hardcoded PCM id/name values in some places (`pcm_id 11`) can conflict if defaults are changed.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/dmic1-mfcc.conf`
- **Purpose:** Second-DMIC capture pipeline variant with MFCC feature extraction.
- **Key symbols/config:** Includes MFCC component config; DMIC1 pipeline mirrors DMIC0 processing chain, then `mfcc` before host-copier; output capped to S16_LE.
- **Dependencies & integration:** Activated via `DMIC1_ENABLE="mfcc"` include in `dmic-generic.conf`.
- **Risks & study notes:** MFCC branch converts/locks formats and rates; ensure app expectations match reduced capabilities.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/dmic1-passthrough.conf`
- **Purpose:** Second-DMIC raw passthrough capture topology.
- **Key symbols/config:** Simple host-copier + DMIC dai-copier route; S32_LE caps; supports 1/2/4 channel maps.
- **Dependencies & integration:** Included when `DMIC1_ENABLE="passthrough"`.
- **Risks & study notes:** Minimal processing means no EQ/noise shaping; signal quality depends entirely on upstream hardware/firmware defaults.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/efx-default.conf`
- **Purpose:** Default effect preset selectors.
- **Key symbols/config:** `EFX_FIR_PARAMS`, `EFX_IIR_PARAMS`, `EFX_CROSSOVER_PARAMS`, DRC/MBDRC params, and DRC component mode.
- **Dependencies & integration:** Referenced by effect-enabled topologies to choose include files/presets.
- **Risks & study notes:** Defaults are mostly passthrough; feature may appear enabled but do nothing unless overridden.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/google-rtc-aec-reference.conf`
- **Purpose:** Reference capture graph for Google RTC AEC using DMIC + speaker reference.
- **Key symbols/config:** `google-rtc-aec` widget with two inputs (mic stream and speaker SSP capture), outputs to AEC PCM and AN PCM via gain.
- **Dependencies & integration:** Depends on existing DMIC and speaker capture route symbols (`$DMIC0_DAI_PIPELINE_SRC`, `$SPEAKER_CODEC_NAME`).
- **Risks & study notes:** Route/source naming must match parent topology exactly; otherwise AEC module receives incomplete reference signal.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/hdmi-default.conf`
- **Purpose:** Default IDs/pipeline metadata for HDMI playback endpoints.
- **Key symbols/config:** HDMI1-4 DAI IDs, PCM IDs, host/DAI pipeline IDs, caps strings, stream labels `iDisp1..4`, `HDMI_USE_CHAIN_DMA`.
- **Dependencies & integration:** Consumed by `hdmi-generic.conf`.
- **Risks & study notes:** `NUM_HDMIS` and ID alignment with platform capabilities is critical (especially optional HDMI4).

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/hdmi-generic.conf`
- **Purpose:** HDMI playback DAIs, FE/BE pipelines, PCM caps, routes; optional fourth HDMI.
- **Key symbols/config:** HDA DAIs at indices 4-6 (+7 optional), host-gateway + io-gateway playback pairs, strict 32-bit copier internal format, wide FE caps.
- **Dependencies & integration:** Uses defaults and `NUM_HDMIS`; optional HDMI4 block appended conditionally.
- **Risks & study notes:** FE advertises many rates/formats while copier path is constrained; conversion expectations must be handled elsewhere.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/hdmi-in-capture.conf`
- **Purpose:** Two SSP-based HDMI-in capture paths (from converter chips).
- **Key symbols/config:** Optional include of SSP DAI config; per-port host and DAI capture pipelines fixed to 48 kHz, 2ch, S32_LE; two capture PCMs.
- **Dependencies & integration:** Enabled by `HDMI_IN_CAPTURE`; depends on `hdmi-in-default.conf` vars.
- **Risks & study notes:** Hard fixed format/rate limits interoperability; route names must track per-port stream names.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/hdmi-in-default.conf`
- **Purpose:** Default variable set for HDMI-in capture feature.
- **Key symbols/config:** Two link IDs/indexes, names, MCLK, host/DAI pipeline IDs, PCM IDs/caps, enable switch.
- **Dependencies & integration:** Drives `hdmi-in-capture.conf` and `hdmi-in-ssp-config.conf`.
- **Risks & study notes:** Defaults overlap with common IDs (e.g., PCM 1/2); check collisions in composite topologies.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/hdmi-in-ssp-config.conf`
- **Purpose:** SSP DAI hardware config for receiving HDMI-in audio over I2S slave mode.
- **Key symbols/config:** Two SSP DAI objects, `sample_bits 32`, I2S, `bclk/fsync codec_provider`, 48 kHz, 2-slot x 32-bit.
- **Dependencies & integration:** Included conditionally by HDMI-in capture topology.
- **Risks & study notes:** Assumes external converter provides clocks; wrong board wiring/provider role will break capture.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/hw_config_cardinal_clk.conf`
- **Purpose:** Defines reusable `hw_config` class and defaults for SSP-like links using cardinal clock assumptions.
- **Key symbols/config:** Attribute constraints (`format`, allowed `bclk_freq` values), mandatory/unique fields, default `mclk_freq 24576000`, default `link_config.clock_source=1`.
- **Dependencies & integration:** Includes `ssp_aux_config.conf`; class used by many DAI `Object.Base.hw_config.*` instances.
- **Risks & study notes:** `bclk_freq` valid list is tied to 24.576 MHz assumptions; custom clocks need explicit override or class update.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/lnl.conf`
- **Purpose:** Lunar Lake platform override variables.
- **Key symbols/config:** `DMIC_DRIVER_VERSION=4`, `SSP_BLOB_VERSION=0x105`, `NUM_HDMIS=3`, `BT_MCLK=24576000`.
- **Dependencies & integration:** Merges with generic defaults during platform selection.
- **Risks & study notes:** Must stay aligned with firmware blob/parser expectations for versioned SSP payloads.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/mtl.conf`
- **Purpose:** Meteor Lake platform override variables.
- **Key symbols/config:** `DMIC_DRIVER_VERSION=3`, `SSP_BLOB_VERSION=0x105`, `NUM_HDMIS=3`, `BT_MCLK=24576000`.
- **Dependencies & integration:** Same role as `lnl.conf`, different DMIC driver generation.
- **Risks & study notes:** Driver-version mismatch against FW can cause DMIC init issues.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/nocodec-ssp0-2level.conf`
- **Purpose:** Adds second-level aux playback/mixing path for no-codec SSP0 setups.
- **Key symbols/config:** Aux PCM definition, host-copier+gain pipeline, mixout-mixin pipeline, routes between configurable mixer sources/sinks.
- **Dependencies & integration:** Uses pre-defined mixer ids/symbols from parent no-codec topology.
- **Risks & study notes:** Route symbols (`$SSP0_MIXER_SOURCE_*`) must be defined consistently or graph becomes disconnected.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/ptl.conf`
- **Purpose:** Panther Lake platform overrides.
- **Key symbols/config:** `DMIC_DRIVER_VERSION=5`, `SSP_BLOB_VERSION=0x300`, `NUM_HDMIS=3`, `BT_MCLK=24576000`.
- **Dependencies & integration:** Selected for PTL builds; updates blob/driver expectations.
- **Risks & study notes:** Big SSP blob-version jump vs TGL/MTL/LNL suggests parser compatibility check is mandatory.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/sdw-amp-dax.conf`
- **Purpose:** SoundWire speaker amplifier topology with Dolby DAX and optional multi-link aggregation + amp feedback capture.
- **Key symbols/config:** Speaker FE PCM 2, DAX controls block, module-copier fanout, optional deep-buffer speaker include, `NUM_SDW_AMP_LINKS` branching, feedback PCM 3 format/ch-map logic.
- **Dependencies & integration:** Relies on SDW link constants (`SDW_LINK_VALID_BITS`), channel-map macros, optional `SDW_JACK`/deep-buffer flags.
- **Risks & study notes:** Very high conditional branching; aggregation via `virtual.sdw-amp` is graph-only and easy to misread during debug.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/sdw-amp-dts.conf`
- **Purpose:** SDW amp topology variant with DTS processing and passthrough switch.
- **Key symbols/config:** `PASSTHROUGH` branch determines whether DSP chain exists; enhanced mode adds `eqiir + dts`; same multi-link and feedback scaffolding as generic amp files.
- **Dependencies & integration:** Shares many symbols/routes with `sdw-amp-generic*`; includes deep-buffer only when non-passthrough.
- **Risks & study notes:** Dual route trees (passthrough/non) can diverge over time; verify both paths in validation.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/sdw-amp-echo-ref.conf`
- **Purpose:** Optional speaker echo-reference capture PCM for SDW amp paths.
- **Key symbols/config:** Adds siggen-host-copier capture pipeline (`PCM 12`) and routes from loopback virtual and module-copier 21.22.
- **Dependencies & integration:** Triggered by `SDW_SPK_ECHO_REF`; expects upstream `Loopback_Virtual` and module-copier nodes.
- **Risks & study notes:** If either source route is absent in chosen amp variant, echo-ref may be partial or silent.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/sdw-amp-generic-ctc.conf`
- **Purpose:** SDW amp generic variant with optional CTC processing in playback path.
- **Key symbols/config:** Non-passthrough chain adds gain/ctc (or enhanced eq/drc chain); multi-link aggregation routes through `ctc.21.1`; feedback capture mirrors generic patterns.
- **Dependencies & integration:** Controlled by `PASSTHROUGH`, `SDW_SPK_ENHANCED_PLAYBACK`, `NUM_SDW_AMP_LINKS`.
- **Risks & study notes:** CTC inserted in shared aggregation path can affect all linked amps; tuning/control consistency is important.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/sdw-amp-generic.conf`
- **Purpose:** Baseline SDW amp playback + optional enhanced EQ/DRC chain + optional feedback capture.
- **Key symbols/config:** Pre/post mixer gain, optional `eqiir+eqfir+drc`, passthrough shortcut branch, link-count-dependent extra ALH copiers and virtual fanout.
- **Dependencies & integration:** Core template reused by DAX/DTS/CTC variants conceptually; depends on many global SDW flags/macros.
- **Risks & study notes:** Maintenance risk from near-duplicate large branches; route regressions likely when editing only one branch.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/sdw-amp-xover.conf`
- **Purpose:** SDW amp variant with crossover selector + post-Xover IIR/FIR stages.
- **Key symbols/config:** `micsel` selector bytes for crossover choice, secondary `eqiir.2` and `eqfir.2`, channel-config branching by `SDW_AMP_NUM_CHANNELS`, optional enhanced pre-chain.
- **Dependencies & integration:** Integrates with same ALH/feedback patterns; requires valid channel map macros for 2/4 channel modes.
- **Risks & study notes:** Complex channel-dependent format cfg expressions increase chance of mismatch between stream format and link config.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/sdw-dmic-audio-feature.conf`
- **Purpose:** Exposes MFCC-based microphone audio-feature capture PCM from SDW DMIC stream.
- **Key symbols/config:** New pipeline id 131, PCM id 48, route from `module-copier.41.0 -> src -> mfcc -> host`.
- **Dependencies & integration:** Requires `module-copier.41.0` from `sdw-dmic-generic.conf`; includes `mel80` MFCC config.
- **Risks & study notes:** Hard dependency on upstream module-copier instance index; breaking that index breaks feature pipeline.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/sdw-dmic-generic.conf`
- **Purpose:** SDW DMIC capture topology (passthrough or processed) with optional enhanced TDFB/DRC.
- **Key symbols/config:** ALH capture DAI, alh-copier pipeline index 41, optional eqiir+module-copier chain, optional host-side tdfb/drc, PCM 4 format breadth controlled by `PCM_FORMAT_ALL`.
- **Dependencies & integration:** Consumes SDW link bit-depth macros and enhancement flags; can be extended by audio-feature file.
- **Risks & study notes:** Route topology differs significantly by flags; ensure all expected widgets are instantiated before route attachment.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/sdw-jack-audio-feature.conf`
- **Purpose:** Adds MFCC audio-feature capture PCM derived from SDW jack capture stream.
- **Key symbols/config:** Pipeline id 130, PCM id 47, route from `module-copier.11.0` through SRC+MFCC to host.
- **Dependencies & integration:** Assumes jack topology has module-copier id 11 path; includes MFCC mel80 config.
- **Risks & study notes:** Coupled to fixed copier index; jack topology variants without that node cannot support this file as-is.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/sdw-jack-dax.conf`
- **Purpose:** SDW jack in/out topology with Dolby DAX on playback, EQ on capture, optional deep-buffer include.
- **Key symbols/config:** Playback chain `host->gain->mixin->mixout->gain->dax->module-copier->ALH`; capture `ALH->eqiir->host`; PCM 0/1 caps with optional broad formats.
- **Dependencies & integration:** Depends on SDW jack stream IDs/BE IDs and link-bit macros; can pair with echo-ref/audio-feature extensions.
- **Risks & study notes:** Multiple gain stages and DAX controls increase tuning complexity; deep-buffer inclusion may duplicate if also pulled elsewhere.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/sdw-jack-dts.conf`
- **Purpose:** SDW jack variant with DTS playback processing and passthrough mode.
- **Key symbols/config:** Non-passthrough adds `eqiir + dts`; passthrough directly binds host to ALH; capture EQ is bypassed in passthrough.
- **Dependencies & integration:** Controlled by `PASSTHROUGH`; deep-buffer only in non-passthrough branch.
- **Risks & study notes:** Two-mode behavior materially changes controls and route graph; userspace control assumptions can break across modes.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/sdw-jack-echo-ref.conf`
- **Purpose:** Optional jack echo-reference capture PCM.
- **Key symbols/config:** Siggen+host-copier capture (PCM 11), supports JACK_RATE-specific rates, routes from loopback virtual and playback module-copier.
- **Dependencies & integration:** Enabled by `SDW_JACK_ECHO_REF`; expects source widgets from base jack topology.
- **Risks & study notes:** Echo reference quality depends on whether loopback virtual or module-copier source is actually present/active.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/sdw-jack-generic.conf`
- **Purpose:** Baseline SDW jack playback/capture topology with passthrough option and optional deep-buffer.
- **Key symbols/config:** Playback chain (non-passthrough) includes pre/post gains and mix nodes; capture includes eqiir + module-copier; passthrough shortcuts both directions.
- **Dependencies & integration:** Foundation for DAX/DTS variants; shares jack IDs, stream names, format-expansion logic.
- **Risks & study notes:** Large duplicated structures across variants make drift likely; audit route and control naming consistency before modifications.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/speaker-echo-ref.conf`
- **Purpose:** Speaker SSP capture gateway for echo-reference acquisition.
- **Key symbols/config:** SSP dai-copier capture pipeline with optional 24-bit LSB format path (`SSP_SPK_FMT_24`) and 16-bit output.
- **Dependencies & integration:** Depends on speaker SSP DAI index/name vars; typically feeds AEC/reference chains.
- **Risks & study notes:** 24-bit sample-type handling is specialized; mismatch with actual speaker path format can distort reference.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/ssp-default.conf`
- **Purpose:** Default SSP rate/BCLK/slot-width values for SSP0/1/2.
- **Key symbols/config:** All default to 48 kHz, 3.072 MHz BCLK, 32-bit slots.
- **Dependencies & integration:** Generic fallback values for SSP-based platform configs.
- **Risks & study notes:** Useful baseline only; board-specific codecs often require overrides (especially TDM width/BCLK).

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/ssp_aux_config.conf`
- **Purpose:** Declares auxiliary class schemas for SSP blob/config objects.
- **Key symbols/config:** Class definitions for `mn_config`, `clk_config`, `tr_start/stop_config`, `run_config`, `sync/node_config`, `ext_config`, `link_config`; attribute constructors and uniqueness constraints.
- **Dependencies & integration:** Imported by hw_config/class files; provides typed metadata model used by topology compiler.
- **Risks & study notes:** Schema changes are high-impact across many files; validate generated blobs when editing attribute semantics.

### `sources/multimedia/sof/tools/topology/topology2/platform/intel/tgl.conf`
- **Purpose:** TGL/ADL-specific platform override.
- **Key symbols/config:** Sets `SSP_BLOB_VERSION=0x100`.
- **Dependencies & integration:** Minimal override merged with broader defaults for Tiger/Alder platforms.
- **Risks & study notes:** Blob version must align with firmware parser for these generations; small file but critical compatibility knob.

