# Research: sources/multimedia/pipewire/src/daemon/filter-chain/sink-virtual-surround-7.1-hesuvi.conf

Source group: `group-025611-c8367a87c4af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/daemon/filter-chain/22-onnx-vad.conf`
- **Purpose:** Example mono VAD pipeline using an ONNX model to drive a noise gate.
- **Important symbols/config:** `libpipewire-module-filter-chain`; `audio.rate=16000`; `node.latency="512/16000"`; ONNX node with `blocksize=512`, tensor mappings (`input`, `state`, `sr`), `retain=64`, and control output `speech` wired to `noisegate:Level`.
- **Dependencies:** PipeWire filter-chain ONNX support; local model file path (`/home/wim/.../silero_vad.onnx`).
- **Integration role:** Creates `capture.neural` -> processing graph -> `playback.neural`, mono in/out.
- **Risks:** Hardcoded user-local model path; tensor dimensions and blocksize must match model expectations; gating thresholds may clip quiet speech.
- **Study notes:** Good reference for stateful ONNX inference in-stream (`state`/`stateN`) and control-signal sidechaining.

## `sources/multimedia/pipewire/src/daemon/filter-chain/35-ebur128.conf`
- **Purpose:** Stereo loudness normalization using EBU R128 metering plus gain conversion.
- **Important symbols/config:** `ebur128` meter; two `lufs2gain` nodes with `"Target LUFS"=-16.0`; per-channel `linear` gain nodes.
- **Dependencies:** Builtin `ebur128`, `lufs2gain`, `linear` filters in PipeWire.
- **Integration role:** Sink-style effect (`media.class=Audio/Sink`) with passive playback node.
- **Risks:** Uses global LUFS for both channels (not channel-specific loudness); aggressive target can pump dynamics.
- **Study notes:** Demonstrates control-path wiring (`Global LUFS` -> `Gain`) separate from audio-path wiring.

## `sources/multimedia/pipewire/src/daemon/filter-chain/36-dcblock.conf`
- **Purpose:** Remove DC offset, then apply a short startup gain ramp to avoid clicks.
- **Important symbols/config:** `dcblock` with `"R"=0.995`; `ramp` from 0->1 over `0.020s`; per-channel `mult` nodes.
- **Dependencies:** Builtin `dcblock`, `ramp`, `mult`.
- **Integration role:** Stereo sink effect with passive output node.
- **Risks:** Fixed `R` may be suboptimal for all content; ramp only handles start transient, not runtime discontinuities.
- **Study notes:** Clear example of combining signal cleanup and anti-click conditioning.

## `sources/multimedia/pipewire/src/daemon/filter-chain/demonic.conf`
- **Purpose:** Creative effects chain (delay -> pitch shift -> reverb).
- **Important symbols/config:** LADSPA plugins `revdelay_1605`, `am_pitchshift_1433`, `g2reverb`; controls like delay time, pitch shift, damping/reverb tail.
- **Dependencies:** LADSPA host support and those specific plugin IDs available in LADSPA path.
- **Integration role:** Two-channel effect node pair (`effect_input/output.filter-chain-demonic`).
- **Risks:** Plugin availability is system-dependent; no `media.class` defaults may affect discoverability/routing.
- **Study notes:** Useful LADSPA chaining template with explicit plugin+label selection.

## `sources/multimedia/pipewire/src/daemon/filter-chain/meson.build`
- **Purpose:** Build/install and validate selected filter-chain example configs.
- **Important symbols/config:** `conf_files` list; `configure_file(...)`; per-file `test('validate-json-filter-chain-*', spa_json_dump_exe, ...)`.
- **Dependencies:** Meson, `spa_json_dump_exe`, `conf_config`, install dir `pipewire_confdatadir/filter-chain`.
- **Integration role:** Controls which examples are packaged/tested during build.
- **Risks:** Only listed files are installed/tested; newer configs in directory (e.g., `22-onnx-vad.conf`, `35-ebur128.conf`, `36-dcblock.conf`, spatializer files) are not in this list.
- **Study notes:** This file is the authoritative packaging gate for sample config distribution.

## `sources/multimedia/pipewire/src/daemon/filter-chain/sink-dolby-pro-logic-ii.conf`
- **Purpose:** Encode 5.1 input into Lt/Rt stereo using Dolby Pro Logic II-style matrixing.
- **Important symbols/config:** Copies for FC/LFE; Hilbert-phase convolvers for surrounds; two mixers with fixed matrix gains.
- **Dependencies:** Builtin `copy`, `convolver` with `/hilbert` impulse, `mixer`.
- **Integration role:** 6-channel sink input -> 2-channel passive output.
- **Risks:** Matrix coefficients are static (no content-adaptive steering); relies on `/hilbert` resource availability.
- **Study notes:** Strong reference for channel-matrix encode design using explicit gain constants.

## `sources/multimedia/pipewire/src/daemon/filter-chain/sink-dolby-surround.conf`
- **Purpose:** Encode surround content into stereo Dolby Surround-style Lt/Rt.
- **Important symbols/config:** `mixer_fc` (center fold), `mixer_s` + `s_phased` Hilbert processing, final Lt/Rt mixers with ±0.707 gains.
- **Dependencies:** Builtin `mixer`, `convolver` (`/hilbert`).
- **Integration role:** Accepts 6-channel sink input, outputs 2-channel passive stereo.
- **Risks:** LFE channel is declared in capture channel map but not explicitly processed in graph.
- **Study notes:** Simpler than Pro Logic II config; highlights phased surround fold-in approach.

## `sources/multimedia/pipewire/src/daemon/filter-chain/sink-eq6.conf`
- **Purpose:** 6-band stereo sink EQ.
- **Important symbols/config:** Cascaded biquad nodes (`bq_lowshelf`, 4x `bq_peaking`, `bq_highshelf`) with neutral default gains.
- **Dependencies:** Builtin biquad filter labels.
- **Integration role:** Stereo sink effect with passive output.
- **Risks:** No explicit `inputs`/`outputs` in `filter.graph`; behavior depends on filter-chain defaults/autowiring.
- **Study notes:** Baseline manual-EQ scaffold; tuning is entirely control-value driven.

## `sources/multimedia/pipewire/src/daemon/filter-chain/sink-make-LFE.conf`
- **Purpose:** Convert stereo sink to 3-channel output (FL/FR/LFE) by deriving sub channel from summed L+R.
- **Important symbols/config:** Input/output channel copies; mixer with 0.5/0.5 gains; `bq_lowpass` at 150 Hz for LFE.
- **Dependencies:** Builtin `copy`, `mixer`, `bq_lowpass`.
- **Integration role:** `Audio/Sink` capture (stereo) to passive playback with `audio.position=[FL FR LFE]`.
- **Risks:** Fixed crossover and level may not align with target speaker/bass management.
- **Study notes:** Good minimal example of channel expansion plus frequency split.

## `sources/multimedia/pipewire/src/daemon/filter-chain/sink-matrix-spatialiser.conf`
- **Purpose:** Stereo widening/spatial enhancement sink using LADSPA Matrix Spatialiser.
- **Important symbols/config:** LADSPA plugin `matrix_spatialiser_1422`, label `matrixSpatialiser`, control `"Width"=80`.
- **Dependencies:** LADSPA plugin presence and PipeWire LADSPA support.
- **Integration role:** 2-in/2-out stereo effect sink with passive output.
- **Risks:** External plugin dependency; one control exposed, so behavior tuning is limited in this file.
- **Study notes:** Compact pattern for single-plugin LADSPA wrapping.

## `sources/multimedia/pipewire/src/daemon/filter-chain/sink-mix-FL-FR.conf`
- **Purpose:** Downmix stereo FL/FR into single FL output channel.
- **Important symbols/config:** Single `mixer` node with equal 0.5 gains.
- **Dependencies:** Builtin `mixer`.
- **Integration role:** Stereo sink input to mono passive output (`stream.dont-remix=true`).
- **Risks:** Simple sum can reduce stereo cues and may still clip on correlated peaks.
- **Study notes:** Canonical minimal remap/downmix config.

## `sources/multimedia/pipewire/src/daemon/filter-chain/sink-upmix-5.1-filter.conf`
- **Purpose:** Upmix stereo to 5.1 using sum/difference logic, filtering, and rear phase/delay treatment.
- **Important symbols/config:** `mixF` for center/sub source; `param_eq` dual-channel FC/LFE filtering; `subR` difference mixer; optional delay vs Hilbert convolver for rears; output order FL FR FC LFE RL RR.
- **Dependencies:** Builtin `copy`, `mixer`, `param_eq`, `delay`, `convolver` (`/hilbert`).
- **Integration role:** Stereo sink input to 6-channel passive output with `dont-remix`.
- **Risks:** Hardcoded crossover/gain choices; commented alternatives increase maintenance ambiguity; `/hilbert` dependency.
- **Study notes:** Most instructive example here for complex graph topology and optional processing branches.

## `sources/multimedia/pipewire/src/daemon/filter-chain/sink-virtual-surround-5.1-kemar.conf`
- **Purpose:** Binaural virtualization of 5.1 to stereo via HRIR convolution.
- **Important symbols/config:** Per-source-channel convolvers using `hrir_kemar/hrir-kemar.wav` channels; L/R mixers combine all convolved streams.
- **Dependencies:** HRIR WAV asset availability and channel layout correctness.
- **Integration role:** 6-channel sink input -> stereo passive headphone-style output.
- **Risks:** Relative asset path may fail depending on runtime working/config paths; no explicit per-channel gain normalization.
- **Study notes:** Straightforward per-channel HRIR mapping model.

## `sources/multimedia/pipewire/src/daemon/filter-chain/sink-virtual-surround-7.1-hesuvi.conf`
- **Purpose:** Binaural virtualization of 7.1 to stereo using HeSuVi 14-channel impulse set.
- **Important symbols/config:** `convolver2` nodes with two impulses each (L/R ears); fixed channel indices into `hesuvi.wav`; FC boosted (`gain=2.0`).
- **Dependencies:** `convolver2` support and local absolute file `/home/wim/src/pipewire/hrir_hesuvi/hesuvi.wav`.
- **Integration role:** 8-channel sink input -> stereo passive output through final L/R mixers.
- **Risks:** Hardcoded absolute path and assumed HeSuVi channel ordering; FC gain boost may imbalance mix.
- **Study notes:** Good example of dual-impulse convolver configuration for binaural rendering.

## `sources/multimedia/pipewire/src/daemon/filter-chain/source-duplicate-FL.conf`
- **Purpose:** Create a source that duplicates mono FL input into stereo FL/FR output.
- **Important symbols/config:** `copyIL` fan-out via `copyOL`/`copyOR`; explicit comment about teeing only from nodes.
- **Dependencies:** Builtin `copy`.
- **Integration role:** Passive capture side (mono) and active playback side as `Audio/Source`.
- **Risks:** Strictly duplicates signal, no decorrelation; may sound centered but not spacious.
- **Study notes:** Useful for understanding source-oriented remap (opposite direction of sink remap examples).

## `sources/multimedia/pipewire/src/daemon/filter-chain/source-rnnoise.conf`
- **Purpose:** Noise-suppressing microphone source using RNNoise LADSPA.
- **Important symbols/config:** LADSPA plugin `librnnoise_ladspa`, label `noise_suppressor_stereo`, control `"VAD Threshold (%)" 50.0`.
- **Dependencies:** RNNoise LADSPA binary discoverable via `LADSPA_PATH` or system LADSPA dirs.
- **Integration role:** Passive input effect node producing `Audio/Source` playback node.
- **Risks:** `nofail` can hide plugin-load issues; threshold tuning is environment-sensitive.
- **Study notes:** Includes practical plugin resolution notes directly in config comments.

## `sources/multimedia/pipewire/src/daemon/filter-chain/spatializer-7.1.conf`
- **Purpose:** Render 7.1 channels to stereo headphones with SOFA-based spatialization per channel.
- **Important symbols/config:** Eight `sofa`/`spatializer` nodes with azimuth/elevation/radius controls; per-channel outputs mixed into L/R mixers.
- **Dependencies:** SOFA plugin support and local SOFA file (`~/.config/hrtf-sofa/hrtf b_nh724.sofa`).
- **Integration role:** 8-channel sink input -> stereo passive output.
- **Risks:** File path contains spaces and user-home expansion requirements; mixed separator style in `inputs` array may be parser-sensitive across environments.
- **Study notes:** Most explicit example of positional parameterization (azimuth/elevation) in this set.

## `sources/multimedia/pipewire/src/daemon/filter-chain/spatializer-single.conf`
- **Purpose:** Single virtual 3D source to stereo output for spatial effect testing.
- **Important symbols/config:** One `sofa` spatializer node with adjustable azimuth/elevation/radius controls.
- **Dependencies:** SOFA plugin and referenced SOFA file.
- **Integration role:** Mono `FC` sink input transformed to stereo passive output.
- **Risks:** Runtime depends on valid SOFA path; single-source setup is test-oriented, not full surround processing.
- **Study notes:** Minimal sandbox for experimenting with spatial controls before scaling to multi-channel layouts.

