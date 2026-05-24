# Research: sources/multimedia/sof/tools/topology/topology2/include/components/src_format_s24_convert_from_48k.conf

Source group: `group-026200-a4204993e02f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology2/include/components/alh-dai-copier.conf`
- **Purpose/role:** ALH gateway copier widget class for ALH/SoundWire-style DAI edge transport.
- **Key symbols/config:** `dai_index`, `dai_type="ALH"`, `direction` (playback/capture tuple 0/1), `node_type` constrained to ALH link classes, `cpc`, `bss_size`, computed `is_pages`.
- **Dependencies/integration:** Includes `widget-common.conf`; uses token sets `dai.word`, `dai.string`, `comp.word`, `copier.word`; constructor uses `stream_name`+`dai_index`; requires format-count fields and `node_type`.
- **Risks/study notes:** Same UUID as other copier types can blur module identity; `dai_index` default 0 assumes no aggregation; verify `node_type` matches actual DSP direction.

### `sources/multimedia/sof/tools/topology/topology2/include/components/aria.conf`
- **Purpose/role:** Generic ARIA effect widget with bytes control for runtime config/readback.
- **Key symbols/config:** `cpc`, `is_pages`, immutable `type="effect"` and UUID; `Object.Control.bytes.1` with extops `get 258`.
- **Dependencies/integration:** Includes `widget-common.conf`; uses `comp.word` tokens; constructor `index+instance`; mandatory PM/audio-format counts.
- **Risks/study notes:** `put 0` means effectively read-only control path; confirm firmware expects callback-only writes and 4096-byte payload size.

### `sources/multimedia/sof/tools/topology/topology2/include/components/asrc.conf`
- **Purpose/role:** Asynchronous SRC widget class for rate adaptation with selectable operation mode.
- **Key symbols/config:** `rate_out`, `operation_mode` via `asrc.word`; defaults `type="asrc"`, 1 input/1 output pin.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`; mandatory pins + audio-format counts + `operation_mode`.
- **Risks/study notes:** No default `operation_mode` forces topology authors to choose explicitly; verify mode semantics in firmware side.

### `sources/multimedia/sof/tools/topology/topology2/include/components/buffer.conf`
- **Purpose/role:** Pipeline buffer widget class; compiler-calculated transport/storage node.
- **Key symbols/config:** `size` tokenized and marked `!automatic`; required `periods`, `channels`, `caps` with value-to-tuple mapping (`dai/host/pass=113`, `comp=65`).
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`; immutable UUID/type.
- **Risks/study notes:** Capability tuple mapping is non-obvious and easy to misuse; validate `periods/channels` against connected formats to avoid buffer mis-sizing.

### `sources/multimedia/sof/tools/topology/topology2/include/components/crossover.conf`
- **Purpose/role:** Generic crossover effect widget template.
- **Key symbols/config:** Integer `index/instance`; mandatory pin/audio-format counts; defaults `type="effect"`, one input pin.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`; standard immutable/deprecated policy.
- **Risks/study notes:** Default omits explicit `num_output_pins`; ensure parent topology sets outputs for multi-band routing.

### `sources/multimedia/sof/tools/topology/topology2/include/components/ctc.conf`
- **Purpose/role:** CTC effect widget with on/off mixer control.
- **Key symbols/config:** Mandatory UUID + format counts; mixer switch control bound to handler `259`.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`; default 1 in/1 out.
- **Risks/study notes:** UUID is both mandatory and defaulted (can be overridden unexpectedly); confirm control naming and channel mapping in UCM.

### `sources/multimedia/sof/tools/topology/topology2/include/components/dai-copier.conf`
- **Purpose/role:** DAI gateway copier for SSP/DMIC/HDA/SAI and IPC/GPIO/SPI node classes.
- **Key symbols/config:** `copier_type`, `dai_type`, `direction`, extensive `node_type` enum, `cpc`, `bss_size`, computed `is_pages`.
- **Dependencies/integration:** Includes `widget-common.conf`; token refs from `dai.*`, `comp.word`, `copier.word`; constructor uses `copier_type+stream_name+direction`.
- **Risks/study notes:** Large `node_type` set increases mismatch risk; there is a probable typo `I2S_MULTILINKI_NPUT_CLASS`; verify with upstream constants.

### `sources/multimedia/sof/tools/topology/topology2/include/components/dai.conf`
- **Purpose/role:** Generic DAI widget (playback/capture endpoints).
- **Key symbols/config:** `dai_type`, `dai_index`, `direction`, required `type/stream_name/format/index`; constructor `dai_type+dai_index+direction`.
- **Dependencies/integration:** Includes `widget-common.conf`; token refs `dai.string`, `dai.word`, `comp.string`.
- **Risks/study notes:** `!mandatory` repeats `format`; unique key is `instance` though comment references direction uniqueness; validate intended uniqueness behavior.

### `sources/multimedia/sof/tools/topology/topology2/include/components/dcblock.conf`
- **Purpose/role:** DC-blocking effect widget template.
- **Key symbols/config:** Standard mandatory pin/format counts, immutable UUID/type; defaults 1 in/1 out.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** Minimal config surface means functionality relies on firmware defaults; verify module coefficients/enable behavior elsewhere.

### `sources/multimedia/sof/tools/topology/topology2/include/components/decoder.conf`
- **Purpose/role:** Generic decoder widget wrapper (Cadence codec UUID).
- **Key symbols/config:** Immutable `type="decoder"`; default UUID; 1 in/1 out.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`; only `type` immutable list entry.
- **Risks/study notes:** Shares UUID with `encoder.conf` here; confirm if codec differentiates mode by `type` only or if UUID duplication is intentional.

### `sources/multimedia/sof/tools/topology/topology2/include/components/dolby-dax.conf`
- **Purpose/role:** Dolby DAX effect widget with rich control surface (switches, volume, profile/device enums, bytes blob).
- **Key symbols/config:** Multiple mixer controls (`259` switch ops, `256` volume ops), TLV scale (`-50dB` to step-based), enum controls via `257`, `cpc=675000`.
- **Dependencies/integration:** Includes `controls/mixer.conf`, `controls/enum.conf`, and `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** High CPC hints heavy DSP cost; verify control ordering/indices expected by user-space, and firmware support for bytes payload semantics.

### `sources/multimedia/sof/tools/topology/topology2/include/components/drc.conf`
- **Purpose/role:** Dynamic range compression effect widget with enable switch.
- **Key symbols/config:** Standard effect defaults + mixer switch (`get/put 259`).
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** Only switch exposed here; actual DRC tuning likely via separate bytes/control include not shown.

### `sources/multimedia/sof/tools/topology/topology2/include/components/dts.conf`
- **Purpose/role:** DTS/smart-amp-like effect widget with bytes config block.
- **Key symbols/config:** `cpc`, bytes control with read/write callback (`258`), max 2048, includes `components/dts/dts_spk.conf`.
- **Dependencies/integration:** Includes `widget-common.conf` + external DTS data include; constructor `index+instance`.
- **Risks/study notes:** Mandatory UUID but default provided (and documented overridable); ensure included DTS blob matches selected UUID/module.

### `sources/multimedia/sof/tools/topology/topology2/include/components/encoder.conf`
- **Purpose/role:** Generic encoder widget wrapper.
- **Key symbols/config:** Immutable `type="encoder"`; default Cadence UUID; 1 in/1 out.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** Same UUID as decoder in this file set; verify plugin dispatch behavior to avoid runtime ambiguity.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqfir.conf`
- **Purpose/role:** FIR equalizer effect widget template.
- **Key symbols/config:** Standard mandatory pin/format counts; immutable UUID/type; defaults 1 in/1 out.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** No control bytes in this template; coefficient provisioning must come from external topology/control definitions.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir.conf`
- **Purpose/role:** IIR equalizer effect widget template.
- **Key symbols/config:** Same pattern as `eqfir`: mandatory pins/formats and fixed UUID/type.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** Ensure target firmware module for this UUID exists; otherwise topology compiles but runtime instantiation can fail.

### `sources/multimedia/sof/tools/topology/topology2/include/components/gain.conf`
- **Purpose/role:** Gain/PGA widget with richer curve behavior and volume+mute controls.
- **Key symbols/config:** `curve_type` tuple mapping (windows/linear/log variants), `curve_duration`, `init_value`, mixer volume (`256`) with TLV dB scale and mute switch (`259`).
- **Dependencies/integration:** Includes `controls/mixer.conf` + `widget-common.conf`; constructor `index+instance`; mandatory pins/formats.
- **Risks/study notes:** Default `init_value=0x7fffffff` and curve defaults can produce unexpected startup level if host doesn’t set controls early.

### `sources/multimedia/sof/tools/topology/topology2/include/components/google-rtc-aec.conf`
- **Purpose/role:** Google RTC AEC effect widget with two-input (mic+ref) processing and bytes config.
- **Key symbols/config:** `AEC_UUID`, `BUFFER_PERIOD_MS=10`, explicit multi-format pin descriptors (2ch/4ch on pin0, 2ch ref pin1), computed `ibs/obs`, `process_type` mandatory.
- **Dependencies/integration:** Includes `widget-common.conf`; uses `comp.word`; bytes control writable via callback.
- **Risks/study notes:** Hardcoded 10 ms framing and fixed format set can break with incompatible pipeline periods/rates; confirm ref-path channel map consistency.

### `sources/multimedia/sof/tools/topology/topology2/include/components/host-copier.conf`
- **Purpose/role:** Host DMA gateway copier tied to PCM ID/direction.
- **Key symbols/config:** `pcm_id`, `direction`, `node_type` constrained to HDA host classes, optional `deep_buffer_dma_ms`, copier CPC/BSS/is_pages.
- **Dependencies/integration:** Includes `widget-common.conf`; token refs `dai.word`, `comp.word`, `copier.word`; constructor `pcm_id+direction`.
- **Risks/study notes:** Missing explicit mandatory `no_pm/uuid` (defaults exist); validate deep-buffer value against latency policy and host DMA behavior.

### `sources/multimedia/sof/tools/topology/topology2/include/components/host.conf`
- **Purpose/role:** Generic host endpoint (`aif_in/aif_out`) class.
- **Key symbols/config:** `direction`/`type` constrained enums; mandatory `type` + `stream_name`; constructor `index+direction`.
- **Dependencies/integration:** Includes `widget-common.conf`; unique by `direction` within node.
- **Risks/study notes:** Direction uniqueness prevents multiple same-direction host widgets in one scope; split into separate parent scopes when needed.

### `sources/multimedia/sof/tools/topology/topology2/include/components/igo_nr.conf`
- **Purpose/role:** Intelligo noise-reduction effect template with simple switch control.
- **Key symbols/config:** Proprietary module UUID, mixer switch via `259`, mandatory pins/formats.
- **Dependencies/integration:** Includes `controls/mixer.conf` + `widget-common.conf`.
- **Risks/study notes:** License/proprietary dependency noted in header; ensure binary/stub module availability for target build.

### `sources/multimedia/sof/tools/topology/topology2/include/components/kpb.conf`
- **Purpose/role:** KPB effect widget (keyword buffer/history style component).
- **Key symbols/config:** Mandatory `no_pm`+`uuid`; defaults `cpc=720000`, 1 input and 2 outputs.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** Very high CPC and dual outputs imply significant resource and routing implications; confirm downstream consumers are defined.

### `sources/multimedia/sof/tools/topology/topology2/include/components/level_multiplier.conf`
- **Purpose/role:** Generic level multiplier effect template.
- **Key symbols/config:** Standard effect scaffold with mandatory pins/formats and fixed UUID/type.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** No explicit runtime controls in template; coefficient/gain behavior must be configured elsewhere.

### `sources/multimedia/sof/tools/topology/topology2/include/components/mfcc.conf`
- **Purpose/role:** MFCC feature-extraction effect template.
- **Key symbols/config:** Standard mandatory pin/format counts; fixed UUID/type.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** Model/feature-parameter controls are not in this file; verify companion config path for MFCC setup.

### `sources/multimedia/sof/tools/topology/topology2/include/components/micsel.conf`
- **Purpose/role:** Mic selector effect widget scaffold.
- **Key symbols/config:** Minimal mandatory `no_pm`+`uuid`; default `cpc=29000`, 1 in/1 out.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** No explicit selector enum/mixer here; control interface likely defined elsewhere or firmware-internal.

### `sources/multimedia/sof/tools/topology/topology2/include/components/mixin.conf`
- **Purpose/role:** Mixer-in widget for multi-input aggregation path.
- **Key symbols/config:** `mix_type` tuple (`mix_in/mix_out`), mandatory pins + `mix_type`, forced 32-bit format descriptors, default outputs=3.
- **Dependencies/integration:** Includes `widget-common.conf`; token `mixinout.word`; constructor `index+instance`.
- **Risks/study notes:** Fixed 32-bit format can require upstream/downstream converters; default `mix_type` is `mix_in` and must align with graph intent.

### `sources/multimedia/sof/tools/topology/topology2/include/components/mixout.conf`
- **Purpose/role:** Mixer-out counterpart for fan-in to single output.
- **Key symbols/config:** Same `mix_type` mapping, fixed 32-bit formats, default inputs=8 outputs=1.
- **Dependencies/integration:** Includes `widget-common.conf`; token `mixinout.word`; constructor `index+instance`.
- **Risks/study notes:** High default input pin count can hide routing mistakes; validate real connected pin count and mix semantics.

### `sources/multimedia/sof/tools/topology/topology2/include/components/module-copier.conf`
- **Purpose/role:** Module-to-module copier (internal bridge/fanout).
- **Key symbols/config:** `cpc`, `bss_size`, computed `is_pages`; defaults type `"buffer"`, 1 input/4 outputs.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** Reuses copier UUID from host/DAI copiers; check firmware behavior when same UUID drives different logical roles.

### `sources/multimedia/sof/tools/topology/topology2/include/components/multiband_drc.conf`
- **Purpose/role:** Multiband DRC effect with enable switch.
- **Key symbols/config:** Includes bytes/mixer controls but only mixer switch defined here (`259`).
- **Dependencies/integration:** Includes `controls/bytes.conf`, `controls/mixer.conf`, `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** `bytes.conf` include unused in file body (possibly for extensions); confirm control set in final topology.

### `sources/multimedia/sof/tools/topology/topology2/include/components/muxdemux.conf`
- **Purpose/role:** MUX/DEMUX process widget template.
- **Key symbols/config:** `process_type` tokenized (`process.string`), immutable; mandatory `format`; defaults `process_type="DEMUX"`, `widget_type="effect"`.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** Uses `widget_type` instead of common `type` in defaults, which may be intentional or a schema inconsistency to verify.

### `sources/multimedia/sof/tools/topology/topology2/include/components/ov_noise_suppression.conf`
- **Purpose/role:** OpenVINO noise suppression effect template with fixed IO format.
- **Key symbols/config:** Hardcoded 16kHz/16-bit single input+output format arrays; immutable UUID/type.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** Strict format constraints require SRC/format conversion around it in most pipelines.

### `sources/multimedia/sof/tools/topology/topology2/include/components/pipeline.conf`
- **Purpose/role:** Scheduler/pipeline widget class controlling timing/core/domain/resource params.
- **Key symbols/config:** `period` range 333..1000, `time_domain` tuple mapping (`timer`->1, `dma`->0), `priority`, `core`, `frames`, `mips`, `dynamic_pipeline`, `lp_mode`, `direction`, `direction_valid`, `use_chain_dma`, `kcps`.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor uses only `index`; default `type="scheduler"`, `kcps=0`.
- **Risks/study notes:** Time-domain tuple mapping comment and values can confuse (`timer` described as 0 in comment but tuple sets 1); verify actual ABI expectation.

### `sources/multimedia/sof/tools/topology/topology2/include/components/rtnr.conf`
- **Purpose/role:** RTNR effect template with switch control.
- **Key symbols/config:** Standard mandatory pins/formats and switch mixer (`259`).
- **Dependencies/integration:** Includes `controls/mixer.conf` + `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** No parameter blob/control here; runtime quality depends on firmware defaults or external private data.

### `sources/multimedia/sof/tools/topology/topology2/include/components/siggen.conf`
- **Purpose/role:** Signal generator effect source widget.
- **Key symbols/config:** Forces one output pin and one output format at 32-bit valid/bit depth.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** No input pins by design; ensure graph wiring treats it as source-only test/diagnostic component.

### `sources/multimedia/sof/tools/topology/topology2/include/components/smart_amp.conf`
- **Purpose/role:** Smart amplifier effect template with UUID-keyed init blob.
- **Key symbols/config:** `SMART_AMP_UUID` define (overridable), bytes control (`get 258`, no put), included init bytes via `IncludeByKey.SMART_AMP_UUID`, default 2 inputs/1 output.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`; tokenized `cpc/is_pages`.
- **Risks/study notes:** Must override UUID at machine topology for real vendor module; stale default test UUID can silently deploy wrong algorithm.

### `sources/multimedia/sof/tools/topology/topology2/include/components/sound_dose.conf`
- **Purpose/role:** Sound-dose monitoring/protection effect template.
- **Key symbols/config:** Standard mandatory pins/formats, fixed UUID/type, 1 in/1 out.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** No controls exposed here; policy thresholds/config likely external and should be traced.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src.conf`
- **Purpose/role:** Generic SRC component template.
- **Key symbols/config:** `rate_in`/`rate_out` via `src.word`; mandatory pins and format counts; default `type="src"`.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** Does not enforce specific rates/formats; correctness depends on paired format include fragments and pipeline constraints.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_format_s16_convert_from_48k.conf`
- **Purpose/role:** SRC format fragment for **48k s16 input** to multi-rate s16 outputs.
- **Key symbols/config:** `num_output_audio_formats 14`, output rates split into integer/44.1-family groups; explicit `obs` expression for 44.1-family.
- **Dependencies/integration:** Partial include snippet intended inside SRC widget format blocks.
- **Risks/study notes:** Non-48k family uses manual `obs` workaround; verify period units and buffer sizing assumptions.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_format_s16_convert_to_48k.conf`
- **Purpose/role:** SRC fragment for multi-rate s16 input to fixed 48k s16 output.
- **Key symbols/config:** `num_input_audio_formats 14`; one output format 48k/16-bit.
- **Dependencies/integration:** Partial include for SRC widget config.
- **Risks/study notes:** Includes 48k in input set (permits passthrough route); ensure topology still chooses intended conversion path.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_format_s16_passthrough.conf`
- **Purpose/role:** SRC fragment for s16 multi-rate passthrough.
- **Key symbols/config:** 14 input + 14 output formats with matching rate set.
- **Dependencies/integration:** Include snippet for SRC profile variants.
- **Risks/study notes:** Broad rate acceptance can mask missing explicit conversion constraints in pipelines.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_format_s16_to_sxx_convert.conf`
- **Purpose/role:** SRC fragment converting s16 input to multiple output depths (s16/s24/s32 valid bits).
- **Key symbols/config:** 14 input formats; 42 outputs from two blocks (16-bit and 32-bit container with valid 24/32).
- **Dependencies/integration:** Include snippet; relies on `CombineArrays`.
- **Risks/study notes:** `num_output_audio_formats` must track cartesian expansion exactly; easy place for off-by-count ABI issues.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_format_s24_convert_from_48k.conf`
- **Purpose/role:** SRC fragment for 48k s24-in-32 input to multi-rate s24 outputs.
- **Key symbols/config:** 14 outputs at 32-bit container/24 valid bits; 44.1-family block has explicit `obs`.
- **Dependencies/integration:** Partial include for SRC format profile.
- **Risks/study notes:** Same odd-rate buffer-size workaround; validate against firmware’s actual `obs * 2` behavior comment.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_format_s24_convert_to_48k.conf`
- **Purpose/role:** SRC fragment for multi-rate s24 input to 48k s24 output.
- **Key symbols/config:** 14 input formats, one 48k output (32-bit container, 24 valid).
- **Dependencies/integration:** Include fragment inside SRC widget.
- **Risks/study notes:** Ensure connected widgets accept 24-valid-in-32 representation, not packed 24-bit.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_format_s24_passthrough.conf`
- **Purpose/role:** SRC fragment for s24-in-32 passthrough across 14 rates.
- **Key symbols/config:** Symmetric 14 input and 14 output entries.
- **Dependencies/integration:** Include snippet.
- **Risks/study notes:** Same container/valid-bit nuance as other s24 profiles.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_format_s24_to_sxx_convert.conf`
- **Purpose/role:** SRC fragment for s24 input to mixed output depths.
- **Key symbols/config:** 14 s24 input formats; 42 outputs spanning s16 and s24/s32 (via 32-bit container with valid 24/32).
- **Dependencies/integration:** Include snippet with `CombineArrays`.
- **Risks/study notes:** Conversion breadth is large; check downstream caps to avoid unnecessary format hopping.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_format_s32_convert_from_48k.conf`
- **Purpose/role:** SRC fragment for 48k s32 input to multi-rate s32 output.
- **Key symbols/config:** 14 outputs, odd-rate `obs` formula block, fixed input `ibs 512`.
- **Dependencies/integration:** Include fragment for SRC.
- **Risks/study notes:** Hardcoded `ibs 512` is atypical versus expression-based sizing; verify it matches period/channels assumptions.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_format_s32_convert_to_48k.conf`
- **Purpose/role:** SRC fragment for multi-rate s32 input to fixed 48k s32 output.
- **Key symbols/config:** 14 input formats; one 48k output.
- **Dependencies/integration:** Include snippet.
- **Risks/study notes:** No explicit `ibs/obs` formulas here; sizing depends on broader widget/pipeline defaults.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_format_s32_passthrough.conf`
- **Purpose/role:** SRC fragment for s32 passthrough over 14 rates.
- **Key symbols/config:** Symmetric 14 input/14 output entries at 32-bit valid depth.
- **Dependencies/integration:** Include snippet.
- **Risks/study notes:** Use only when conversion is unnecessary; otherwise may hide required rate adaptation constraints.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_format_s32_to_sxx_convert.conf`
- **Purpose/role:** SRC fragment converting s32 input to s16 or s24/s32 outputs.
- **Key symbols/config:** 14 inputs; 42 outputs via dual blocks (16-bit plus 32-container valid 24/32).
- **Dependencies/integration:** Include snippet.
- **Risks/study notes:** Large capability set can complicate route selection/debugging in multi-branch topologies.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_format_sxx_to_s16_convert.conf`
- **Purpose/role:** SRC fragment converting mixed-width inputs to s16 outputs.
- **Key symbols/config:** 42 inputs (s16 + s24/s32 families across 14 rates); 14 s16 outputs.
- **Dependencies/integration:** Include snippet.
- **Risks/study notes:** Input count explosion relies on correct expansion logic in topology2; count mismatches are a common compile/runtime issue.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_format_sxx_to_s24_convert.conf`
- **Purpose/role:** SRC fragment converting mixed-width inputs to s24 (in 32-bit container) outputs.
- **Key symbols/config:** 42 mixed inputs; 14 outputs with `out_valid_bit_depth 24`.
- **Dependencies/integration:** Include snippet.
- **Risks/study notes:** Ensure consumers interpret 24-valid-in-32 correctly; packed 24-bit assumptions will break.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_format_sxx_to_s32_convert.conf`
- **Purpose/role:** SRC fragment converting mixed-width inputs to pure s32 outputs.
- **Key symbols/config:** 42 mixed inputs; 14 outputs, 32/32 depth.
- **Dependencies/integration:** Include snippet.
- **Risks/study notes:** Broad input acceptance can increase ambiguity in graph negotiation if multiple SRC profiles coexist.

### `sources/multimedia/sof/tools/topology/topology2/include/components/src_lite.conf`
- **Purpose/role:** Lightweight SRC variant template.
- **Key symbols/config:** Same `rate_in/rate_out` attributes as SRC; default type `"src"` but different UUID from full SRC.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`; mandatory pins/formats.
- **Risks/study notes:** Same `type` as full SRC but different UUID may affect module selection/resource expectations.

### `sources/multimedia/sof/tools/topology/topology2/include/components/stft_process.conf`
- **Purpose/role:** STFT processing effect widget template.
- **Key symbols/config:** Standard mandatory pins/formats and fixed UUID/type.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** FFT size/window/control data not defined here; must trace external bytes/config hooks.

### `sources/multimedia/sof/tools/topology/topology2/include/components/tdfb.conf`
- **Purpose/role:** Time-domain beamformer effect with switches and directional enums.
- **Key symbols/config:** Two switch mixers (`259`) and two enums (`257`) listing angles `-90..90`; mandatory pins/formats.
- **Dependencies/integration:** Includes `controls/mixer.conf`, `controls/enum.conf`, `widget-common.conf`.
- **Risks/study notes:** Enum text names differ (`tdfb_enum_plus_minus_90_text` vs `mytext`), so control naming consistency should be checked in userspace.

### `sources/multimedia/sof/tools/topology/topology2/include/components/template_comp.conf`
- **Purpose/role:** Template/example effect component skeleton.
- **Key symbols/config:** Standard scaffold + one switch mixer control (`259`), default UUID/type.
- **Dependencies/integration:** Includes `controls/mixer.conf` + `widget-common.conf`.
- **Risks/study notes:** Intended as starter template; production use requires replacing UUID/control semantics to avoid collisions.

### `sources/multimedia/sof/tools/topology/topology2/include/components/virtual.conf`
- **Purpose/role:** Virtual/non-processing widget class for graph endpoints or routing markers.
- **Key symbols/config:** Constructor by `name`; mandatory `type` constrained to `out_drv|input|output`; unique by `instance`.
- **Dependencies/integration:** Self-contained (does not include `widget-common.conf`); default `no_pm="true"`.
- **Risks/study notes:** Minimal schema means missing UUID/type-tokenization by design; ensure tooling/userspace treats virtual nodes specially.

### `sources/multimedia/sof/tools/topology/topology2/include/components/volume.conf`
- **Purpose/role:** Generic PGA/volume widget with ramp semantics and mixer controls.
- **Key symbols/config:** `ramp_step_type` mapping (`linear/log/...`), `ramp_step_ms`, volume control (`256`) and mute switch (`259`).
- **Dependencies/integration:** Includes `controls/mixer.conf` + `widget-common.conf`; constructor `index+instance`.
- **Risks/study notes:** `get/put` for mute are quoted strings here while others use integers; confirm parser tolerates both representations.

### `sources/multimedia/sof/tools/topology/topology2/include/components/widget-common.conf`
- **Purpose/role:** Shared attribute library for most widgets (core schema and defaults).
- **Key symbols/config:** Defines common attrs (`instance`, `no_pm`, `type`, `stream_name`, `format`, pin/format counts, `uuid`, scheduler/domain/memory requirement tokens) plus defaults for kcontrol naming and memory requirements.
- **Dependencies/integration:** Included by nearly all component class files; establishes token mappings (`comp.word/string/bool/uuid`) and allowed `format` values.
- **Risks/study notes:** Global defaults (`stack/interim/lifetime/shared`) may be suboptimal per module; tuning these is key for resource-constrained platforms.

### `sources/multimedia/sof/tools/topology/topology2/include/components/wov.conf`
- **Purpose/role:** Generic wake-on-voice widget class with UUID-keyed init blob and bytes control.
- **Key symbols/config:** Mandatory UUID and format counts; `cpc`, `is_pages`; bytes control `wov_init` with `get 258`, no put, and `IncludeByKey.WOV_UUID` data.
- **Dependencies/integration:** Includes `widget-common.conf`; constructor `index+instance`; relies on external `WOV_UUID` definition at top-level.
- **Risks/study notes:** Default has `num_output_pins=0` (source-less inference/trigger role), so routing expectations differ from normal effect nodes; ensure UUID key exists or init blob will be missing.

