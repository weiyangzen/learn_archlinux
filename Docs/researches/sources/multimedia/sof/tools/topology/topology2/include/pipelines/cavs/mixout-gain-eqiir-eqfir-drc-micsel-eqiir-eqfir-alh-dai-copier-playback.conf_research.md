# Research: sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-eqiir-eqfir-drc-micsel-eqiir-eqfir-alh-dai-copier-playback.conf

Source group: `group-026221-52f8adad0cbe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/compr-playback.conf`
- **Purpose:** FE playback pipeline for compressed streams, ending in `mixin`.
- **Key symbols/config:** `Class.Pipeline."compr-playback"`, `direction="playback"`, `dynamic_pipeline=1`, `time_domain="timer"`, low-power `pipeline.lp_mode=1`, `host-copier` deep buffer via `$COMPR_DEEPBUFFER_MS`, `decoder` in `scheduler_domain "DP"`.
- **Dependencies:** `host-copier`, `module-copier`, `decoder`, `src`, `micsel`, `gain`, `mixin`, shared format includes, `pipeline-common.conf`.
- **Integration role:** Chain is `decoder -> module-copier -> src -> micsel -> gain -> mixin`; meant as a reusable FE template instantiated by index.
- **Risks/study notes:** Format constraints are mostly delegated to included component defaults; check `decoder`/`src` compatibility and deep-buffer latency impact for low-power playback.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/dai-copier-be.conf`
- **Purpose:** Minimal BE DAI ingress pipeline with copier stages.
- **Key symbols/config:** `dai-copier` uses `type dai_in`, supports 3 format variants including 4ch `3.1` and 24-bit-valid-in-32 container (`out_fmt_cfg` formula); pipeline `lp_mode=0`.
- **Dependencies:** `dai-copier`, `pipeline`, shared input/output format includes; defines `module-copier."2"` widget.
- **Integration role:** Backend gateway for DAI data normalization/forwarding toward next component(s).
- **Risks/study notes:** File does not include `components/module-copier.conf` but declares `module-copier."2"`; verify whether this is pulled transitively by `pipeline-common.conf` or this is a missing include.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/dai-copier-eqiir-module-copier-capture.conf`
- **Purpose:** BE capture path with EQIIR processing and module-copier handoff.
- **Key symbols/config:** `direction="capture"`, `dai-copier type dai_out`, 2-format support (2ch + 4ch `3.1`) kept through `eqiir` and `module-copier`.
- **Dependencies:** `dai-copier`, `eqiir`, `pipeline`, `bytes` control include.
- **Integration role:** Processing route explicitly adds `eqiir -> module-copier`; likely upstream connection into `eqiir`.
- **Risks/study notes:** Only one explicit route is present; confirm automatic default links for `dai-copier -> eqiir` in this topology system.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/dai-copier-gain-eqiir-module-copier-capture.conf`
- **Purpose:** BE capture pipeline with gain + IIR EQ before module handoff.
- **Key symbols/config:** `direction capture`, 2-format matrices across `dai-copier`, `gain`, `eqiir`, `module-copier`; routes define `gain -> eqiir -> module-copier`.
- **Dependencies:** `dai-copier`, `gain`, `eqiir`, `pipeline`, `bytes`.
- **Integration role:** Adds volume/control stage before EQ in capture chain.
- **Risks/study notes:** As in similar files, explicit route from `dai-copier` to `gain` is absent; verify whether implicit graph linking handles this.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/dai-copier-gain-mixin-capture.conf`
- **Purpose:** BE capture pipeline that converts DAI capture into `mixin` feed via gain.
- **Key symbols/config:** Fixed 32-bit formats (“copier only supports one format based on mixin/mixout requirements”), `node_type $HDA_LINK_INPUT_CLASS`, route `gain -> mixin`.
- **Dependencies:** `dai-copier`, `gain`, `mixin`, `pipeline`.
- **Integration role:** Bridge from DAI capture domain into mixing graph.
- **Risks/study notes:** Hard-coded format assumptions (32-bit/48k stereo comment) limit flexibility; check if channel/rate negotiation is intentionally constrained.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/dai-copier-gain-module-copier-capture.conf`
- **Purpose:** BE capture pipeline with gain then module-copier output.
- **Key symbols/config:** Single format path (32/32), route `gain -> module-copier`, `direction capture`.
- **Dependencies:** `dai-copier`, `gain`, `pipeline`; plus declared `module-copier`.
- **Integration role:** Simple captured-audio conditioning before forwarding.
- **Risks/study notes:** Missing explicit include for `module-copier.conf`; validate resolution path.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/dai-kpb-be.conf`
- **Purpose:** BE pipeline for KPB (keyword/keep-alive buffering style) using DAI input.
- **Key symbols/config:** `dai-copier type dai_in` supports 2ch/4ch/24-valid; `kpb` fixed to `16000` Hz for both input/output variants; route from `dai-copier.DMIC.$index.1` to `kpb`.
- **Dependencies:** `dai-copier`, `kpb`, `pipeline`.
- **Integration role:** Specialized backend preprocessing/buffering branch for DMIC data.
- **Risks/study notes:** Route source uses named instance `DMIC`; ensure matching instance naming in caller topology.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/deepbuffer-capture.conf`
- **Purpose:** FE capture with deep-buffer host copier.
- **Key symbols/config:** `host-copier type aif_out`, `deep_buffer_dma_ms=$DEEPBUFFER_FW_DMA_MS`, input fixed 32-bit, output supports 16/24/32 valid depths for 2ch and 4ch, `lp_mode=1`.
- **Dependencies:** `host-copier`, `pipeline`, format includes.
- **Integration role:** Host-facing capture endpoint tuned for deep buffering / low-power behavior.
- **Risks/study notes:** Deep buffering can increase capture latency; verify acceptable for use case vs. normal gateway capture.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/deepbuffer-playback.conf`
- **Purpose:** FE playback with deep-buffer host ingress then gain+mixin.
- **Key symbols/config:** Host input formats `16/16`, `32/24`, `32/32`; normalized to output `32/32`; `deep_buffer_dma_ms=$DEEPBUFFER_FW_DMA_MS`; route `gain -> mixin`; `lp_mode=1`.
- **Dependencies:** `host-copier`, `gain`, `mixin`, `pipeline`.
- **Integration role:** Buffered playback feeder into mixer domain.
- **Risks/study notes:** Forced conversion to `32/32` may affect CPU/power; deep buffer trades responsiveness for power stability.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/gain-copier-capture.conf`
- **Purpose:** Capture pipeline with gain control before host copy.
- **Key symbols/config:** `direction capture`, gain supports 16-bit and 32-bit paths; host copier outputs three formats (32/32,16/16,32/24); explicit route `module-copier -> gain`.
- **Dependencies:** `host-copier`, `gain`, `pipeline`; declares `module-copier`.
- **Integration role:** Mid-capture volume stage plus format adaptation for host.
- **Risks/study notes:** `module-copier."2"` is used but not included directly; verify include chain.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/gain-module-copier.conf`
- **Purpose:** Mid-stream reusable gain + module-copier block.
- **Key symbols/config:** `direction` is mandatory attribute (not fixed), format pairs 16/16 and 32/32, route `gain -> module-copier`.
- **Dependencies:** `gain`, `pipeline`; declares `module-copier`.
- **Integration role:** Generic inline processing segment insertable in capture or playback graphs.
- **Risks/study notes:** Missing explicit `module-copier.conf` include; confirm availability from shared includes.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/google-rtc-aec-capture.conf`
- **Purpose:** Capture pipeline wrapping Google RTC AEC with copier format bridges.
- **Key symbols/config:** `module-copier.1` converts 32-bit input to 16-bit for AEC; `module-copier.2` converts AEC 16-bit output back to 32-bit; supports 2ch and 4ch variants; routes `copier1 -> google-rtc-aec -> copier2`.
- **Dependencies:** `google-rtc-aec`, `module-copier` (declared), `pipeline`, format includes, `bytes`.
- **Integration role:** Echo cancellation processing island integrated into capture path.
- **Risks/study notes:** Precision round-trip (32→16→32) is intentional but lossy; verify SNR impact and that host format expectations match post-AEC output.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/highpass-capture-be.conf`
- **Purpose:** BE capture pipeline applying fixed high-pass EQ.
- **Key symbols/config:** `dai-copier type dai_in`, `eqiir` with `Object.Control.bytes` include `highpass_40hz_0db_48khz.conf`, single 32/32 format.
- **Dependencies:** `dai-copier`, `eqiir`, `pipeline`, `bytes`.
- **Integration role:** Lightweight anti-rumble filtering on capture backend.
- **Risks/study notes:** Fixed preset at 40 Hz may not suit all mics/use-cases; check if runtime control selection exists elsewhere.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/host-copier-gain-mixin-playback.conf`
- **Purpose:** Standard FE playback path: host ingress -> gain -> mixin.
- **Key symbols/config:** Host accepts 16/16, 32/32, 32/24; output normalized to 32/32; explicit route `gain -> mixin`.
- **Dependencies:** `host-copier`, `gain`, `mixin`, `pipeline`.
- **Integration role:** Common playback frontend template.
- **Risks/study notes:** No SRC stage; assumes host stream rate already compatible with downstream.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/host-copier-gain-src-mixin-playback.conf`
- **Purpose:** FE playback with gain plus sample-rate conversion before mixin.
- **Key symbols/config:** Uses include presets `src_format_sxx_to_s32_convert` (host), `src_format_s32_passthrough` (gain), `src_format_s32_convert_to_48k` (`src` with `rate_out=48000`); routes `gain -> src -> mixin`.
- **Dependencies:** `host-copier`, `gain`, `src`, `mixin`, `pipeline`.
- **Integration role:** Rate-normalizing playback frontend for mixed downstream graphs fixed at 48k.
- **Risks/study notes:** SRC quality/cost tied to included presets; verify preset behavior for high-rate input.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/host-copier-micsel-gain-mixin-playback.conf`
- **Purpose:** FE playback path with multichannel-to-stereo selection before gain/mixin.
- **Key symbols/config:** `host-copier` accepts broad channel/bit-depth matrix (1/2/3/4/5/6/8 channels across 16, 24-in-32, 32); outputs 32-bit same channel counts; `micsel` reduces to stereo 32/32; routes `micsel -> gain -> mixin`.
- **Dependencies:** `host-copier`, `micsel`, `gain`, `mixin`, `pipeline`.
- **Integration role:** Downmix/channel-select frontend for varied host playback content.
- **Risks/study notes:** Large format matrix increases validation surface; ensure channel maps are correct for each config.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/host-gateway-capture.conf`
- **Purpose:** Simple host capture gateway.
- **Key symbols/config:** Host copier input always 32-bit (2ch + 4ch variants), output exposes 16/24/32 for both 2ch/4ch, `direction capture`.
- **Dependencies:** `host-copier`, `pipeline`, shared format includes.
- **Integration role:** Generic FE capture egress to host PCM.
- **Risks/study notes:** No processing stages; quality/features depend entirely on upstream pipeline.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/host-gateway-playback.conf`
- **Purpose:** Simple host playback gateway.
- **Key symbols/config:** Host input supports 16/16, 32/24, 32/32; output always 32/32.
- **Dependencies:** `host-copier`, `pipeline`, shared format includes.
- **Integration role:** Generic FE playback ingress from host to internal graph.
- **Risks/study notes:** No gain/SRC; this is a pure format gateway.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/host-gateway-src-mfcc-capture.conf`
- **Purpose:** Capture path that resamples to 16 kHz and computes MFCC features before host output.
- **Key symbols/config:** `src` accepts 48/96/192 kHz 32-bit, outputs 16 kHz 32-bit; `mfcc` fixed 16 kHz 32-bit; host-copier fixed 16 kHz 32-bit; route `src -> mfcc`.
- **Dependencies:** `src`, `mfcc`, `host-copier`, `pipeline`.
- **Integration role:** ML feature extraction capture frontend.
- **Risks/study notes:** Explicit route to host copier is not shown; confirm implicit linkage from `mfcc` to host-copier or additional external route.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/host-gateway-tdfb-drc-capture.conf`
- **Purpose:** Extended host capture pipeline adding beamforming (`tdfb`) and DRC atop `host-gateway-capture`.
- **Key symbols/config:** Uses `SubTreeCopy.baseclass` from `Class.Pipeline.host-gateway-capture`; adds configurable `tdfb` and `drc` `bytes` controls via `IncludeByKey` maps; route `tdfb -> drc`.
- **Dependencies:** Base pipeline include, `tdfb`, `drc`, multiple preset confs.
- **Integration role:** Reusable extension pattern for microphone enhancement chain.
- **Risks/study notes:** Correct insertion point relative to inherited host-copier route is not explicit here; inspect merged topology output to validate ordering.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/io-gateway-capture.conf`
- **Purpose:** Minimal BE DAI capture passthrough gateway.
- **Key symbols/config:** `dai-copier type dai_in`, single 32/32 format, `direction capture`, `dynamic_pipeline=1`.
- **Dependencies:** `dai-copier`, `pipeline`, format includes.
- **Integration role:** Lowest-complexity backend capture endpoint.
- **Risks/study notes:** No format flexibility; upstream/downstream must match 32-bit path.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/io-gateway.conf`
- **Purpose:** Generic backend DAI gateway (direction supplied by instantiation).
- **Key symbols/config:** `dai-copier type dai_in`, 3 format variants including 4ch 3.1 and 24-valid-in-32 with explicit `out_fmt_cfg`.
- **Dependencies:** `dai-copier`, `pipeline`, format includes.
- **Integration role:** Core BE adapter class for common DAI transport combinations.
- **Risks/study notes:** Because `direction` is not fixed here, callers must set it correctly to avoid graph misuse.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-aria-gain-mixin-playback.conf`
- **Purpose:** BE playback chain with ARIA processing between mixout and gain/mixin.
- **Key symbols/config:** Widgets: `mixout -> aria -> gain -> mixin`; gain fixed 32/32 path.
- **Dependencies:** `mixout`, `aria`, `gain`, `mixin`, `pipeline`.
- **Integration role:** Adds proprietary ARIA effect stage in speaker/playback backend.
- **Risks/study notes:** `mixin.1 {}` style is used while other files use quoted names; check parser tolerance/consistency.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-dai-copier-playback.conf`
- **Purpose:** BE playback from `mixout` directly to DAI copier.
- **Key symbols/config:** Single 32/32 format path for copier, `direction playback`.
- **Dependencies:** `mixout`, `dai-copier`, `pipeline`.
- **Integration role:** Simplest speaker/back-end sink path.
- **Risks/study notes:** Hard-coded format based on mixin/mixout assumptions; unsuitable if wider format negotiation is needed.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-alh-dai-copier-playback.conf`
- **Purpose:** BE playback path using ALH DAI copier plus gain.
- **Key symbols/config:** `alh-copier type dai_in`, MSB integer sample type with computed fmt cfg; route only `mixout -> gain` (no explicit route to ALH copier).
- **Dependencies:** `alh-dai-copier`, `mixout`, `gain`, `pipeline`.
- **Integration role:** SoundWire/ALH-style backend sink pipeline variant.
- **Risks/study notes:** Missing explicit `gain -> alh-copier` route in this file; verify implicit linkage or inherited defaults.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-ctc-alh-dai-copier-playback.conf`
- **Purpose:** Extends ALH gain pipeline with CTC processing.
- **Key symbols/config:** `SubTreeCopy` from `mixout-gain-alh-dai-copier-playback`; adds `ctc."1"` and route `gain -> ctc`.
- **Dependencies:** Base ALH pipeline, `ctc`, `efx-default.conf`.
- **Integration role:** Inserts CTC stage into ALH playback path.
- **Risks/study notes:** Base pipeline’s missing explicit terminal route (to ALH copier) propagates here unless resolved elsewhere.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-ctc-dai-copier-playback.conf`
- **Purpose:** Extends non-ALH mixout+gain pipeline with CTC.
- **Key symbols/config:** Base class `mixout-gain-dai-copier-playback`; adds `ctc."1"` and route `gain -> ctc`.
- **Dependencies:** base pipeline, `ctc`, `efx-default.conf`.
- **Integration role:** Alternative effect chain variant for standard DAI copier path.
- **Risks/study notes:** Confirm downstream connection from `ctc` to DAI copier after extension merge.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-dai-copier-playback.conf`
- **Purpose:** Core BE playback chain: mixout -> gain -> DAI copier.
- **Key symbols/config:** Single 32/32 path, explicit route only `mixout -> gain`, `direction playback`.
- **Dependencies:** `mixout`, `gain`, `dai-copier`, `pipeline`.
- **Integration role:** Base class reused by many extended EFX pipelines.
- **Risks/study notes:** Like ALH variant, no explicit `gain -> dai-copier` route is shown; verify auto-link behavior in this topology framework.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-dax-alh-dai-copier-playback.conf`
- **Purpose:** ALH playback pipeline with Dolby DAX after gain.
- **Key symbols/config:** Widgets `mixout`, `alh-copier`, `gain`, `dolby-dax`; routes `mixout -> gain -> dolby-dax`; DAX uses 48k/32-bit with `ibs/obs` expressions.
- **Dependencies:** `alh-dai-copier`, `dolby-dax`, `gain`, `mixout`, `pipeline`.
- **Integration role:** Speaker enhancement pipeline variant for ALH endpoint.
- **Risks/study notes:** No explicit route from DAX to ALH copier in file; inspect merged topology to ensure sink connectivity.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-dax-ctc-dai-copier-playback.conf`
- **Purpose:** Extended standard DAI playback with Dolby DAX followed by CTC.
- **Key symbols/config:** Subtree extension of `mixout-gain-dai-copier-playback`; adds DAX and CTC widgets; routes `gain -> dolby-dax -> ctc`.
- **Dependencies:** base pipeline, `dolby-dax`, `ctc`.
- **Integration role:** Compound effect chain variant for playback backend.
- **Risks/study notes:** Validate final connection from CTC to DAI copier after merge since it is not explicit in extension.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-dax-dai-copier-playback.conf`
- **Purpose:** Standard DAI playback extended with only Dolby DAX.
- **Key symbols/config:** Subtree from `mixout-gain-dai-copier-playback`; adds DAX and route `gain -> dolby-dax`.
- **Dependencies:** base pipeline, `dolby-dax`.
- **Integration role:** Lighter EFX variant vs. DAX+CTC pipeline.
- **Risks/study notes:** Same connectivity caveat: route from DAX to DAI copier is implicit/not shown here.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-efx-dai-copier-playback.conf`
- **Purpose:** Playback EFX extension adding DRC after EQ FIR chain.
- **Key symbols/config:** Extends `mixout-gain-eqiir-eqfir`; adds `drc` with `IncludeByKey.EFX_DRC_PARAMS` presets; route `eqfir -> drc`.
- **Dependencies:** base EQ pipeline, `drc`, platform default presets.
- **Integration role:** Configurable post-EQ dynamics control.
- **Risks/study notes:** Multiple preset keys require platform config discipline; ensure default key selection is deterministic.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-efx-mbdrc-dai-copier-playback.conf`
- **Purpose:** EFX variant using multiband DRC after EQ FIR.
- **Key symbols/config:** Extends `mixout-gain-eqiir-eqfir`; adds `multiband_drc` widget with `IncludeByKey.EFX_MBDRC_PARAMS`; route `eqfir -> multiband_drc`.
- **Dependencies:** base EQ pipeline, `multiband_drc`, platform presets.
- **Integration role:** More advanced dynamics processing option than single-band DRC.
- **Risks/study notes:** CPU/memory cost likely higher; check real-time headroom and tuning preset availability.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-eqiir-dts-alh-dai-copier-playback.conf`
- **Purpose:** ALH playback path with EQIIR then DTS processing.
- **Key symbols/config:** Chain declared `mixout -> gain -> eqiir(flat) -> dts`; ALH copier defined with MSB-integer format config.
- **Dependencies:** `alh-dai-copier`, `gain`, `eqiir`, `dts`, `mixout`, `pipeline`, `bytes`.
- **Integration role:** Proprietary audio effects path for ALH-based backend.
- **Risks/study notes:** Explicit route to ALH copier not shown; verify final sink binding.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-eqiir-dts-dai-copier-playback.conf`
- **Purpose:** Standard DAI playback path with EQIIR and DTS.
- **Key symbols/config:** Similar widgets to ALH variant; routes use unusual tokens `mixout..1`, `gain..1`, `eqiir..1` (double dots), plus local `DefineAttribute."index"`.
- **Dependencies:** `dai-copier`, `gain`, `eqiir`, `dts`, `mixout`, `pipeline`, `bytes`.
- **Integration role:** DAI-based counterpart to ALH DTS pipeline.
- **Risks/study notes:** `..` route references look like probable typo/special shorthand; this is a high-priority validation point since mis-parsing would break graph wiring.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-eqiir-eqfir-drc-alh-dai-copier-playback.conf`
- **Purpose:** ALH playback extended with EQIIR + EQFIR + DRC chain.
- **Key symbols/config:** Subtree from `mixout-gain-alh-dai-copier-playback`; adds `eqiir`, `eqfir`, `drc` with preset maps; routes `gain -> eqiir -> eqfir -> drc`.
- **Dependencies:** base ALH pipeline, `eqiir`, `eqfir`, `drc`.
- **Integration role:** Full speaker-effect processing stack.
- **Risks/study notes:** Large preset surface (`EFX_SPK_*`) requires strict key management and per-product tuning selection.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-eqiir-eqfir-drc-micsel-eqiir-eqfir-alh-dai-copier-playback.conf`
- **Purpose:** Further extension adding crossover/multichannel selection and second EQ stages.
- **Key symbols/config:** Extends previous DRC chain; adds `micsel.1`, `eqiir.2`, `eqfir.2`; uses `$SDW_AMP_NUM_CHANNELS` and crossover preset maps (`SDW_AMP_XOVER_*`); routes `drc -> micsel -> eqiir.2 -> eqfir.2`.
- **Dependencies:** base DRC/EQ ALH pipeline, `micsel`, additional EQ presets.
- **Integration role:** Advanced SoundWire amp crossover/tuning path.
- **Risks/study notes:** Complex multistage processing and channel-count macro dependency increase bring-up risk; verify macro definition and coefficient set coherence.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-eqiir-eqfir-playback.conf`
- **Purpose:** Base EFX playback class extending mixout+gain with EQIIR and EQFIR.
- **Key symbols/config:** Subtree from `mixout-gain-dai-copier-playback`; adds `eqiir` and `eqfir` with `IncludeByKey` passthrough presets; routes `gain -> eqiir -> eqfir`.
- **Dependencies:** base mixout+gain pipeline, `eqiir`, `eqfir`, `efx-default.conf`.
- **Integration role:** Foundation class for multiple further EFX extensions.
- **Risks/study notes:** Downstream route to copier still inherited/implicit; this base should be inspected in generated topology dump.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-host-copier-capture.conf`
- **Purpose:** FE capture path from mixout through gain into host copier.
- **Key symbols/config:** `mixout`, `gain`, `host-copier`; host output supports 24/32/16 valid formats; route uses `source gain.$index.1 -> sink copier.host.$index.1`.
- **Dependencies:** `mixout`, `gain`, `host-copier`, `pipeline`.
- **Integration role:** Captures post-mix stream to host.
- **Risks/study notes:** Sink name `copier.host...` differs from widget naming style (`host-copier."1"`); confirm naming alias conventions to avoid broken links.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-micsel-eqiir-eqfir-alh-dai-copier-playback.conf`
- **Purpose:** ALH playback extension adding channel selector and crossover EQ stages after gain.
- **Key symbols/config:** Extends `mixout-gain-alh-dai-copier-playback`; adds `micsel.1`, `eqiir.2`, `eqfir.2` with SoundWire amp preset maps; routes `gain -> micsel -> eqiir.2 -> eqfir.2`.
- **Dependencies:** base ALH pipeline, `micsel`, EQ components and preset files.
- **Integration role:** Crossover-capable speaker processing branch without DRC stage.
- **Risks/study notes:** Depends on `$SDW_AMP_NUM_CHANNELS`; mismatch with endpoint channels can break topology validation/runtime.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-gain-smart-amp-dai-copier-playback.conf`
- **Purpose:** Playback path with smart amplifier processing.
- **Key symbols/config:** Chain `mixout -> gain -> smart_amp`; `smart_amp` has two input pins (`input_pin_index 0/1`) and one output pin, all 32/32.
- **Dependencies:** `mixout`, `gain`, `smart_amp`, `dai-copier`, `pipeline`.
- **Integration role:** Integrates smart-amp algorithm into BE playback.
- **Risks/study notes:** Secondary smart-amp input source is not defined in this file; system-level route must provide pin 1 feed or processing may be incomplete.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/mixout-mixin.conf`
- **Purpose:** Mid-stream bridge pipeline from `mixout` to `mixin`.
- **Key symbols/config:** Mandatory `direction`; default sets `direction="playback"`; route uses shorthand `mixout..1 -> mixin..1`.
- **Dependencies:** `mixout`, `mixin`, `pipeline`.
- **Integration role:** Reusable wiring segment for modular graph assembly.
- **Risks/study notes:** Double-dot route notation should be validated for parser correctness (same concern as other files using `..`).

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/siggen-host-copier-capture.conf`
- **Purpose:** Capture pipeline using signal generator source and host copier sink.
- **Key symbols/config:** `siggen` 32/32 I/O, host copier outputs 16/16, 32/24, 32/32, `direction capture`.
- **Dependencies:** `siggen`, `host-copier`, `pipeline`, format includes.
- **Integration role:** Test/diagnostic capture source pipeline.
- **Risks/study notes:** No explicit route shown between `siggen` and host copier; verify default widget connection rules.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/src-gain-mixin-playback.conf`
- **Purpose:** Playback frontend with SRC then gain then mixin.
- **Key symbols/config:** Host copier uses `src_format_sxx_to_s32_convert`; `src rate_out=48000` with conversion include; gain supports 16/16, 32/32, 32/24; routes `src -> gain -> mixin`.
- **Dependencies:** `host-copier`, `src`, `gain`, `mixin`, `pipeline`.
- **Integration role:** Flexible rate/format-adapting playback entry pipeline.
- **Risks/study notes:** Gain supports multiple formats while upstream path is often converted to s32; confirm whether all gain format entries are reachable or legacy.

### `sources/multimedia/sof/tools/topology/topology2/include/pipelines/cavs/wov-detect.conf`
- **Purpose:** Wake-on-voice detection pipeline with mono preprocessing.
- **Key symbols/config:** Mandatory `format`, fixed `direction capture`; `micsel` converts 16k stereo 32-bit to mono; `wov` consumes mono 16k 32-bit; includes `virtual.detect_sink` out_drv widget for driver-only connection.
- **Dependencies:** `micsel`, `wov`, `pipeline`, `bytes`; includes `dai-copier` though not used directly in this class body.
- **Integration role:** Detection branch terminating in a virtual sink to interface with host/control path externally.
- **Risks/study notes:** Virtual widget means part of the end-to-end path lives outside firmware graph; integration must ensure driver-side linkage is present.

