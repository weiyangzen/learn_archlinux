# Research: sources/multimedia/sof/tools/topology/topology1/sof/pipe-rtnr-google-rtc-audio-processing-capture.m4

Source group: `group-026192-538337b9137e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-amp-ref-capture.m4`
- **Purpose/role:** Smart-amp feedback capture demux pipeline: splits capture stream into user-space echo-reference PCM and smart-amp feedback path (`W_MUXDEMUX`, `PIPELINE_DEMUX_*`, `PIPELINE_SINK_*`).
- **Key symbols/config/deps:** Hard requires `SMART_*` macros (`*_CHANNELS`, `*_PPL_ID`, `*_CH_NUM`), builds `FB_CHMAP`/`REF_CHMAP`, defines `DEMUX_priv` bytes aligned to `sof_mux_config`; depends on `muxdemux.m4`, `bytecontrol.m4`, `pcm.m4`, `buffer.m4`.
- **Risks/study notes:** Mis-set channel counts/maps will silently misroute feedback/reference; PCM caps fixed at 48k and `SMART_REF_CH_NUM`, so verify upstream topology/channel contracts.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-asrc-capture.m4`
- **Purpose/role:** Capture pipeline with ASRC between DAI sink and host PCM.
- **Key symbols/config/deps:** `SOF_TKN_ASRC_RATE_IN`, async mode `1`, op mode `1`; `W_ASRC(0, ..., 3, DAI_PERIODS, ...)`; depends on `asrc.m4`, `pipeline.m4`, `dai.m4`.
- **Risks/study notes:** Buffer sizing ties to `PCM_MAX_RATE`; ensure `PIPELINE_RATE` and DAI clock domain assumptions match async capture intent.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-asrc-playback.m4`
- **Purpose/role:** Playback pipeline with ASRC from host to DAI.
- **Key symbols/config/deps:** `SOF_TKN_ASRC_RATE_OUT`, async mode `0`, op mode `0`; `W_ASRC(..., DAI_PERIODS, 2, ...)`; source exported as `PIPELINE_SOURCE_*`.
- **Risks/study notes:** Token mismatch vs actual stream direction/rate can cause conversion artifacts or scheduling mismatch.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-asrc-volume-capture.m4`
- **Purpose/role:** Capture chain `DAI -> PGA -> ASRC -> host` with capture volume control.
- **Key symbols/config/deps:** `Master Capture Volume` mixer + PGA ramp tokens, ASRC async capture tokens; components `W_PGA`, `W_ASRC`.
- **Risks/study notes:** Gain staging before rate conversion can amplify noise/clipping; validate PGA TLV range and ASRC latency budget.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-asrc-volume-playback.m4`
- **Purpose/role:** Playback chain `host -> ASRC -> PGA -> DAI`.
- **Key symbols/config/deps:** `Master Playback Volume`, ASRC async mode `1` with operation mode `0`; buffers split host/host/DAI.
- **Risks/study notes:** Asynchronous playback + volume ramp (`type 2`, 20 ms) may need tuning for pop suppression and drift behavior.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-codec-adapter-capture.m4`
- **Purpose/role:** Capture pipeline inserting generic codec adapter component before DAI sink.
- **Key symbols/config/deps:** Defines setup bytes control (`CA_SETUP_*`) and passes it to `W_CODEC_ADAPTER`; optional `CA_SCHEDULE_CORE`.
- **Risks/study notes:** Default setup blob is header-only; real codec requires valid TLV params or adapter does no useful transform.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-codec-adapter-playback.m4`
- **Purpose/role:** Playback counterpart of codec-adapter capture.
- **Key symbols/config/deps:** Same `CA_SETUP_*` flow, `W_PCM_PLAYBACK(..., DAI_PERIODS, ...)`, source at DAI-side buffer.
- **Risks/study notes:** Scheduling core override can desync with rest of path; confirm codec adapter expected I/O format (`PIPELINE_FORMAT` vs `DAI_FORMAT` in buffers).

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-crossover-playback.m4`
- **Purpose/role:** Playback crossover filter stage with control-bytes tunable coefficients.
- **Key symbols/config/deps:** `PIPELINE_FILTER1` default `crossover_coef_default.m4`, `W_CROSSOVER`, control max 1024 bytes.
- **Risks/study notes:** Crossover output routing depends on downstream multi-pipeline wiring (commented split); verify channel/band mapping externally.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-ctc-playback.m4`
- **Purpose/role:** Playback with Google CTC audio processing block plus enable switch.
- **Key symbols/config/deps:** `DEF_CTC_BYTES` bytes control (max 4244), `DEF_CTC_SWITCH` mixer switch, default coef include.
- **Risks/study notes:** Large opaque config blob is critical; wrong blob or switch state gives no/incorrect processing.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-dai-capture.m4`
- **Purpose/role:** Minimal DAI capture connector pipeline (`DAI_BUF -> N_DAI_IN`).
- **Key symbols/config/deps:** `W_DAI_IN`, `W_PIPELINE(N_DAI_IN, ...)`, exports `PIPELINE_SCHED_COMP_*`.
- **Risks/study notes:** Pure connector; correctness depends on external buffer/node binding and DAI params.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-dai-endpoint.m4`
- **Purpose/role:** Endpoint-only buffer wrapper for DAI sink/source linking.
- **Key symbols/config/deps:** Single `W_BUFFER(0, ... PLATFORM_PASS_MEM_CAP)`; exports `PIPELINE_SOURCE_*`.
- **Risks/study notes:** No graph/component means it must be composed by parent topology; easy to miswire if assumptions differ.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-dai-playback.m4`
- **Purpose/role:** Minimal DAI playback connector pipeline (`N_DAI_OUT <- DAI_BUF`).
- **Key symbols/config/deps:** `W_DAI_OUT`, `W_PIPELINE(N_DAI_OUT, ...)`, exports `PIPELINE_PLAYBACK_SCHED_COMP_*`.
- **Risks/study notes:** Connector-only; validate DAI format/period alignment upstream.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-dai-sched-playback.m4`
- **Purpose/role:** DAI playback connector using externally supplied `SCHED_COMP` as pipeline scheduler component.
- **Key symbols/config/deps:** `W_PIPELINE(SCHED_COMP, ...)` instead of `N_DAI_OUT`.
- **Risks/study notes:** Useful for custom scheduling chains; risk is undefined/incorrect `SCHED_COMP` symbol at integration time.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-dcblock-capture.m4`
- **Purpose/role:** Capture pipeline with DC-block filter.
- **Key symbols/config/deps:** Includes default `dcblock_coef_default.m4`; bytes control max explicitly set to 156 due IPC header size requirements.
- **Risks/study notes:** Max <156 causes topology load failure (documented); good reference for control-size accounting.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-dcblock-playback.m4`
- **Purpose/role:** Playback DC-block filter pipeline.
- **Key symbols/config/deps:** Same control-size rationale (156), `W_DCBLOCK`, host->dcblock->DAI path.
- **Risks/study notes:** Ensure DAI format/buffer caps align; same strict control size constraint applies.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-dcblock-volume-playback.m4`
- **Purpose/role:** Playback chain `host -> DCBLOCK -> PGA -> DAI`.
- **Key symbols/config/deps:** `Master Playback Volume` + ramp tokens, DC-block control blob.
- **Risks/study notes:** Sequential DC removal then gain is sensible; verify DAI buffer uses `DAI_FORMAT` while upstream uses `PIPELINE_FORMAT`.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-demux-eq-iir-playback.m4`
- **Purpose/role:** Playback demux then IIR EQ path for band-split use cases.
- **Key symbols/config/deps:** Demux bytes control + EQ bytes (`eq_iir_coef_bandsplit.m4` default), fixed output buffer channels `4`.
- **Risks/study notes:** Channel-count hardcoding (4) is integration-sensitive; ensure downstream DAI/channel expectations match split layout.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-detect.m4`
- **Purpose/role:** Generic keyword detector pipeline with channel selector and model/config controls.
- **Key symbols/config/deps:** `W_SELECTOR`, `W_DETECT`, controls `SELECTOR`, `Detector Config`, `Hotword Model`, virtual sink `DETECT SINK`.
- **Risks/study notes:** Model blob max is large (300000); runtime memory/IPC payload size must be supported by platform.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-drc-capture.m4`
- **Purpose/role:** Capture DRC processing pipeline.
- **Key symbols/config/deps:** `drc_coef_default.m4`, bytes control max 1024, `W_DRC`.
- **Risks/study notes:** DRC tuning blob drives behavior; validate coefficient set for capture domain, not speaker-domain.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-drc-eq-volume-demux-playback.m4`
- **Purpose/role:** Complex playback chain `multiband DRC -> EQ IIR -> PGA -> demux`.
- **Key symbols/config/deps:** Multiple controls (`MY_MULTIBAND_DRC_CTRL`, enable switch, `MY_EQIIR_CTRL`, playback volume, demux bytes), multiple component buffers.
- **Risks/study notes:** High integration complexity (many controls and stages); ordering and control naming are key for user-space tooling consistency.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-drc-playback.m4`
- **Purpose/role:** Playback DRC pipeline.
- **Key symbols/config/deps:** Uses `drc_coef_speaker_default.m4`, `W_DRC`, simple two-buffer path.
- **Risks/study notes:** Speaker-specific defaults imply output-device intent; reuse for non-speaker outputs may be wrong.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-dts-codec-eq-iir-playback.m4`
- **Purpose/role:** Playback with DTS codec adapter followed by EQ IIR.
- **Key symbols/config/deps:** Pulls codec control definitions from `dts_codec_adapter.m4`, EQ control defaults to flat filter.
- **Risks/study notes:** Chain mixes vendor codec adapter and SOF EQ; validate latency and format conversion boundaries.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-dts-codec-playback.m4`
- **Purpose/role:** Playback DTS codec adapter only.
- **Key symbols/config/deps:** `include(dts_codec_adapter.m4)` then `W_CODEC_ADAPTER`; no post-processing stage.
- **Risks/study notes:** Entire behavior depends on external DTS setup blob definitions.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-eap-playback.m4`
- **Purpose/role:** Playback EAP processing component pipeline.
- **Key symbols/config/deps:** Includes `eap_controls.m4`; `W_EAP(..., "DEF_EAP_CFG")`; PCM format constrained to `S16_LE`.
- **Risks/study notes:** Format restriction can break if upstream negotiated wider formats; check EAP config/control definitions source.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-echo-ref-dai-capture.m4`
- **Purpose/role:** DAI capture pipeline used as docking point for echo-reference feature, with no graph edges.
- **Key symbols/config/deps:** `W_DAI_IN`, `W_PIPELINE`, exports `PIPELINE_SCHED_COMP_*`.
- **Risks/study notes:** Intentionally disconnected; requires explicit connection elsewhere or it does nothing.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-eq-fir-capture.m4`
- **Purpose/role:** Capture FIR EQ pipeline.
- **Key symbols/config/deps:** `PIPELINE_FILTER2` default pass filter, bytes max 4096, `W_EQ_FIR`.
- **Risks/study notes:** `undefine` uses `MY_EQFIR_*` names while defines are `DEF_EQFIR_*` (likely macro cleanup bug/leak risk).

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-eq-fir-playback.m4`
- **Purpose/role:** Playback FIR EQ pipeline.
- **Key symbols/config/deps:** Same FIR control pattern as capture, DAI-side buffer uses `DAI_FORMAT`.
- **Risks/study notes:** Same `undefine` name mismatch as capture variant; could leave macros defined across includes.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-eq-fir-volume-capture.m4`
- **Purpose/role:** Capture chain `EQ FIR -> PGA -> host`.
- **Key symbols/config/deps:** Capture volume TLV (-50..+30 dB), FIR bytes control max 4096, separate host/DAI buffers.
- **Risks/study notes:** FIR before gain can emphasize filtered peaks; verify no clipping at high capture gain.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-eq-fir-volume-playback.m4`
- **Purpose/role:** Playback chain `EQ FIR -> PGA`.
- **Key symbols/config/deps:** Playback volume ramp tokens (`type 2`, 20 ms), FIR default pass coefficients.
- **Risks/study notes:** Typical template; ensure coefficient profile selection (`PIPELINE_FILTER2`) matches target tuning.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-eq-iir-capture.m4`
- **Purpose/role:** Capture IIR EQ pipeline (default DMIC highpass at 48k).
- **Key symbols/config/deps:** `DMICPROC_FILTER1` default `eq_iir_coef_highpass_40hz_0db_48khz.m4`, bytes max 1024.
- **Risks/study notes:** Hardcoded highpass default can alter low-frequency content unexpectedly unless overridden.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-eq-iir-codec-adapter-playback.m4`
- **Purpose/role:** Playback chain `EQ IIR -> codec adapter`.
- **Key symbols/config/deps:** Defines both codec adapter setup/runtime bytes controls (`CA_SETUP_*`, `CA_RUNTIME_*`) plus EQ bytes control.
- **Risks/study notes:** Most flexible codec-adapter template here; ensure runtime-control max (157) is sufficient for real codec params.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-eq-iir-dts-codec-playback.m4`
- **Purpose/role:** Playback chain `EQ IIR -> DTS codec adapter`.
- **Key symbols/config/deps:** DTS setup via `dts_codec_adapter.m4`, EQ flat default.
- **Risks/study notes:** Similar to generic codec-adapter variant but with DTS-specific setup; check control naming collisions in larger topologies.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-eq-iir-dts-codec-smart-amp-playback.m4`
- **Purpose/role:** Smart-amp playback chain with pre-EQ and DTS codec adapter, plus external feedback input buffer.
- **Key symbols/config/deps:** Requires `SMART_*` macros, defines smart-amp config/model controls, optional read-only get-params control for ABI >=3.17, includes DTS adapter + EQ control.
- **Risks/study notes:** Multi-branch graph (`B2` feedback input) is easy to misconnect; also exports `PIPELINE_DEMUX_*` though no muxdemux widget is created in-file.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-eq-iir-eq-fir-volume-playback.m4`
- **Purpose/role:** Playback chain `EQ IIR -> EQ FIR -> PGA`.
- **Key symbols/config/deps:** Dual filter control blobs (`PIPELINE_FILTER1/2`), playback volume control/tokens.
- **Risks/study notes:** Two EQ stages increase tuning complexity and CPU; confirm both are needed versus one optimized filter.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-eq-iir-mfcc-capture-16khz.m4`
- **Purpose/role:** 16 kHz capture path combining IIR highpass and MFCC feature extraction.
- **Key symbols/config/deps:** `DMIC16KPROC_FILTER1` highpass default, `DMIC16KPROC_FILTER2` MFCC config default; controls for MFCC params + EQ.
- **Risks/study notes:** Fixed 16 kHz PCM caps; ensure upstream/downstream voice pipeline assumes feature extraction in audio stream path.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-eq-iir-playback.m4`
- **Purpose/role:** Basic playback IIR EQ pipeline.
- **Key symbols/config/deps:** `PIPELINE_FILTER1` default flat response, control `EQIIR_CONTROLBYTES_*`.
- **Risks/study notes:** Good baseline EQ template; confirm `DAI_PERIODS` and channel limits fit target endpoint.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-eq-iir-volume-capture-16khz.m4`
- **Purpose/role:** 16 kHz capture chain `PGA -> EQ IIR`.
- **Key symbols/config/deps:** `2nd Capture Volume` control naming, optional `PGA_NAME` override, 16k highpass default filter.
- **Risks/study notes:** Naming differs from standard capture template; user-space mixer scripts must use this exact control name.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-eq-iir-volume-capture.m4`
- **Purpose/role:** 48 kHz capture chain with both volume and switch controls before IIR EQ.
- **Key symbols/config/deps:** `Capture Volume` + `Capture Switch`, PGA control list includes both; highpass default via `DMICPROC_FILTER1`.
- **Risks/study notes:** Switch defaults `"1","1"`; disabling path per-channel can surprise apps expecting linked stereo behavior.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-eq-iir-volume-playback.m4`
- **Purpose/role:** Playback chain `EQ IIR -> PGA`.
- **Key symbols/config/deps:** Standard playback volume tokens and flat EQ default.
- **Risks/study notes:** Common reusable template; validate control name collisions when multiple instances use same base labels.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-google-hotword-detect.m4`
- **Purpose/role:** Google hotword detect pipeline with selector front-end and model blob control.
- **Key symbols/config/deps:** `W_GHD`, `W_SELECTOR`, controls `SELECTOR` and `Hotword Model`, virtual detect sink.
- **Risks/study notes:** Empty default model means detection won’t work until model is loaded at runtime.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-google-rtc-audio-processing-capture.m4`
- **Purpose/role:** AEC capture pipeline with separate reference input buffer to Google RTC processing block.
- **Key symbols/config/deps:** include default config blob, control `Config`, component `W_GOOGLE_RTC_AUDIO_PROCESSING`, reference buffer symbol `N_AEC_REF_BUF`.
- **Risks/study notes:** Correct docking of reference (`B2`) is mandatory; wrong reference routing degrades/invalidates echo cancellation.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-gui-components-capture.m4`
- **Purpose/role:** Capture pipeline exposing common GUI-tunable components (volume/switch + IIR EQ).
- **Key symbols/config/deps:** Structurally near-identical to `pipe-eq-iir-volume-capture.m4`; includes controls suitable for GUI.
- **Risks/study notes:** Functional duplication raises maintenance drift risk; compare periodically with canonical capture template.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-gui-components-playback.m4`
- **Purpose/role:** Playback pipeline exposing common GUI components (EQ + volume).
- **Key symbols/config/deps:** Mirrors `pipe-eq-iir-volume-playback.m4` with GUI-oriented intent.
- **Risks/study notes:** Another near-duplicate; risk is inconsistent bug fixes/control semantics across copies.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-highpass-capture.m4`
- **Purpose/role:** Capture highpass (IIR) plus capture volume.
- **Key symbols/config/deps:** Default highpass filter `eq_iir_coef_highpass_40hz_0db_48khz`, volume ramp 400 ms.
- **Risks/study notes:** Long ramp smoother but adds responsiveness lag to gain changes.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-highpass-switch-capture.m4`
- **Purpose/role:** Highpass capture variant with both volume and switch controls.
- **Key symbols/config/deps:** Adds `Master Capture Switch` (FC register map FL/FR channels).
- **Risks/study notes:** Switch and volume in same PGA may affect UX expectations around mute semantics vs gain.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-host-codec-adapter-playback.m4`
- **Purpose/role:** Host-side playback pipeline with codec adapter and explicit media pipeline scheduler.
- **Key symbols/config/deps:** Defines both setup/runtime CA controls, `W_PIPELINE(SCHED_COMP, ... pipe_media_schedule_plat)`.
- **Risks/study notes:** More complete than plain codec-adapter playback; ensure control-bytes defaults are overridden for real codec behavior.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-host-playback.m4`
- **Purpose/role:** Minimal host playback source pipeline (PCM -> buffer).
- **Key symbols/config/deps:** Single host buffer and explicit media scheduler pipeline.
- **Risks/study notes:** Pure source leg; downstream processing must be added elsewhere.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-host-src-volume-playback.m4`
- **Purpose/role:** Host playback chain `SRC -> PGA` before handing off.
- **Key symbols/config/deps:** SRC token `SOF_TKN_SRC_RATE_OUT`, playback volume control/tokens, wide rate caps (8k–192k).
- **Risks/study notes:** Multi-rate flexibility increases test matrix; verify SRC ratio coverage and DAI constraints.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-host-volume-playback.m4`
- **Purpose/role:** Host playback chain with only volume control.
- **Key symbols/config/deps:** `Playback Volume` control and PGA ramp config; explicit media scheduler pipeline.
- **Risks/study notes:** Straightforward baseline for host gain staging.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-igonr-capture.m4`
- **Purpose/role:** Capture pipeline with Intel IGO noise reduction component.
- **Key symbols/config/deps:** Large hardcoded `IGO_NR_priv` blob, bytes max 196, `W_IGO_NR`.
- **Risks/study notes:** Opaque static blob likely algorithm/version-specific; changes require vendor parameter knowledge.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-kfbm-capture.m4`
- **Purpose/role:** Keyword buffer manager (KPBM) capture pipeline with low-power PCM registration.
- **Key symbols/config/deps:** `W_KPBM`, control `KPB`, exports both sink and source; uses `PCM_CAPTURE_LP_ADD`.
- **Risks/study notes:** Sound-trigger path semantics depend on correct LP capture registration and buffer sizing.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-kfbm-no-lp-capture.m4`
- **Purpose/role:** Same KPBM capture concept but without low-power PCM helper.
- **Key symbols/config/deps:** Uses `PCM_CAPTURE_ADD` instead of `PCM_CAPTURE_LP_ADD`.
- **Risks/study notes:** Choose this when LP path is not desired; otherwise power behavior differs from `pipe-kfbm-capture`.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-low-latency-capture-demux.m4`
- **Purpose/role:** Low-latency capture pipeline using demux component.
- **Key symbols/config/deps:** `W_MUXDEMUX(... demux mode ...)`, demux bytes control, output buffer fixed to 4 channels.
- **Risks/study notes:** Comments describe larger LL mix context not fully present in file; integration relies on external composition.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-low-latency-capture.m4`
- **Purpose/role:** Simple low-latency capture with per-PCM capture volume.
- **Key symbols/config/deps:** Control name embeds `PCM_ID`, `W_PGA` from DAI-side to host-side.
- **Risks/study notes:** `periods_min` set to 4 (different from many templates); confirm app compatibility.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-low-latency-playback.m4`
- **Purpose/role:** LL playback with per-PCM volume, mixer, and master volume to DAI.
- **Key symbols/config/deps:** `W_MIXER(0)` exported via `PIPELINE_MIXER_*`, dual PGA controls.
- **Risks/study notes:** Designed for multi-stream mixing; ensure additional inputs are actually connected to mixer externally.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-low-latency-playback_mux_tdm4ch.m4`
- **Purpose/role:** LL playback variant using mux/demux and 4-channel output buffer (TDM-style).
- **Key symbols/config/deps:** `W_MUXDEMUX(0, mux mode, 4 sink -> 2 source periods)`, output buffer channels hardcoded 4.
- **Risks/study notes:** Several commented experimental DAI config lines indicate platform-specific tuning history; validate active path only.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-mfcc-capture.m4`
- **Purpose/role:** Capture MFCC feature extraction pipeline.
- **Key symbols/config/deps:** `PIPELINE_FILTER1` default `mfcc/mfcc_config.m4`, MFCC bytes max 1024.
- **Risks/study notes:** `P_GRAPH` name is `pipe-eq-iir-capture` (likely copy-paste artifact), which may confuse tooling/logs.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-mfcc-playback.m4`
- **Purpose/role:** Playback pipeline through MFCC component.
- **Key symbols/config/deps:** Control `MFCC_CONTROLBYTES_*`; standard host->MFCC->DAI graph.
- **Risks/study notes:** MFCC on playback is atypical analytically; ensure this is intentional for test/feature extraction use.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-mixer-drc-dai-playback.m4`
- **Purpose/role:** DAI connector pipeline with upstream mixer then DRC.
- **Key symbols/config/deps:** `W_MIXER`, `W_DRC`, DAI out and scheduler; exports `PIPELINE_MIXER_*`.
- **Risks/study notes:** In `P_GRAPH`, missing comma between some `dapm(...)` entries may rely on m4 string concatenation and is brittle.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-mixer-eq-iir-eq-fir-volume-dai-playback.m4`
- **Purpose/role:** DAI connector chain `Mixer -> EQ IIR -> EQ FIR -> PGA -> DAI`.
- **Key symbols/config/deps:** Volume + both EQ byte controls and default pass filters; exported mixer handle.
- **Risks/study notes:** Same list-separator brittleness in `P_GRAPH`; also multi-stage path raises CPU/latency cost.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-mixer-eq-iir-volume-dai-playback.m4`
- **Purpose/role:** DAI connector chain `Mixer -> EQ IIR -> PGA -> DAI`.
- **Key symbols/config/deps:** Master playback volume control, EQ bytes, DAI connector and scheduler.
- **Risks/study notes:** `P_GRAPH` line separation issue appears here too; test generated topology to ensure all edges exist.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-mixer-multiband-drc-dai-playback.m4`
- **Purpose/role:** DAI connector chain `Mixer -> Multiband DRC -> DAI`.
- **Key symbols/config/deps:** `multiband_drc_coef_default.m4` control bytes, mixer export.
- **Risks/study notes:** Similar potential `P_GRAPH` separator fragility; verify output node gets connected in compiled topology.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-mixer-volume-dai-playback.m4`
- **Purpose/role:** DAI connector chain `Mixer -> Master PGA -> DAI`.
- **Key symbols/config/deps:** Standard playback volume control/tokens, mixer export and DAI scheduler wiring.
- **Risks/study notes:** Same list-formatting fragility pattern; otherwise simple LL output stage.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-multiband-drc-capture.m4`
- **Purpose/role:** Capture multiband DRC pipeline.
- **Key symbols/config/deps:** `W_MULTIBAND_DRC` with default coef blob and control max 1024.
- **Risks/study notes:** Ensure control blob matches channel layout and sample rate in target capture path.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-multiband-drc-playback.m4`
- **Purpose/role:** Playback multiband DRC pipeline.
- **Key symbols/config/deps:** Same control setup as capture, output to DAI buffer.
- **Risks/study notes:** Reuse of default multiband profile may not fit all output devices.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-mux-dai-playback.m4`
- **Purpose/role:** DAI connector with mux/demux stage before DAI output.
- **Key symbols/config/deps:** Demux bytes control, `W_MUXDEMUX(0, mux mode, 4->2 periods)`, exports `PIPELINE_MUX_*`.
- **Risks/study notes:** Channel/period conversion assumptions need alignment with producer pipelines.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-passthrough-capture-sched.m4`
- **Purpose/role:** Passthrough capture with virtual echo-ref output widget and explicit LL scheduler.
- **Key symbols/config/deps:** `VIRTUAL_WIDGET(ECHO REF ...)`, `W_PIPELINE(N_PCMC(...), ... pipe_ll_schedule_plat)`.
- **Risks/study notes:** Fixed 48 kHz caps; suited for echo-ref style paths, not generic multi-rate capture.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-passthrough-capture.m4`
- **Purpose/role:** Minimal generic capture passthrough.
- **Key symbols/config/deps:** Single buffer graph; optional `CHANNELS_MIN` override via `LOCAL_CHANNELS_MIN`.
- **Risks/study notes:** Uses `COMP_FORMAT_NAME(PIPELINE_FORMAT)` in caps (not `CAPABILITY_FORMAT_NAME`), so confirm expected macro behavior in build system.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-passthrough-playback.m4`
- **Purpose/role:** Minimal generic playback passthrough.
- **Key symbols/config/deps:** One host buffer as source; optional `CHANNELS_MIN` override defaults to 2.
- **Risks/study notes:** Also uses `COMP_FORMAT_NAME`; verify format string accepted by consumers.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-pcm-media.m4`
- **Purpose/role:** Low-power media playback pipeline `PGA -> SRC -> endpoint` with explicit `SectionPCM` block.
- **Key symbols/config/deps:** Media SRC tokens (`RATE_OUT`), playback volume control, custom PCM section generation.
- **Risks/study notes:** `P_GRAPH` list has one missing comma between two `dapm` entries; check generated graph integrity.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-pcm-mux.m4`
- **Purpose/role:** Media PCM source pipeline intended for mux-style composition (no processing stage).
- **Key symbols/config/deps:** Host playback with 8 sink periods, explicit `SectionPCM` block.
- **Risks/study notes:** Includes `muxdemux.m4`/`bytecontrol.m4` but doesn’t instantiate mux controls/components in this file.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-processing-playback.m4`
- **Purpose/role:** Preconfigured post-processing playback wrapper around codec-adapter playback template.
- **Key symbols/config/deps:** Hardcoded `CA_SETUP_CONTROLBYTES` payload, runtime bytes header, `CA_SCHEDULE_CORE=1`, `DAI_PERIODS=8`, then includes `pipe-codec-adapter-playback.m4`.
- **Risks/study notes:** Strongly opinionated defaults; easy to mismatch platform period/core expectations if reused blindly.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-rtnr-capture-16khz.m4`
- **Purpose/role:** 16 kHz RTNR capture with config bytes, runtime data blob, and enable switch.
- **Key symbols/config/deps:** Controls `DEF_RTNR_BYTES`, `DEF_RTNR_DATA_BYTES`, `DEF_RTNR_ENABLE`; PCM on `DMIC_PIPELINE_16k_CORE_ID`.
- **Risks/study notes:** `CONTROLBYTES_MAX` for primary bytes is 256; tuning payload growth may require adjustments.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-rtnr-capture.m4`
- **Purpose/role:** RTNR capture pipeline (non-16k-specialized variant).
- **Key symbols/config/deps:** Similar controls; primary bytes are read-only via `C_CONTROLBYTES_READONLY`.
- **Risks/study notes:** Read-only primary bytes prevents runtime edits of some RTNR params; tuning must go through data blob path.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-rtnr-google-rtc-audio-processing-capture.m4`
- **Purpose/role:** Combined capture chain `RTNR -> Google RTC AEC` with separate AEC reference input.
- **Key symbols/config/deps:** Merges RTNR controls and Google RTC `Config` bytes; exposes `N_AEC_REF_BUF` as buffer 3.
- **Risks/study notes:** Complex multi-input ordering and reference routing; verify both mic and ref channels are aligned in time and format.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-smart-amplifier-playback.m4`
- **Purpose/role:** Smart-amp playback component with side feedback input.
- **Key symbols/config/deps:** Requires `SMART_TX_CHANNELS`, `SMART_FB_CHANNELS`, `SMART_PB_CH_NUM`; defines smart-amp UUID, config/model controls, optional read-only get-params control.
- **Risks/study notes:** Exports `PIPELINE_DEMUX_*` though no muxdemux is created here; likely copy/paste artifact and potential integration confusion.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-src-capture.m4`
- **Purpose/role:** Capture SRC pipeline.
- **Key symbols/config/deps:** Unique per-pipeline token/data names (`MY_SRC_*`), `SOF_TKN_SRC_RATE_IN`.
- **Risks/study notes:** Ensure external rate expectations match SRC direction (capture-side conversion toward host PCM).

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-src-playback.m4`
- **Purpose/role:** Playback SRC pipeline.
- **Key symbols/config/deps:** `SOF_TKN_SRC_RATE_OUT`, host->SRC->DAI graph.
- **Risks/study notes:** Period settings (`3`) differ from many templates; check scheduling and latency impacts.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-src-volume-capture.m4`
- **Purpose/role:** Capture chain `PGA -> SRC -> host` with capture gain control.
- **Key symbols/config/deps:** `MY_PGA_*` + `MY_SRC_*` token sets, DAI period buffering at sink side.
- **Risks/study notes:** Gain before/after SRC ordering is fixed here (PGA before SRC in dataflow toward host); validate expected noise/headroom behavior.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-src-volume-playback.m4`
- **Purpose/role:** Playback chain `SRC -> PGA -> DAI`.
- **Key symbols/config/deps:** SRC rate-out config + playback volume control, wide rate caps 8k–192k.
- **Risks/study notes:** Good general-purpose template; confirm endpoint DAI actually supports negotiated rates after conversion.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-tdfb-capture-16khz.m4`
- **Purpose/role:** 16 kHz-oriented TDFB capture pipeline.
- **Key symbols/config/deps:** Uses `tdfb_defines.m4`, filter include, `tdfb_controls.m4`, component `W_TDFB`.
- **Risks/study notes:** PCM caps still use `PCM_MIN_RATE/PCM_MAX_RATE` macros (not hardcoded 16k), so final rate behavior depends on caller defines.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-tdfb-capture.m4`
- **Purpose/role:** Standard TDFB capture pipeline.
- **Key symbols/config/deps:** Same control/include structure as 16k variant, default passthrough beamformer coefficients.
- **Risks/study notes:** Requires correct control indexing/order expected by TDFB component and user-space control tools.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-tdfb-eq-iir-volume-capture-16khz.m4`
- **Purpose/role:** 16k capture chain `PGA -> EQ IIR -> TDFB`.
- **Key symbols/config/deps:** Combines TDFB control stack, capture volume/switch controls, 16k highpass filter default (`PIPELINE_FILTER2`).
- **Risks/study notes:** Multiple processing stages plus control sets increase tuning coupling; ensure intended order for beamforming vs highpass.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-tdfb-eq-iir-volume-capture.m4`
- **Purpose/role:** 48k-style capture chain `PGA -> EQ IIR -> TDFB`.
- **Key symbols/config/deps:** Similar to 16k version with 48k highpass default; note explicit comment on TDFB control index order.
- **Risks/study notes:** Control order in `W_TDFB` is contract-sensitive; reordering breaks control-to-parameter mapping.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-tdfb-playback.m4`
- **Purpose/role:** Playback pipeline through TDFB component.
- **Key symbols/config/deps:** TDFB control includes and default coeffs, standard host->TDFB->DAI layout.
- **Risks/study notes:** Beamforming on playback is unusual; validate this is intended (e.g., test harness) versus capture-only expectation.

### `sources/multimedia/sof/tools/topology/topology1/sof/pipe-tdfb-volume-capture-16khz.m4`
- **Purpose/role:** 16k capture chain `PGA -> TDFB` (no extra EQ stage).
- **Key symbols/config/deps:** TDFB control suite + capture volume/switch controls; uses optional `PGA_NAME` override.
- **Risks/study notes:** Simpler than EQ+TDFB variants; still depends on proper TDFB coefficient include and control initialization.

