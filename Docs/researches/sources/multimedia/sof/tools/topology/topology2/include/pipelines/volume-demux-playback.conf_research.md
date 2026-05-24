# Research: sources/multimedia/sof/tools/topology/topology2/include/pipelines/volume-demux-playback.conf

Source group: `group-026220-deba8b4aed96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/tools/topology/topology2/include/pipelines/eq-iir-volume-capture.conf`

- **Purpose:** Capture pipeline template adding two processing stages before host capture: `eqiir` (IIR EQ/high-pass use case) then `pga` (volume).
- **Important symbols/config:** `Class.Pipeline."eq-iir-volume-capture"`, mandatory `format`, immutable `direction="capture"`, default scheduler knobs (`time_domain="timer"`, `period=1000`, `mips=5000`). `Object.Control.bytes."1"` on `eqiir` exposes runtime EQ coefficients; `vtlv_m50s1` sets capture volume TLV scale.
- **Dependencies:** `route.conf`, component defs (`buffer`, `eqiir`, `host`, `pipeline`, `volume`), and `controls/bytes.conf`; common attrs from `pipeline-common.conf`.
- **Integration role:** Reusable building block for topologies that need capture-side filtering + gain, wired as `buffer3 -> eqiir -> buffer2 -> pga -> buffer1 -> host`.
- **Risks:** Coefficient byte payload correctness is external; bad EQ blobs can break audio quality/stability. Fixed buffer `periods=2` and static `mips` may be insufficient for heavier EQ settings.
- **Study notes:** Compare with `volume-capture.conf` to isolate what `eqiir` adds (extra buffer, bytes control, route stages).

## `sources/multimedia/sof/tools/topology/topology2/include/pipelines/gain-capture.conf`

- **Purpose:** Generic IPC4-style dynamic capture gain pipeline using copier/gain modules with explicit audio format tables.
- **Important symbols/config:** `host-copier."1"` (`type="aif_out"`, `node_type $HDA_HOST_INPUT_CLASS`), `gain."1"`, `module-copier."2"`, `dynamic_pipeline 1`, `direction="capture"`. Supports 16/32-bit and stereo + 4ch (`3.1`) mappings.
- **Dependencies:** `input_audio_format.conf`, `output_audio_format.conf`, component defs (`host-copier`, `gain`, `pipeline`), shared attrs via `pipeline-common.conf`.
- **Integration role:** Format-conversion and gain stage for capture paths in modular/dynamic pipelines; likely paired with graph-level links outside this file (no explicit `Object.Base.route` here).
- **Risks:** Capability mismatch if upstream/downstream expects unsupported channel maps/valid bit depths. Dynamic pipeline behavior depends on external manager sequencing.
- **Study notes:** Distinguish from legacy `volume-*` pipelines: this one declares rich format negotiation in-widget rather than simple host/buffer/route chains.

## `sources/multimedia/sof/tools/topology/topology2/include/pipelines/gain-playback.conf`

- **Purpose:** Generic IPC4-style dynamic playback gain pipeline.
- **Important symbols/config:** `host-copier."1"` (`type="aif_in"`, `node_type $HDA_HOST_OUTPUT_CLASS`) converts host formats to internal `32/32`; `gain."1"` handles 16/32-bit I/O; `dynamic_pipeline 1`, `direction="playback"`.
- **Dependencies:** Same pattern as gain-capture (`input_audio_format`, `output_audio_format`, `host-copier`, `gain`, `pipeline`, `pipeline-common`).
- **Integration role:** Playback-side gain + format adaptation unit in dynamic topologies.
- **Risks:** Narrower format table than capture variant (no multichannel map entries here), so reuse across wider channel configs may fail.
- **Study notes:** Useful contrast with `volume-playback.conf`: `gain-playback` is modular/dynamic IPC4-oriented; `volume-playback` is classic static widget-route topology.

## `sources/multimedia/sof/tools/topology/topology2/include/pipelines/passthrough-capture.conf`

- **Purpose:** Minimal capture passthrough from source endpoint buffer directly to host, no processing widgets.
- **Important symbols/config:** `host."capture"` with `aif_out`, single `buffer."1"` (`caps="pass"`), one route `buffer -> host`. Defaults include `format="s32le"`, `direction="capture"`, `period=1000`.
- **Dependencies:** `route.conf`, `buffer.conf`, `host.conf`, `pipeline.conf`, and shared attrs from `pipeline-common.conf`.
- **Integration role:** Baseline/low-complexity capture path template, useful for bring-up or when processing is external.
- **Risks:** Default `s32le` may mismatch expected client format if not overridden. No gain/EQ means no in-pipeline level control.
- **Study notes:** Good control sample for measuring overhead added by `volume-capture` or `eq-iir-volume-capture`.

## `sources/multimedia/sof/tools/topology/topology2/include/pipelines/pipeline-common.conf`

- **Purpose:** Central attribute schema reused by pipeline classes.
- **Important symbols/config:** Defines `instance`, `index`, `channels` (2..8), `format` (`s32le/s24le/s16le/float`), `direction` (`playback/capture`), `period` (333..1000, token `scheduler.word`), `time_domain` (`dma|timer` mapped to tuple `0|1`), `dynamic_pipeline`, `use_chain_dma` (`true|false`), `core_id`.
- **Dependencies:** None beyond alsatplg attribute system and scheduler token semantics.
- **Integration role:** Enforces common constraints and naming across all pipeline class templates in this directory.
- **Risks:** Constraint tightness can silently reject otherwise valid platform use cases (for example period outside 333..1000). `token_ref` coupling means scheduler token interpretation must stay consistent.
- **Study notes:** This file is the first place to check when instantiation fails due to attribute validation errors.

## `sources/multimedia/sof/tools/topology/topology2/include/pipelines/volume-capture.conf`

- **Purpose:** Standard capture pipeline with volume (PGA) control.
- **Important symbols/config:** Mandatory `format`; widgets `host.capture`, `buffer1(host)`, `pga` with `ramp_step_ms=250` and TLV `m50s1`, `buffer2(dai)`; routes `buffer2 -> pga -> buffer1 -> host`.
- **Dependencies:** `route`, `buffer`, `host`, `pipeline`, `volume` component includes + `pipeline-common`.
- **Integration role:** Common capture path where user-controllable input gain is required without EQ.
- **Risks:** Gain ramp and scale are fixed in template; unsuitable defaults can cause slow or coarse UX on some devices.
- **Study notes:** Acts as the direct parent pattern for more complex capture chains (like EQ+volume).

## `sources/multimedia/sof/tools/topology/topology2/include/pipelines/volume-demux-playback.conf`

- **Purpose:** Playback pipeline combining volume and mux/demux processing before sink endpoint.
- **Important symbols/config:** Mandatory `channels`; chain `host -> buffer1 -> pga -> buffer2 -> muxdemux -> buffer3`. `muxdemux` exposes bytes control with `max 304`; pga uses `vtlv_m64s2`.
- **Dependencies:** `route`, `buffer`, `host`, `muxdemux`, `pipeline`, `volume`, `controls/bytes`, plus `pipeline-common`.
- **Integration role:** For playback cases needing channel/path re-routing (demux) plus user volume in one pipeline class.
- **Risks:** Bytes control payload contract for mux/demux is fragile; wrong size/content can misroute channels. `channels` mandatory but detailed channel map policy is external.
- **Study notes:** Check companion mux/demux component docs to decode the `304`-byte control structure.

## `sources/multimedia/sof/tools/topology/topology2/include/pipelines/volume-playback.conf`

- **Purpose:** Standard playback pipeline with volume control.
- **Important symbols/config:** Mandatory `format`; `host.playback` (`aif_in`), `buffer1(host)`, `pga` with TLV `m64s2`, `buffer2(dai)`; straightforward routes `host -> buffer1 -> pga -> buffer2`.
- **Dependencies:** `route`, `buffer`, `host`, `pipeline`, `volume`, and `pipeline-common`.
- **Integration role:** Canonical playback gain stage template for static low-latency pipelines.
- **Risks:** No explicit ramp tuning here (unlike capture variant), so behavior depends on component defaults. Fixed `mips/core/period` defaults may need override per platform.
- **Study notes:** Doxygen-style comments make this a good reference template for naming and usage conventions across topology2 pipeline files.

