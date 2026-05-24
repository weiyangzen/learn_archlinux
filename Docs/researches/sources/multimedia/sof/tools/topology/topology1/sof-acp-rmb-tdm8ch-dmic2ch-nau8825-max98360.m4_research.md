# Research: sources/multimedia/sof/tools/topology/topology1/sof-acp-rmb-tdm8ch-dmic2ch-nau8825-max98360.m4

Source group: `group-026177-c611a11c6821`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology1/CMakeLists.txt`
- **Purpose:** Build orchestration for ALSA topology v1: generate `abi.h`, expand `.m4` into `.conf`, compile to `.tplg`, and stage outputs.
- **Important symbols/configuration:** `TPLG_DEPS`, `abi_v1`, `TPLGS` (input/output/extra `-D...` args), `topologies1`, `add_alsatplg_command(...)`.
- **Dependencies:** `get_abi.sh`, SOF kernel ABI header, all shared m4 trees (`m4/`, `common/`, `platform/common/`, `sof/`), plus each top-level `*.m4`.
- **Integration role:** Central manifest for per-board topology variants across i.MX, AMD ACP, Intel, MediaTek; wires generated production artifacts into upper build dir.
- **Risks:** Large static `TPLGS` table is drift-prone; quoting/escaping in semicolon-packed list is brittle; copy-directory “install” step may hide stale outputs.
- **Study notes:** Start here to see which topologies are actually built and which compile-time defines (`CODEC`, `RATE`, `PPROC`, `SAI_INDEX`, `DTS`, etc.) parameterize each variant.

### `sources/multimedia/sof/tools/topology/topology1/README.md`
- **Purpose:** Human overview of topology v1 architecture and build flow.
- **Important symbols/configuration:** Describes `m4/`, `common/`, `platform/`, top-level `sof-*.m4`, and `topologies1` build target.
- **Dependencies:** Conceptual dependency on `m4` macro expansion then `alsatplg`.
- **Integration role:** Onboarding doc mapping source tree layout to generated `.conf/.tplg` pipeline.
- **Risks:** Diagram-level abstraction; can lag behind concrete CMake/TPLG matrix.
- **Study notes:** Use it as a mental model, then verify exact behavior in `CMakeLists.txt` and target `.m4` files.

### `sources/multimedia/sof/tools/topology/topology1/get_abi.sh`
- **Purpose:** Generate a compact m4-friendly `abi.h` with ABI version defines for topology conditionals.
- **Important symbols/configuration:** Extracts `SOF_ABI_{MAJOR,MINOR,PATCH}` and shifts, computes `SOF_ABI_VERSION`, booleans for `>=3.9` and `>=3.17`.
- **Dependencies:** `$1/src/include/kernel/abi.h`, shell tools (`grep`, arithmetic expansion), invoked by CMake custom command.
- **Integration role:** Feeds `common/abi.m4` include path via build dir so topology macros can branch on ABI.
- **Risks:** Grep patterns are format-sensitive; unquoted path arg; assumes numeric defines layout stays stable.
- **Study notes:** If ABI-gated macros misbehave, inspect generated build-dir `abi.h` first.

### `sources/multimedia/sof/tools/topology/topology1/sof-acp-renoir.m4`
- **Purpose:** AMD Renoir ACP topology: headset duplex over ACPSP plus DMIC capture.
- **Important symbols/configuration:** Pipelines 1/2 (PCM0 pb/cap, s16le), pipeline 3 (PCM1 DMIC cap, s32le); `ACPSP_CONFIG`, `ACPDMIC_CONFIG`.
- **Dependencies:** `acp-sp.m4`, `acp-dmic.m4`, `platform/amd/acp.m4`, shared pipeline/dai macros.
- **Integration role:** Baseline Renoir board wiring for one headset BE and one DMIC BE.
- **Risks:** Hardcoded clocks/TDM/channel counts; DMIC link/index values must match machine driver.
- **Study notes:** Compare with `sof-rn-*` variants for codec permutations and optional processing.

### `sources/multimedia/sof/tools/topology/topology1/sof-acp-rmb-dmic4ch.m4`
- **Purpose:** Rembrandt ACPHS topology with dual playback paths and 4-channel DMIC capture.
- **Important symbols/configuration:** PCM0 duplex (`PIPELINE_PCM_1`/`_3`), extra playback PCM1 (`PIPELINE_PCM_2`), DMIC capture pipeline 4 with 4ch s32le.
- **Dependencies:** `acp-hs.m4`, `acp-dmic.m4`, AMD platform macros.
- **Integration role:** Extends basic headset path with separate amp playback FE and wider DMIC input.
- **Risks:** Comment/header still says Renoir; potential confusion around DAI index/link mappings.
- **Study notes:** Good reference for “virtual/secondary playback FE + DMIC 4ch” pattern.

### `sources/multimedia/sof/tools/topology/topology1/sof-acp-rmb-tdm8ch-dmic2ch-nau8825-max98360.m4`
- **Purpose:** Complex Rembrandt topology combining 8ch TDM headset path, mux/demux routing, virtual playback, low-latency capture, and DMIC.
- **Important symbols/configuration:** `ROUTE_MATRIX` definitions (`matrix1/2/3`), `MUXDEMUX_CONFIG`, virtual widgets, ACPHS TDM `8x32`, DMIC set to 2 channels.
- **Dependencies:** `muxdemux.m4`, `bytecontrol.m4`, debug macros, ACP HS/DMIC macros.
- **Integration role:** Multi-stream routing hub where two playback FEs feed one BE and BE capture is demuxed.
- **Risks:** Route-matrix correctness is critical; many pipeline IDs and graph links increase regression risk.
- **Study notes:** Validate DAPM graph sections and matrix bitmaps together; this file is topology-logic heavy, not just simple FE/BE mapping.

### `sources/multimedia/sof/tools/topology/topology1/sof-acp-rmb-tdm8ch-dmic4ch-rt5682-rt1019.m4`
- **Purpose:** Similar to prior Rembrandt mux topology but DMIC configured for 4-channel capture and different matrix mapping.
- **Important symbols/configuration:** `matrix1/2/3` differ; ACPHS remains 8ch TDM; DMIC capture pipeline set to 4ch.
- **Dependencies:** Same mux/demux/debug/acp macro stack.
- **Integration role:** Board-specific variant for rt5682+rt1019 path with richer DMIC channel layout.
- **Risks:** Small matrix differences can silently swap channels; naming/comments can mask functional delta.
- **Study notes:** Diff against `...dmic2ch...` to isolate exactly what is board tuning vs structural reuse.

### `sources/multimedia/sof/tools/topology/topology1/sof-acp-rmb.m4`
- **Purpose:** Rembrandt baseline: duplex headset on ACPHS, extra virtual playback to amp, plus DMIC capture.
- **Important symbols/configuration:** Pipelines 1/2/3/4, dual ACPHS DAIs (index 0 and 1), DMIC s32le capture on PCM2.
- **Dependencies:** ACP HS + ACP DMIC include set.
- **Integration role:** Default RMB topology without mux/demux complexity.
- **Risks:** Mixed naming (“Renoir” in comment) and hardcoded DAI indices require machine-driver alignment.
- **Study notes:** Use as simpler control case when debugging RMB advanced variants.

### `sources/multimedia/sof/tools/topology/topology1/sof-acp-vangogh.m4`
- **Purpose:** Van Gogh topology using ACPSP for headset duplex and ACPHS for second playback path.
- **Important symbols/configuration:** PCM0 duplex on ACPSP, PCM1 playback on ACPHS; fixed 48k s16le paths.
- **Dependencies:** `acp-sp.m4`, `acp-hs.m4`, AMD ACP platform macros.
- **Integration role:** Splits BE usage across SP and HS interfaces for this SoC/board profile.
- **Risks:** Cross-interface clock/TDM mismatches possible if hardware config changes.
- **Study notes:** Good example of one topology using two ACP DAI types.

### `sources/multimedia/sof/tools/topology/topology1/sof-acp_6_3.m4`
- **Purpose:** ACP 6.3 topology with headset duplex and DMIC capture.
- **Important symbols/configuration:** `DEBUG_START/END`; detailed inline `dnl` documentation for macro signatures.
- **Dependencies:** ACP HS/DMIC includes and shared macros.
- **Integration role:** Canonical documented AMD template for straightforward pb/cap + DMIC.
- **Risks:** DMIC `DAI_CONFIG` uses index/link conventions that must remain synchronized externally.
- **Study notes:** Helpful teaching file for reading SOF topology macro arguments.

### `sources/multimedia/sof/tools/topology/topology1/sof-acp_6_3_sdw.m4`
- **Purpose:** ACP 6.3 SoundWire topology mapping multiple SDW endpoints (HS, speaker, DMIC-like capture) to separate PCMs.
- **Important symbols/configuration:** `DI_*` and `DAI_BE_*` macro maps, `ACP_SDW` DAI type, PCM IDs 0/1/2/4.
- **Dependencies:** `acp-sdw.m4`, `acp-dmic.m4`, ACP platform macros.
- **Integration role:** Bridges SOF FE pipelines to explicit SDW pin BE names across two SDW instances.
- **Risks:** Dense index mapping (`instance*64+base`) is error-prone; mismatched BE string names break binding.
- **Study notes:** Treat the define block as authoritative lookup table when correlating with kernel machine links.

### `sources/multimedia/sof/tools/topology/topology1/sof-acp_7_0.m4`
- **Purpose:** ACP 7.0 non-SDW topology; structurally same pattern as ACP 6.3 (HS duplex + DMIC capture).
- **Important symbols/configuration:** Pipelines 1/2/4; ACPHS for PCM0 duplex, ACPDMIC capture on PCM2.
- **Dependencies:** ACP HS/DMIC/platform macros.
- **Integration role:** Successor SoC baseline reuse with minimal behavior deltas.
- **Risks:** Near-duplicate files can drift subtly; verify period/rate/channel parity across generations.
- **Study notes:** Compare against `sof-acp_6_3.m4` for intended invariants.

### `sources/multimedia/sof/tools/topology/topology1/sof-acp_7_0_sdw.m4`
- **Purpose:** ACP 7.0 SoundWire topology for rt722-style endpoint set.
- **Important symbols/configuration:** SDW index/BE maps; PCMs 0/1/2/4; capture BE on `SDW0-PIN5-CAPTURE-SmartMic`.
- **Dependencies:** ACP SDW macro layer and AMD ACP platform defs.
- **Integration role:** SDW-based FE/BE binding variant of ACP 7.0 platform.
- **Risks:** Several unused DI/BE defines retained; maintainers may misread active vs spare mappings.
- **Study notes:** Focus on actual `DAI_ADD/DAI_CONFIG` usage rather than all declared constants.

### `sources/multimedia/sof/tools/topology/topology1/sof-cavs-nocodec.m4`
- **Purpose:** Intel cAVS generic no-codec topology with SSP ports and dual DMIC capture paths.
- **Important symbols/configuration:** `PLATFORM`-conditioned core/root clock logic, optional `DISABLE_SSP{0,1}`, DMIC IDs 10/11, playback mixers + capture pipelines.
- **Dependencies:** Intel platform file (`platform/intel/'PLATFORM`.m4), `ssp.m4`, `intel-generic-dmic.m4`.
- **Integration role:** Multi-port reference topology used across TGL/EHL/ADL-like platforms.
- **Risks:** Heavy conditional m4 logic and multiple clock branches; disabled SSP guards can create partial graphs.
- **Study notes:** Verify final expanded `.conf` for a chosen `PLATFORM` to reason about real topology shape.

### `sources/multimedia/sof/tools/topology/topology1/sof-eq-iir-dts-codec-smart-amplifier.m4`
- **Purpose:** Smart amplifier topology variant with EQ/IIR/DTS codec processing support, including playback + reference capture path.
- **Important symbols/configuration:** Requires many externally defined macros (`SMART_*`, `N_SMART_*`); supports `SDW` and non-SDW branches; temporarily undefines `DYNAMIC`.
- **Dependencies:** `pipe-eq-iir-dts-codec-smart-amp-playback.m4`, ALH or SSP macros, topology token stack.
- **Integration role:** Reusable smart-amp building block integrated from platform-specific top-level files.
- **Risks:** Uses `errprint` (not fatal) for missing defs, so bad configs may compile with broken behavior.
- **Study notes:** Ensure all required `SMART_*` macros are set by caller before include.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8-compr-pcm-cap-wm8960.m4`
- **Purpose:** i.MX8 compress-capture passthrough via codec adapter to wm8960 (SAI1).
- **Important symbols/configuration:** `CA_UUID` passthrough UUID, `CA_SETUP_CONTROLBYTES`, `COMPR_CAPTURE_ADD`, fixed s32le 48k.
- **Dependencies:** i.MX8 platform + SAI/pipeline/codec-adapter macros.
- **Integration role:** FE for compressed capture path (adapter wrapper without decode effects).
- **Risks:** Static control byte blob is opaque and fragile; wrong blob/UUID silently misconfigures adapter.
- **Study notes:** Pair with playback sibling for full duplex compress adapter understanding.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8-compr-pcm-wm8960.m4`
- **Purpose:** i.MX8 compress-playback passthrough via codec adapter to wm8960 (SAI1).
- **Important symbols/configuration:** Same passthrough `CA_UUID`/bytes pattern, `COMPR_PLAYBACK_ADD`.
- **Dependencies:** Same macro stack as capture variant.
- **Integration role:** Minimal compressed playback FE mapping.
- **Risks:** Comments mention SAI3 while config uses SAI1; documentation drift risk.
- **Study notes:** Check with machine link naming (`sai1-wm8960-hifi`) to avoid index confusion.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8-compr-wm8960-mixer.m4`
- **Purpose:** i.MX8 topology that mixes PCM playback and compressed playback into one SAI codec path plus capture.
- **Important symbols/configuration:** `DAI_PERIODS=8`, `STREAM_NAME` from `CODEC`, `SCHEDULE_DOMAIN` from `DMA_DOMAIN`, mixer graph linking pipelines 3 and 4.
- **Dependencies:** codec-adapter playback pipeline, mixer-volume DAI playback macros.
- **Integration role:** Hybrid low-latency + deep-buffer/compress scenario.
- **Risks:** Mixed deadlines (1ms PCM, 5ms compress) and shared mixer can impact latency/jitter.
- **Study notes:** Key file for understanding how SOF merges compressed and PCM streams on i.MX.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8-compr-wm8960.m4`
- **Purpose:** i.MX8 compressed decode topology (Cadence codec adapter) for wm8960/wm8962.
- **Important symbols/configuration:** `Cadence Codec` UUID, larger setup byte payload, `RATE` and `CODEC` macros drive DAI config and FE constraints.
- **Dependencies:** codec-adapter playback pipeline + SAI macros.
- **Integration role:** Compressed playback endpoint with decode library integration.
- **Risks:** Opaque binary control payload and codec-dependent string branching; malformed bytes or wrong codec define breaks runtime.
- **Study notes:** Compare with passthrough variant to separate “decode-capable” vs “adapter-only” setup.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8-cs42888-mixer.m4`
- **Purpose:** i.MX8 cs42888 topology with two playback FEs mixed into one ESAI BE, plus capture.
- **Important symbols/configuration:** Mixer DAI playback pipeline 1, playback pipelines 3/4, capture pipeline 2, `SectionGraph` connections.
- **Dependencies:** `esai.m4`, host-volume and mixer pipelines.
- **Integration role:** Demonstrates low-latency + deep-buffer style playback merging on ESAI.
- **Risks:** 5ms deep-buffer branch may interact with mixer scheduling under load.
- **Study notes:** Structural twin of wm8960 mixer file but on ESAI/s24le.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8-cs42888.m4`
- **Purpose:** Simple i.MX8 cs42888 full-duplex topology (volume pb/cap + ESAI).
- **Important symbols/configuration:** Two pipelines (`pipe-volume-playback/capture`), one duplex PCM, fixed 48k s24le.
- **Dependencies:** `esai.m4`, standard pipeline/dai/pcm macros.
- **Integration role:** Baseline codec topology without mixer/SRC/compress extras.
- **Risks:** Minimal flexibility; hardcoded sample format/rate.
- **Study notes:** Good starting template for plain duplex i.MX topologies.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8-nocodec-sai.m4`
- **Purpose:** i.MX8 no-codec playback topology using SAI1.
- **Important symbols/configuration:** Single playback pipeline, variable FE rate range 8k–96k, fixed BE config at 48k.
- **Dependencies:** `sai.m4`, i.MX8 platform macros.
- **Integration role:** Bring-up/topology for digital path without external codec controls.
- **Risks:** FE rate range vs fixed BE FSYNC may rely on SRC elsewhere; mismatch risk.
- **Study notes:** Compare with ESAI nocodec sibling to understand interface-only deltas.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8-nocodec.m4`
- **Purpose:** i.MX8 no-codec playback topology using ESAI0.
- **Important symbols/configuration:** Same single playback volume chain as SAI version, but `ESAI` BE.
- **Dependencies:** `esai.m4`, i.MX8 platform layer.
- **Integration role:** Alternate no-codec path for boards wired via ESAI.
- **Risks:** Same FE/BE rate mismatch concern as SAI variant.
- **Study notes:** Use with `sof-imx8-nocodec-sai.m4` as interface swap examples.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8-src-cs42888.m4`
- **Purpose:** i.MX8 cs42888 duplex topology with SRC+volume on both playback and capture.
- **Important symbols/configuration:** `pipe-src-volume-*` pipelines, FE rate range 8k–96k, BE fixed 48k.
- **Dependencies:** ESAI + SRC-enabled pipeline macros.
- **Integration role:** Adds sample-rate-conversion flexibility for cs42888 path.
- **Risks:** SRC quality/latency tradeoffs; FE wide-rate acceptance may mask unsupported combinations.
- **Study notes:** Distinguish from non-SRC cs42888 file when investigating rate negotiation behavior.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8-src-wm8960.m4`
- **Purpose:** Parameterized i.MX8/i.MX8MP duplex topology with `PPROC` + volume (typically SRC) for wm8960/wm8962.
- **Important symbols/configuration:** `PPROC`, `RATE`, `CODEC`, `SAI_INDEX`, optional `DMA_DOMAIN`; dynamic `DAI_BE_NAME`.
- **Dependencies:** Generic SAI and pipeline templates chosen by macro substitution.
- **Integration role:** Reusable source for multiple generated variants in CMake matrix.
- **Risks:** Missing/invalid macro values fail late or produce wrong BE names.
- **Study notes:** Expand with concrete defines to inspect real instantiated topology.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8-wm8960-cs42888.m4`
- **Purpose:** Dual-codec i.MX8 topology exposing two duplex PCMs: ESAI/cs42888 and SAI/wm8960.
- **Important symbols/configuration:** Four pipelines (pb/cap for each codec path), two `PCM_DUPLEX_ADD` endpoints.
- **Dependencies:** both `esai.m4` and `sai.m4`, shared pipeline stack.
- **Integration role:** Multi-board combo topology (CPU board + baseboard codec path).
- **Risks:** Concurrent dual-BE clocking/resource assumptions; fixed rates on both links.
- **Study notes:** Useful for understanding multi-codec integration inside one topology file.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8-wm8960-kwd.m4`
- **Purpose:** i.MX8 keyword-detection topology using wm8960 capture path feeding KFBM + detect pipeline.
- **Important symbols/configuration:** `KWD_PIPE_SCH_DEADLINE_US=20000`, capture pipeline + `pipe-detect.m4`, graph linking detect to source.
- **Dependencies:** keyword pipeline macros and SAI capture BE config at 16k.
- **Integration role:** Always-on wake-word path with side output of captured stream.
- **Risks:** Long period (20ms) and fixed 16k path may affect detection responsiveness/latency.
- **Study notes:** Validate DAPM graph (`PIPELINE_SINK_2 <- PIPELINE_SOURCE_1`) when debugging trigger flow.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8-wm8960-mixer.m4`
- **Purpose:** Parameterized mixer topology for wm8960/wm8962 on i.MX8 family.
- **Important symbols/configuration:** Two playback FEs merged into one SAI BE, one capture FE; `RATE`, `CODEC`, `SAI_INDEX`, optional `DMA_DOMAIN`.
- **Dependencies:** mixer-volume DAI pipeline, host-volume pipelines, SAI platform macros.
- **Integration role:** Shared template for many CMake-generated board variants.
- **Risks:** Macro-driven expansion complexity; deep-buffer (5ms) plus LL branch scheduling interactions.
- **Study notes:** Check `SectionGraph."PIPE_NAME"` wiring when adding/removing playback branches.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8-wm8960.m4`
- **Purpose:** Primary parameterized i.MX8/i.MX8MP duplex topology with selectable playback processing (`PPROC`) and codec choice.
- **Important symbols/configuration:** `PPROC`, `RATE`, `CODEC` (wm8960/wm8904/wm8962), `SAI_INDEX`, optional `DMA_DOMAIN`.
- **Dependencies:** processing-specific playback pipeline (`pipe-\`PPROC'-playback.m4`), volume capture pipeline, SAI macros.
- **Integration role:** Core template behind many named products in `TPLGS`.
- **Risks:** Wrong `PPROC` or codec define yields missing include or invalid clock params.
- **Study notes:** wm8904 branch has distinct clocking numbers; verify those during board bring-up.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8mp-btsco-dual-8ch.m4`
- **Purpose:** i.MX8MP dual 8-channel BT SCO topology (SAI2 + SAI3), both duplex.
- **Important symbols/configuration:** `CHANNELS=8`, `DEADLINE=1000`, two duplex PCMs, DSP_A with explicit BCLK/FSYNC and inversion on SAI3 bclk.
- **Dependencies:** SAI/pipeline macros and matching DT simple-audio-card links (noted in comments).
- **Integration role:** High-channel-count BT transport topology.
- **Risks:** Requires strict DT alignment; channel masks/clock inversion mismatches can break audio framing.
- **Study notes:** Keep DAI indexes (2/3) synchronized with DSP CPU DAI links in device tree.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8mp-compr-pcm-cap-wm8960.m4`
- **Purpose:** i.MX8MP compress-capture passthrough adapter on SAI3 wm8960.
- **Important symbols/configuration:** passthrough UUID/bytes, `COMPR_CAPTURE_ADD`, s32le 48k.
- **Dependencies:** same codec-adapter stack as i.MX8 variants, with SAI3 binding.
- **Integration role:** MP-specific capture endpoint for compress path.
- **Risks:** `DAI_ADD` uses `PIPELINE_SOURCE_1` for capture path (unusual vs typical sink usage); warrants verification.
- **Study notes:** Compare with non-MP capture file to confirm intended buffer endpoint semantics.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8mp-compr-pcm-wm8960.m4`
- **Purpose:** i.MX8MP compress-playback passthrough adapter on SAI3 wm8960.
- **Important symbols/configuration:** Passthrough `CA_UUID` + control bytes, `COMPR_PLAYBACK_ADD`.
- **Dependencies:** SAI3 codec path and adapter pipeline macro.
- **Integration role:** Minimal compressed playback FE on MP.
- **Risks:** Opaque control payload maintenance.
- **Study notes:** Baseline to compare against decode-enabled `sof-imx8mp-compr-wm8960.m4`.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8mp-compr-wm8960.m4`
- **Purpose:** i.MX8MP compressed decode topology using Cadence codec adapter for wm8960/wm8962.
- **Important symbols/configuration:** `RATE`, `CODEC`, large decode control-byte blob, `DAI_PERIODS=8`, DAI BE name from codec.
- **Dependencies:** codec adapter playback pipeline + SAI3 macros.
- **Integration role:** Decode-capable compressed playback endpoint.
- **Risks:** Incorrect control bytes or codec name mapping causes runtime decode/control failure.
- **Study notes:** Macro structure parallels i.MX8 decode file; differences are mostly DAI index/name.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8mp-micfil.m4`
- **Purpose:** i.MX8MP MICFIL capture topology (4ch s32le).
- **Important symbols/configuration:** Single capture pipeline/PCM, `MICFIL` DAI type with `MICFIL_CONFIG_DATA(..., 4)`.
- **Dependencies:** `micfil.m4`, i.MX8 platform macros.
- **Integration role:** Dedicated digital mic frontend path.
- **Risks:** DAI add uses index `2` while config uses index `0`; depends on platform macro mapping and may be confusing.
- **Study notes:** Verify machine-driver BE index expectations before modifying IDs.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8mp-wm8960-kwd.m4`
- **Purpose:** i.MX8MP wake-word topology via SAI3 wm8960 capture and detect pipeline.
- **Important symbols/configuration:** 20ms schedule, s16le/16k path, `SectionGraph` ties capture stream to detector.
- **Dependencies:** `pipe-kfbm-no-lp-capture.m4`, `pipe-detect.m4`, SAI3 config.
- **Integration role:** Always-listening keyword path for MP boards.
- **Risks:** Timer/DMA domain mix between DAI capture and detect pipeline can complicate timing.
- **Study notes:** Similar to i.MX8 KWD file with MP-specific DAI index and format changes.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8ulp-9x9-btsco.m4`
- **Purpose:** i.MX8ULP 9x9 BT SCO duplex topology on SAI6 with 1-channel audio.
- **Important symbols/configuration:** `FSYNC_RATE` parameter, mono pipelines, BCLK computed as `FSYNC_RATE * 16`, DSP_A framing.
- **Dependencies:** i.MX8 platform SAI macros; compile-time `FSYNC_RATE` define (8k/16k).
- **Integration role:** Narrowband/wideband HFP transport profile.
- **Risks:** Incorrect `FSYNC_RATE` define leads to clock mismatch and unusable link.
- **Study notes:** Good example of rate-parametric DAI clock math in m4.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx8ulp-btsco.m4`
- **Purpose:** i.MX8ULP BT SCO duplex topology on SAI5 (non-9x9 variant), mono path.
- **Important symbols/configuration:** Same mono/`FSYNC_RATE` strategy as 9x9 file, but different SAI index/BE.
- **Dependencies:** SAI + platform macros.
- **Integration role:** Alternate board wiring for BT SCO.
- **Risks:** SAI index/BE name must match board DT; easy to copy wrong one between variants.
- **Study notes:** Compare with 9x9 file; differences should be mostly interface index/name.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx93-wm8962.m4`
- **Purpose:** i.MX93 duplex topology for WM8962 on SAI3 with configurable `PPROC`.
- **Important symbols/configuration:** `pipe-\`PPROC'-playback/capture`, fixed 48k s32le, one duplex PCM.
- **Dependencies:** SAI/pipeline macros and imx platform base.
- **Integration role:** i.MX93 board-specific codec path.
- **Risks:** Comment says playback DAI is SAI1 while config uses SAI3; documentation inconsistency.
- **Study notes:** Verify which `PPROC` values are valid from CMake invocation.

### `sources/multimedia/sof/tools/topology/topology1/sof-imx95-wm8962.m4`
- **Purpose:** i.MX95 duplex WM8962 topology, structurally same as i.MX93 file.
- **Important symbols/configuration:** `PPROC`-selected pb/cap pipelines, SAI3 fixed 48k config.
- **Dependencies:** Same macro stack as imx93 variant.
- **Integration role:** i.MX95 board profile with passthrough/processing selectable by macro.
- **Risks:** Same SAI comment/index drift pattern; potential copy-paste maintenance hazard.
- **Study notes:** Use with CMake `-DPPROC=volume|passthrough` variants listed in manifest.

### `sources/multimedia/sof/tools/topology/topology1/sof-mt8186-mt6366.m4`
- **Purpose:** MediaTek MT8186 AFE topology with two playback and two capture endpoints.
- **Important symbols/configuration:** PCM IDs 25–28, optional pipeline selection via `DTS`/`WAVES`, endpoint naming for speakers/headphones.
- **Dependencies:** `afe.m4`, mt8186 platform macros, optional DSP effect pipeline files.
- **Integration role:** Main MT8186 FE-to-AFE mapping for board codecs/mics.
- **Risks:** High PCM numbering and feature-flag conditionals can confuse ALSA user-space expectations.
- **Study notes:** Map AFE BE names (`AFE_SOF_DL1/DL2/UL1/UL2`) to machine driver routes when debugging.

### `sources/multimedia/sof/tools/topology/topology1/sof-mt8188-mt6359.m4`
- **Purpose:** MT8188 AFE topology with two playback + two capture streams and optional WAVES processing.
- **Important symbols/configuration:** PCM IDs 16–19, capture period 2000us, `ENDPOINT_NAME` toggles per-playback pipeline.
- **Dependencies:** mt8188 platform + AFE macros.
- **Integration role:** Standard MT8188 audio routing template.
- **Risks:** Different capture deadline than playback may expose timing assumptions in clients.
- **Study notes:** Similar pattern across MT files; key variance is PCM numbering/AFE BE names.

### `sources/multimedia/sof/tools/topology/topology1/sof-mt8195-mt6359-rt1019-rt5682.m4`
- **Purpose:** MT8195 topology with optional DTS/RTNR/Google RTC processing and optional demux path for AEC reference.
- **Important symbols/configuration:** `MUXDEMUX_CONFIG` guarded by `GOOGLE_RTC_AUDIO_PROCESSING`, dynamic `SPK_PERIOD_US`/`MIC_PERIOD_US`, conditional capture pipeline choice.
- **Dependencies:** `muxdemux.m4`, mt8195 AFE macros, optional special pipelines (`rtnr`, Google RTC audio processing).
- **Integration role:** Feature-flag-driven “advanced” MT8195 topology used for multiple product modes.
- **Risks:** Many compile-time branches; behavior can differ drastically across build flags.
- **Study notes:** Record exact define set when reproducing bugs; this file is highly configuration-sensitive.

### `sources/multimedia/sof/tools/topology/topology1/sof-mt8196-mt6681.m4`
- **Purpose:** MT8196 AFE topology with two playback and three capture paths, optional DTS/WAVES/GOOGLE_CTC processing.
- **Important symbols/configuration:** PCM IDs 0–4, conditional speaker pipeline stack, AFE BEs `DL_24CH/DL1/UL0/UL1/UL2`.
- **Dependencies:** mt8196 platform + AFE macros + optional effect pipelines.
- **Integration role:** Multi-capture board routing for MT8196 generation.
- **Risks:** Comment references PCM16/17 while actual IDs are 0/1; copy-paste drift risk.
- **Study notes:** Validate comments against actual `PIPELINE_PCM_ADD` args before relying on docs.

### `sources/multimedia/sof/tools/topology/topology1/sof-mt8365-mt6357.m4`
- **Purpose:** MT8365 AFE topology with two playback and two capture endpoints.
- **Important symbols/configuration:** PCM IDs 16–19, optional WAVES playback pipelines, fixed 48k s16le.
- **Dependencies:** mt8365 platform + AFE macro set.
- **Integration role:** Baseline MT8365 board mapping.
- **Risks:** Similar duplicated structure across MT files can hide small but critical BE-name differences.
- **Study notes:** Use as simpler MT reference (fewer conditional branches than MT8195/8196).

### `sources/multimedia/sof/tools/topology/topology1/sof-rn-rt5682-max98360.m4`
- **Purpose:** Renoir generic topology with ACPSP duplex headset + DMIC capture for rt5682/max98360 class boards.
- **Important symbols/configuration:** 2ms periods, PCM0 duplex + PCM1 DMIC capture, ACPSP/ACPDMIC configs.
- **Dependencies:** ACP SP + DMIC macros, AMD ACP platform defs.
- **Integration role:** Board variant with distinct codec pair but same core routing model.
- **Risks:** Hardcoded timing/clock values may not fit all board revisions.
- **Study notes:** Compare with `sof-rn-rt5682-rt1019.m4` for DTS option and period differences.

### `sources/multimedia/sof/tools/topology/topology1/sof-rn-rt5682-rt1019.m4`
- **Purpose:** Renoir topology similar to above but with optional DTS playback pipeline and 1ms periods.
- **Important symbols/configuration:** `ifdef(DTS, pipe-dts-codec-eq-iir-playback, passthrough)`, ACPSP duplex + DMIC capture.
- **Dependencies:** DTS-specific playback macro when enabled; ACP SP/DMIC stack.
- **Integration role:** Variant supporting DTS-enhanced playback on Renoir.
- **Risks:** Switching between DTS and passthrough changes latency/processing load.
- **Study notes:** Check build defines to confirm whether DTS path is active in produced `.tplg`.

### `sources/multimedia/sof/tools/topology/topology1/sof-smart-amplifier.m4`
- **Purpose:** Core reusable smart-amplifier topology module (non-DTS-specific) with playback plus amplifier reference capture.
- **Important symbols/configuration:** Requires many `SMART_*` defines and `N_SMART_*` graph labels; uses `fatal_error` for missing critical defs; supports `SDW`/`SSP` branches; `IGO` can raise period to 16ms.
- **Dependencies:** smart amp playback/ref pipelines, ALH or SSP macro family, tokens/pipeline framework.
- **Integration role:** Shared include for platform topologies needing smart-amp + reference feedback loop.
- **Risks:** High parameter surface area; wrong caller-provided macro set fails build or creates invalid graph.
- **Study notes:** Prefer this file over `sof-eq-iir-dts-codec-smart-amplifier.m4` when strict config validation is desired (`fatal_error` vs `errprint`).

