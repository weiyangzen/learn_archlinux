# Research: sources/multimedia/sof/tools/topology/topology1/sof/pipe-tdfb360-eq-iir-volume-capture-16khz.m4

Source group: `group-026193-c192280fc3be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-tdfb-volume-capture.m4`
- Purpose: Capture pipeline with `TDFB` beamforming plus post-volume stage (`PCM <- Buffer <- PGA <- Buffer <- TDFB <- Buffer <- DAI`).
- Important symbols/configuration: `PIPELINE_FILTER1` default `tdfb/coef_line2_pass.m4`; controls `Capture Volume` and `Capture Switch`; PGA ramp tokens (`SOF_TKN_VOLUME_RAMP_STEP_TYPE=0`, `..._MS=250`); `PCM_CAPABILITIES` uses `CAPABILITY_FORMAT_NAME(PIPELINE_FORMAT)`.
- Dependencies: `tdfb.m4`, `tdfb_defines.m4`, `tdfb_controls.m4`, plus standard `buffer/pcm/pga/dai/pipeline` control macros.
- Integration role: Exposes `PIPELINE_SINK_<id>=N_BUFFER(2)` and `PIPELINE_PCM_<id>=TDFB Capture PCM_ID` for upstream DAI capture wiring.
- Risks: Control naming/ID conventions are macro-heavy and easy to misread; comments include explanatory text inline in macro arguments, which can confuse maintenance.
- Study notes: Compare with `pipe-tdfb360-*` variants to understand control-set differences (`tdfb_controls.m4` vs `tdfb_controls_360.m4`).

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-tdfb360-capture.m4`
- Purpose: Minimal 360-style TDFB capture pipeline without PGA/EQ (`PCM <- Buffer <- TDFB <- Buffer <- DAI`).
- Important symbols/configuration: Default filter `PIPELINE_FILTER1`; includes `tdfb_controls_360.m4`; PCM formats fixed to ``S32_LE,S24_LE,S16_LE``.
- Dependencies: `tdfb.m4`, `tdfb_defines.m4`, `tdfb_controls_360.m4`, standard topology helpers.
- Integration role: Defines capture sink at `N_BUFFER(1)` and capture PCM endpoint.
- Risks: Lacks explicit volume/switch stage, so gain/mute must be handled elsewhere.
- Study notes: Good baseline file for isolating pure TDFB behavior in topology diffs.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-tdfb360-eq-iir-volume-capture-16khz.m4`
- Purpose: 16 kHz capture path with stacked processing: `PGA -> EQ IIR -> TDFB`.
- Important symbols/configuration: `PIPELINE_FILTER1` for TDFB, `PIPELINE_FILTER2` default `eq_iir_coef_highpass_40hz_0db_16khz.m4`; EQ bytes control size `1024`; volume ramp tokens as in other capture PGAs.
- Dependencies: `tdfb_controls_360.m4`, `eq_iir.m4`, `bytecontrol/mixercontrol/enumcontrol`.
- Integration role: Provides a richer capture pipeline for keyword/voice front ends needing filtering + beamforming at fixed-rate profile.
- Risks: Header comment says “48 kHz” while filename/filter indicate 16 kHz; this mismatch can cause configuration mistakes.
- Study notes: Validate runtime `PCM_MIN_RATE/PCM_MAX_RATE` from caller context because this file itself uses generic macros there.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-tdfb360-eq-iir-volume-capture.m4`
- Purpose: 48 kHz-style capture chain with `PGA + EQ IIR + TDFB`.
- Important symbols/configuration: `PIPELINE_FILTER2` default `eq_iir_coef_highpass_40hz_0db_48khz.m4`; control ops IDs `256/259` for mixer, `258` for bytes; explicit note on TDFB control index ordering.
- Dependencies: Same macro stack as 16 kHz variant, using `tdfb_controls_360.m4`.
- Integration role: Main full-featured 360-capture template with user controls for volume/switch, EQ bytes, and TDFB parameters.
- Risks: Multiple mutable bytes controls increase ABI/config coupling risk if firmware expectations change.
- Study notes: Side-by-side with the 16 kHz file mainly differs in default EQ coefficient include and naming.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-tdfb360-playback.m4`
- Purpose: Playback pipeline applying TDFB processing (`PCM -> Buffer -> TDFB -> Buffer -> DAI`).
- Important symbols/configuration: `W_PCM_PLAYBACK`, `W_TDFB` with sink/source period inversion vs capture; `tdfb_controls_360.m4`; PCM formats fixed to `S32/S24/S16`.
- Dependencies: TDFB macro/control files plus standard playback topology includes.
- Integration role: Exposes `PIPELINE_SOURCE_<id>=N_BUFFER(1)` for DAI-side docking.
- Risks: Buffer sizing mixes `PIPELINE_FORMAT` and `DAI_FORMAT` between buffers; mismatched format assumptions can cause subtle issues.
- Study notes: Useful example of reusing capture-era TDFB controls on playback direction.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-tone.m4`
- Purpose: Internal tone generator source pipeline with optional volume/switch before connecting to an endpoint pipeline.
- Important symbols/configuration: Controls `Tone Volume`, `Tone Switch`; `W_TONE` takes switch control name; PGA ramp tokens set to slow ramp (`type 0`, `250 ms`).
- Dependencies: `tone.m4`, `pga.m4`, mixer and pipeline helpers.
- Integration role: Defines only `PIPELINE_SOURCE_<id>`; no PCM endpoint, intended as synthetic source block.
- Risks: Control names are global-looking (“Tone Volume”), so cross-pipeline uniqueness relies on `PIPELINE_ID` behavior in macros.
- Study notes: Check `W_PIPELINE(..., pipe_tone_schedule_plat)` when auditing scheduler-domain interactions.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-virtual-passthrough-playback-sched.m4`
- Purpose: Scheduled virtual playback passthrough from host PCM into a virtual widget endpoint.
- Important symbols/configuration: `VIRTUAL_WIDGET(VIRTUAL PLAYBACK PASSTHROUGH PIPELINE_ID, input, PIPELINE_ID)`; pipeline uses `SCHED_COMP`.
- Dependencies: Basic `buffer/pcm/dai/pipeline` utilities with virtual widget support from included macros.
- Integration role: Acts as frontend feeder pipeline for a separate virtual playback DAI pipeline.
- Risks: Tight coupling to exact virtual widget naming; mismatched IDs between paired virtual files breaks graph linkage.
- Study notes: Pair this with `pipe-virtual-playback-passthrough.m4` to trace full path.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-virtual-playback-passthrough.m4`
- Purpose: Backend virtual playback passthrough pipeline that defines only DAI output and scheduler.
- Important symbols/configuration: `W_DAI_OUT(...)`; `W_PIPELINE(N_DAI_OUT, ...)`; exports `PIPELINE_PLAYBACK_SCHED_COMP_<id>`.
- Dependencies: `dai.m4`, `pipeline.m4`, `utils.m4`.
- Integration role: Dock target for virtual playback frontend, with no internal graph connections.
- Risks: Minimal file depends heavily on external orchestration; missing/incorrect external links produce silent no-audio paths.
- Study notes: This is a topology “anchor” template, not a complete stream pipeline.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-vol-kfbm-capture.m4`
- Purpose: Capture with PGA plus `KPBM` buffering/branching for sound-trigger use (`PCM <- KPBM <- PGA <- DAI`, plus side output).
- Important symbols/configuration: `C_CONTROLBYTES(KPB...)` with max `304` and large `KPB_priv` blob; `KWD Capture Volume`; `PCM_CAPTURE_LP_ADD(...)` and fixed `16000` capabilities.
- Dependencies: `kpbm.m4`, `pga.m4`, `bytecontrol.m4`, `pcm.m4`, pipeline helpers.
- Integration role: Exposes both `PIPELINE_SINK_<id>` and `PIPELINE_SOURCE_<id>=N_KPBM(...)`, enabling main capture and auxiliary consumers.
- Risks: Binary `KPB_priv` payload is opaque and fragile; filename says `kfbm` while macros use `KPBM`, which is easy to confuse.
- Study notes: Key file for low-power/sound-trigger topology patterns and multi-consumer capture routing.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-volume-capture-16khz.m4`
- Purpose: Temporary fixed-rate 16 kHz capture with PGA volume.
- Important symbols/configuration: Single control `Master Capture Volume`; fixed `PCM_CAPABILITIES` rate `16000..16000`; PGA ramp tokens generated via per-pipeline defs.
- Dependencies: Standard capture stack (`pga`, `pcm`, `buffer`, `pipeline`).
- Integration role: Simple capture frontend for firmware paths that cannot yet refine arbitrary sample rates.
- Risks: Marked temporary; long-term compatibility risk if other files assume full rate range.
- Study notes: Compare with generic `pipe-volume-capture.m4` to see what the fixed-rate workaround changed.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-volume-capture-sched.m4`
- Purpose: Capture volume pipeline with explicit scheduler component and virtual echo-reference output widget.
- Important symbols/configuration: `VIRTUAL_WIDGET(ECHO REF PIPELINE_ID, out_drv, PIPELINE_ID)` and `W_PIPELINE(SCHED_COMP, ...)`; fixed `48000` capabilities.
- Dependencies: Standard capture/volume macros and virtual widget support.
- Integration role: Supplies a schedulable capture path that can also feed echo-reference consumers.
- Risks: Uses `W_PGA` variant without explicit config blob unlike sibling files; behavior depends on macro default semantics.
- Study notes: Useful reference for attaching virtual outputs to an otherwise normal capture chain.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-volume-capture.m4`
- Purpose: Generic passthrough capture with PGA volume.
- Important symbols/configuration: `capture_pga_tokens/conf`; optional `CHANNELS_MIN` override via `LOCAL_CHANNELS_MIN`; variable-rate capabilities via `PCM_MIN_RATE/PCM_MAX_RATE`.
- Dependencies: Standard `pga`, `pcm`, `buffer`, `pipeline`, `mixercontrol`.
- Integration role: Baseline capture template used broadly for simple mic/line-in paths.
- Risks: `LOCAL_CHANNELS_MIN` macro is defined conditionally but not undefined at end; potential macro leakage if include order is unusual.
- Study notes: Good canonical file for understanding SOF capture plumbing and per-pipeline control naming.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-volume-demux-playback.m4`
- Purpose: Playback chain with volume then demux to fan out downstream outputs.
- Important symbols/configuration: Demux bytes control `DEMUX<id>` max `304`; volume ramp tuned for faster playback behavior (`type 2`, `20 ms`); exports `PIPELINE_DEMUX_<id>`.
- Dependencies: `muxdemux.m4`, `pga.m4`, mixer/byte controls, PCM/buffer helpers.
- Integration role: Acts as split point where one playback stream can route into multiple DAI/backend paths.
- Risks: Demux control blob schema is implicit; wrong byte payload can misroute channels.
- Study notes: Central file for understanding multi-endpoint playback routing in topology1 templates.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-volume-playback.m4`
- Purpose: Baseline low-latency playback passthrough with volume stage.
- Important symbols/configuration: `Master Playback Volume`; PGA ramp `type 2`, `20 ms`; optional `CHANNELS_MIN` override similar to capture counterpart.
- Dependencies: Standard playback macros (`pcm`, `pga`, `dai`, `buffer`, `pipeline`).
- Integration role: Common template for host-to-DAI playback with user gain control.
- Risks: Buffer sizes depend on both `PIPELINE_FORMAT` and `DAI_FORMAT`; format mismatch debugging can be non-obvious.
- Study notes: Reference implementation for simplest controllable playback path.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-volume-switch-capture.m4`
- Purpose: Capture path with both volume and switch controls on one PGA component.
- Important symbols/configuration: `Master Capture Volume` and `Master Capture Switch`; switch uses channel list via `KCONTROL_CHANNEL(FL/FR, 2, ...)`.
- Dependencies: Standard capture + mixer topology includes.
- Integration role: Adds explicit mute/unmute semantics absent from plain volume-capture templates.
- Risks: Switch and volume share component control path; UI/control-plane ordering assumptions may matter in some integrations.
- Study notes: Compare control wiring list in `W_PGA(..., "Volume", "Switch")` to similar TDFB variants.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-waves-codec-ctc-playback.m4`
- Purpose: Playback chain combining Waves codec adapter and Google CTC post-processing.
- Important symbols/configuration: Requires `ENDPOINT_NAME`; defines Waves UUID (`waves_codec_uuid`); setup bytes control (`max 8192`), CTC bytes (`max 4244`), CTC enable switch; optional `CA_SCHEDULE_CORE`.
- Dependencies: `codec_adapter.m4`, `google_ctc_audio_processing.m4`, default CTC coefficients include, plus common PCM/buffer/pipeline controls.
- Integration role: Advanced vendor + speech-processing playback pipeline for endpoint-specific tuning.
- Risks: Large opaque control blobs and strict endpoint naming increase integration fragility; multiple control namespaces can collide if naming macros change.
- Study notes: Good example of chaining two processing components with independent control planes.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-waves-codec-demux-playback.m4`
- Purpose: Waves codec + volume + demux playback fan-out pipeline.
- Important symbols/configuration: Requires `ENDPOINT_NAME`; setup bytes control `SETUP_PARAMS_NAME`; demux bytes control; playback volume with fast ramp (`2/20ms`).
- Dependencies: `codec_adapter.m4`, `muxdemux.m4`, control macros, and standard playback includes.
- Integration role: Endpoint-tuned post-processing followed by routing split to multiple downstream sinks.
- Risks: Multi-stage chain increases latency/resource footprint; comment text and graph naming around stages are slightly inconsistent, raising maintenance confusion.
- Study notes: Tracks similar structure to non-Waves demux file, with codec adapter inserted upstream.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-waves-codec-playback.m4`
- Purpose: Thin wrapper configuring Waves codec adapter playback through shared include.
- Important symbols/configuration: Requires `ENDPOINT_NAME`; defines Waves setup bytes constants, UUID, and `CA_SCHEDULE_CORE=0`; includes `sof/pipe-codec-adapter-playback.m4`.
- Dependencies: Relies primarily on downstream included template for actual graph/component creation.
- Integration role: Centralizes Waves-specific constants while delegating pipeline construction.
- Risks: Indirect include hides effective topology unless the included file is inspected; debugging requires chasing macro expansion.
- Study notes: Treat as parameterization layer rather than standalone topology definition.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-waves-demux-eq-iir-playback.m4`
- Purpose: Playback with Waves codec, demux split, and EQ IIR stage.
- Important symbols/configuration: Requires `ENDPOINT_NAME`; setup bytes and demux bytes controls; EQ bytes control from `PIPELINE_FILTER1` default `eq_iir_coef_bandsplit.m4`; last buffer uses fixed channel count `4`.
- Dependencies: `codec_adapter.m4`, `muxdemux.m4`, `eq_iir.m4`, `bytecontrol.m4`, standard helpers.
- Integration role: Band-splitting/routed speaker playback processing path.
- Risks: Hard-coded `4` channels in `W_BUFFER(3)` can diverge from `PIPELINE_CHANNELS`; likely intentional for split bands but easy to misconfigure.
- Study notes: Important file for channel-expansion use cases and custom EQ coefficient injection points.

### `sources/multimedia/sof/tools/topology/topology1/sof/tokens.m4`
- Purpose: Defines global SOF vendor token ID registry used by topology macros for component/config serialization.
- Important symbols/configuration: Token sections include buffer (`100+`), scheduler (`200+`), volume (`250+`), SRC/ASRC, component (`400+`), platform-specific blocks (Intel SSP/DMIC/HDA/ALH, Mediatek AFE, AMD ACP, NXP SAI/ESAI/MICFIL), stream/LED, etc.
- Dependencies: Consumed by many macro files (`W_VENDORTUPLES`, component builders); comments mention ABI-retired tokens.
- Integration role: Contract layer between topology text and firmware parser; token stability is critical.
- Risks: Token ID reuse or accidental edits would break ABI compatibility across firmware/userspace.
- Study notes: Use this as authoritative map when decoding `SOF_TKN_*` values in other `.m4` pipeline files.

