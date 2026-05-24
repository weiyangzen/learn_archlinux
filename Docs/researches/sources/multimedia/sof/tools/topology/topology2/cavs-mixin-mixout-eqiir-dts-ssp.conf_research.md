# Research: sources/multimedia/sof/tools/topology/topology2/cavs-mixin-mixout-eqiir-dts-ssp.conf

Source group: `group-026194-643c5e1e54a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology2/CMakeLists.txt`
- **Purpose:** Build/collect Topology v2 outputs and gate them on `alsatplg` capability.
- **Important symbols/config:** `topologies2` target creates `target/sof-ipc4-tplg`, symlink `sof-ace-tplg`, copies `production/*.tplg` and `development/*.tplg`; `alsatplg_version()` check requires `>=1.2.7`; `abi.conf` generated via `get_abi.sh ... "ipc4"`.
- **Dependencies:** External `alsatplg`, `get_abi.sh`, `${SOF_ROOT_SOURCE_DIRECTORY}/src/include/kernel/abi.h`, subdirs `development/` and `production/`.
- **Integration role:** Hooks `topologies2` into parent `topologies` only when tool version is compatible.
- **Risks/study notes:** `copy_if_different production/*.tplg` depends on shell glob behavior; skipped build path when version check fails can silently omit artifacts except warning.

### `sources/multimedia/sof/tools/topology/topology2/README.md`
- **Purpose:** Conceptual and operational guide for SOF Topology v2.
- **Important symbols/config:** Core model (`Class.*`, `Object.*`, `Define`, `IncludeByKey`), build requirement `alsatplg >= 1.2.7`, tuple target format `"input-conf;output-name;variables"`.
- **Dependencies:** Refers to `tools/topology/topology2` tree and `add_alsatplg2_command` in upper-level build.
- **Integration role:** Acts as contract for adding platform/board topologies, IDs, and route conventions.
- **Risks/study notes:** Contains policy-like conventions (PCM/pipeline ID ranges) that are easy to violate when adding variants; treat as normative during edits.

### `sources/multimedia/sof/tools/topology/topology2/cavs-benchmark-hda.conf`
- **Purpose:** HDA benchmark topology with selectable DSP component chains via `BENCH_CONFIG`.
- **Important symbols/config:** `BENCH_*` pipeline IDs/copy names, `BENCH_MODULE_FORMAT` (`s16/s24/s32`) format switching, large `IncludeByKey.BENCH_CONFIG` map to `include/bench/*.conf`; optional `benchmark` base graph with playback/capture routes.
- **Dependencies:** Extensive include set (components, pipelines, controls, platform overrides `mtl/lnl/ptl`, bench config fragments).
- **Integration role:** Benchmark harness for module perf/validation over HDA analog path.
- **Risks/study notes:** Regex matching in `IncludeByKey` can collide (`drc` vs `multiband_drc` noted in comments); many control/format branches increase misconfiguration risk.

### `sources/multimedia/sof/tools/topology/topology2/cavs-benchmark-sdw.conf`
- **Purpose:** SoundWire benchmark topology equivalent to HDA benchmark, centered on ALH links.
- **Important symbols/config:** `SDW_JACK_*`, `BENCH_*` pipeline/copy vars, `BENCH_MODULE_FORMAT` branching, `IncludeByKey.BENCH_CONFIG` component menu; explicit note that MFCC configs are disabled for SDW rate-domain reasons.
- **Dependencies:** ALH/SDW includes, platform overrides, numerous `include/bench/*.conf`.
- **Integration role:** Benchmark matrix for SDW processing chains while preserving fixed ALH-side constraints.
- **Risks/study notes:** Rate coupling to `$JACK_RATE` is a known limitation; re-enabling MFCC requires explicit SRC/rate override work.

### `sources/multimedia/sof/tools/topology/topology2/cavs-cs35l56.conf`
- **Purpose:** Board-specific topology for 4x CS35L56 over SSP/TDM, speaker playback + 8ch feedback capture.
- **Important symbols/config:** Fixed 48k/16-bit TDM8 SSP hw config (`tx_slots=3`, `rx_slots=255`), speaker/feedback PCM IDs (`2`/`3`), explicit 8ch capture format overrides.
- **Dependencies:** SSP/HDA/common includes, optional platform `mtl/tgl`, generic pipeline templates.
- **Integration role:** Concrete platform endpoint mapping for CDB35L56-FOUR.
- **Risks/study notes:** Strongly fixed hardware assumptions (slot map, channel count); route names and stream names must remain aligned with codec/driver expectations.

### `sources/multimedia/sof/tools/topology/topology2/cavs-es83x6.conf`
- **Purpose:** SSP headset codec topology with optional HDMI/BT/platform additions.
- **Important symbols/config:** `HEADSET_*` variables, conditional `IncludeByKey.HEADSET_CODEC` wrapping core graph, optional `NUM_HDMIS` and `INCLUDE_BT_OFFLOAD`.
- **Dependencies:** SSP/DMIC/HDA defaults, platform configs (`mtl/lnl/ptl`), optional `hdmi-generic.conf` and `bt-generic.conf`.
- **Integration role:** Base headset duplex playback/capture path used as a flexible variant container.
- **Risks/study notes:** If `HEADSET_CODEC` is false/unset, the main DAI/pipeline block is skipped; verify caller-set defines when selecting this file.

### `sources/multimedia/sof/tools/topology/topology2/cavs-mixin-mixout-ctc-ssp.conf`
- **Purpose:** Reusable SSP playback subgraph inserting CTC on speaker path.
- **Important symbols/config:** Uses externally provided `HEADSET_*` and `SPEAKER_*` IDs; `Object.Widget.ctc.1` with `CTC Switch` mixer and bytes control (`max 4160`).
- **Dependencies:** Intended to be included by a parent topology that defines DAIs/PCMs/variables.
- **Integration role:** Variant module selected via include switch (e.g., from `cavs-rt5682.conf`).
- **Risks/study notes:** No local `Define` defaults for referenced vars; standalone compilation will fail without parent context.

### `sources/multimedia/sof/tools/topology/topology2/cavs-mixin-mixout-dax-hda.conf`
- **Purpose:** HDA mixin/mixout topology with Dolby DAX playback and optional enhanced mic capture.
- **Important symbols/config:** `DOLBY_DAX_CORE_ID`, DAX control set (multiple mixers/enums/bytes), optional `HDA_MIC_ENHANCED_CAPTURE` enabling `tdfb + drc` capture chain, deep buffer conditional include.
- **Dependencies:** HDA base classes, `include/components/tdfb.conf`, optional platform deep-buffer and EFX parameter includes.
- **Integration role:** One `HDA_CONFIG` mode consumed by `sof-hda-generic.conf`.
- **Risks/study notes:** Complex control namespace and conditional routes; capture path diverges significantly by `HDA_MIC_ENHANCED_CAPTURE`, so testing both branches is important.

### `sources/multimedia/sof/tools/topology/topology2/cavs-mixin-mixout-dax-ssp.conf`
- **Purpose:** SSP playback variant with optional DAX on headset and optional CTC on speaker.
- **Important symbols/config:** Toggles `SSP_HEADSET_DAX`, `USE_CTC_SPK`, shared `DOLBY_DAX_CORE_ID`, `SSP_*_FMT_24` format branches.
- **Dependencies:** Parent-defined headset/speaker symbols and pre-included widget classes.
- **Integration role:** Plug-in playback graph selected by higher-level `PLAYBACK_PIPELINE_SRC`.
- **Risks/study notes:** Multiple `IncludeByKey` combinations alter route endpoints (`gain` vs `dolby-dax` vs `ctc`); easy to break route/widget name alignment.

### `sources/multimedia/sof/tools/topology/topology2/cavs-mixin-mixout-efx-hda.conf`
- **Purpose:** HDA topology variant with post-mix EFX chain (EQIIR/EQFIR + DRC or MBDRC) and optional enhanced mic capture.
- **Important symbols/config:** `EFX_DRC_COMPONENT` selects `singleband` vs `multiband`, deep-buffer include uses explicit regex, optional `HDA_MIC_ENHANCED_CAPTURE` inserts `tdfb + drc`.
- **Dependencies:** HDA + effect component includes and parameter include files.
- **Integration role:** `HDA_CONFIG=efx` mode in generic HDA top-level.
- **Risks/study notes:** Playback route sink changes by DRC component type (`drc.2.1` vs `multiband_drc.2.1`); ensure paired control parameter files exist for selected mode.

### `sources/multimedia/sof/tools/topology/topology2/cavs-mixin-mixout-eqiir-dts-ssp.conf`
- **Purpose:** SSP dual-path playback variant adding EQIIR + DTS before DAI.
- **Important symbols/config:** Separate headset/speaker pipelines (`index 2/4`), `SSP_*_FMT_24` bit-depth branches, DTS bytes controls (`max 2048`) and explicit control names.
- **Dependencies:** Parent topology provides DAIs/PCMs/variables and DTS widget class availability.
- **Integration role:** Alternative playback source mode (`dts`) used by composite topologies.
- **Risks/study notes:** Hard-coded control names (`EQIIR2.0...`, `CODEC_ADAPTER...`) imply ABI/user-space coupling.

### `sources/multimedia/sof/tools/topology/topology2/cavs-mixin-mixout-hda.conf`
- **Purpose:** Main HDA mixed playback/capture topology with EQ/FIR/DRC chain and optional deep buffer/compressed/enhanced capture.
- **Important symbols/config:** `DEEPBUFFER_*`, `COMPR_*`, `HDA_MIC_ENHANCED_CAPTURE`, explicit 32-bit internal formats around HDA DAI.
- **Dependencies:** Includes `tdfb`, optional `platform/intel/deep-buffer.conf`, optional `platform/intel/compr.conf`.
- **Integration role:** Default `HDA_CONFIG=mix` path for `sof-hda-generic`.
- **Risks/study notes:** Multiple optional route overlays can interact (`compressed`, deepbuffer, enhanced capture); validate final route graph for each selected feature set.

### `sources/multimedia/sof/tools/topology/topology2/cavs-mixin-mixout-ssp.conf`
- **Purpose:** Baseline SSP dual-playback subgraph (headset + speaker) with pre/post gain and mixin/mixout.
- **Important symbols/config:** Uses `HEADSET_*`/`SPEAKER_*` variables and optional 24-bit-in-32 format output via `SSP_HS_FMT_24` / `SSP_SPK_FMT_24`.
- **Dependencies:** Parent config must define DAIs/PCMs and include referenced classes.
- **Integration role:** Default `PLAYBACK_PIPELINE_SRC=volume` include target.
- **Risks/study notes:** Pure include fragment with no DAI declarations; variable mismatch in parent causes unresolved symbols.

### `sources/multimedia/sof/tools/topology/topology2/cavs-nocodec-bt.conf`
- **Purpose:** No-codec SSP topology focused on Bluetooth-like SSP links (two ports) plus optional DMIC.
- **Important symbols/config:** Two SSP DAIs each with 3 hw profiles (`BT-SCO-WB`, `BT-SCO-NB`, `BT-A2DP`), broad format/rate combinations via `CombineArrays`, duplex Port0/Port1 PCMs.
- **Dependencies:** `bt-default.conf`, `bt-generic.conf`, optional `dmic-generic.conf`, platform `tgl/adl/mtl/lnl/ptl`.
- **Integration role:** Synthetic/no-codec validation topology for BT transport paths.
- **Risks/study notes:** Repeated `num_input_pins` fields and duplicated large format blocks are maintenance hazards; `CombineArrays` expansion correctness is central.

### `sources/multimedia/sof/tools/topology/topology2/cavs-nocodec.conf`
- **Purpose:** Large configurable no-codec topology supporting SSP0/1/2, optional DMIC, deep buffer, smart amp, SRC domains, passthrough and non-passthrough modes.
- **Important symbols/config:** Major toggles: `PASSTHROUGH`, `SSP1_ENABLED`, `NUM_DMICS`, `SSP0_MIXER_2LEVEL`; dense format matrices on SSP0; optional SRC domain `DP` with explicit `core_id/domain_id`.
- **Dependencies:** Many include templates (`*_default.conf`, generic platform fragments, smart amp/module copiers).
- **Integration role:** Stress/feature-complete reference topology for internal pipelines and routing patterns.
- **Risks/study notes:** High branching complexity and many IDs create collision risk; comments acknowledge platform pinmux conflicts and define-resolution limitations.

### `sources/multimedia/sof/tools/topology/topology2/cavs-passthrough-hda.conf`
- **Purpose:** Minimal HDA passthrough duplex topology with optional chain DMA behavior.
- **Important symbols/config:** `CODEC_HDA_CHAIN_DMA` toggles allowed formats (`S16/S32` vs `S16/S24/S32`) and format list sizes in host/dai copiers.
- **Dependencies:** HDA classes; expects parent includes/common definitions.
- **Integration role:** `HDA_CONFIG=passthrough` mode for low-processing path.
- **Risks/study notes:** Chain-DMA mode narrows format support; user-space expectations must match selected branch.

### `sources/multimedia/sof/tools/topology/topology2/cavs-rt5682.conf`
- **Purpose:** Full-featured RT5682-based cavs topology with headset + speaker, optional DMIC/HDMI/BT/deepbuffer/echo-ref/AEC, and selectable playback processing variant.
- **Important symbols/config:** Central selector `PLAYBACK_PIPELINE_SRC` includes one of `cavs-mixin-mixout-{ssp,dts,ctc,dax}.conf`; extensive IDs for FE/BE pipelines and PCMs; flags for DAX/CTC/format24 handling.
- **Dependencies:** Large include set plus platform fragments (`dmic/hdmi/bt/deep-buffer/google-rtc-aec/...`).
- **Integration role:** Primary configurable board topology combining many reusable subgraphs.
- **Risks/study notes:** Cross-feature interactions are substantial (e.g., echo-ref + SSP quirks + playback source); ID hygiene and conditional test coverage are critical.

### `sources/multimedia/sof/tools/topology/topology2/cavs-sdw-src-gain-mixin.conf`
- **Purpose:** Compact SDW topology with playback `src->gain->mixin` chain and simple capture passthrough.
- **Important symbols/config:** ALH DAIs for playback/capture, pipeline indexes `1/2/3/4`, Jack Out/In PCMs, explicit MSB integer format config on ALH capture copier.
- **Dependencies:** SDW/ALH class includes, generic pipeline templates.
- **Integration role:** Focused SDW example with SRC in playback path.
- **Risks/study notes:** Hard-coded 48k ALH rates and minimal branch logic make behavior predictable but less flexible.

### `sources/multimedia/sof/tools/topology/topology2/cavs-sdw.conf`
- **Purpose:** Main highly-parameterized SDW topology orchestrator for jack/amp/dmic/hdmi/bt/compress/echo-ref and multiple pipeline styles.
- **Important symbols/config:** Core toggles include `SDW_JACK`, `NUM_SDW_AMP_LINKS`, `SDW_AMP_XOVER`, `SDW_DMIC`, `SDW_*_PIPELINE_SRC`, `COMPRESSED`; dynamic includes choose platform fragments for jack/amp variants (`generic/dax/dts/xover/ctc`).
- **Dependencies:** Broad include graph across common classes and many `platform/intel/*.conf` files.
- **Integration role:** Top-level SDW composition point analogous to `sof-hda-generic`.
- **Risks/study notes:** Composition-by-include means final graph is nontrivial to reason about without preprocessing; branch combinations can enable/disable compression and echo-ref implicitly.

### `sources/multimedia/sof/tools/topology/topology2/cavs-src-mixin-mixout-hda.conf`
- **Purpose:** HDA variant with playback SRC before mixin/mixout and straightforward capture.
- **Important symbols/config:** `host-copier-gain-src-mixin-playback` at index `1`; HDA DAI pipeline index `2`; optional deep buffer include.
- **Dependencies:** HDA classes plus deep-buffer platform fragment.
- **Integration role:** `HDA_CONFIG=src` option in generic HDA top-level.
- **Risks/study notes:** Less explicit format constraints than other HDA variants; relies on defaults from included classes.

### `sources/multimedia/sof/tools/topology/topology2/get_abi.sh`
- **Purpose:** Generate manifest snippet embedding SOF ABI bytes from `abi.h`.
- **Important symbols/config:** Parses `SOF_ABI_{MAJOR,MINOR,PATCH}` via `awk`; outputs bytes as 1-byte (`ipc3`) or 2-byte little-endian (`ipc4`) using helper functions.
- **Dependencies:** Shell + `awk`; input path `$1/src/include/kernel/abi.h`; mode arg `$2`.
- **Integration role:** Called by CMake custom command to produce `abi.conf`.
- **Risks/study notes:** No default case for unknown IPC mode; script assumes defines exist and are parseable.

### `sources/multimedia/sof/tools/topology/topology2/imx8-wm8960.conf`
- **Purpose:** Example i.MX8MP SAI playback topology (host -> gain -> SAI dai-copier).
- **Important symbols/config:** Uses externally provided `$SAI_DAI_INDEX` and `$STREAM_CODEC_NAME`; single playback PCM (`Headset`, id `0`), fixed copier format path (32-bit internal).
- **Dependencies:** Generic includes for SAI/dai/pipeline/control classes.
- **Integration role:** Non-Intel example showing topology2 portability to i.MX platform.
- **Risks/study notes:** Capture path absent; depends on caller/environment defines for SAI stream identifiers.

### `sources/multimedia/sof/tools/topology/topology2/sof-hda-generic.conf`
- **Purpose:** Generic HDA top-level selector that composes one of several HDA sub-topologies and adds optional DMIC/HDMI virtual endpoints.
- **Important symbols/config:** `HDA_CONFIG` selects `mix/efx/src/dax/passthrough`; platform override include; DMIC/HDMI defaults and IDs; large `Object.Widget.virtual` block for HDA-like endpoints.
- **Dependencies:** Depends on included variant files (`cavs-*hda.conf`) and platform fragments.
- **Integration role:** Main entrypoint for generating HDA-family `.tplg` variants via variable overrides.
- **Risks/study notes:** Inline comment flags potential uncertainty about DMIC define completeness; correctness depends heavily on sub-topology variable contracts.

