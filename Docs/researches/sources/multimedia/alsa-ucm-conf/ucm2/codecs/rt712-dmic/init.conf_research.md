# Research: sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt712-dmic/init.conf

Source group: `group-023098-b9839b4a3e49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/codecs/rt712-dmic/init.conf`

**Purpose**
- Defines codec-specific ALSA UCM2 boot-time mixer initialization for `rt712-dmic`.
- Ensures the digital mic path is selected and capture is enabled at startup.

**Important symbols / configuration**
- `BootSequence [...]`: UCM2 action list run during device init.
- `cset "name='rt712-dmic ADC 25 Mux' 'DMIC1'"`: Routes ADC mux input to `DMIC1`.
- `cset "name='rt712-dmic FU1E Capture Switch' 1"`: Enables capture switch (`1` = on).

**Dependencies**
- ALSA UCM2 parser/runtime must load this profile.
- Underlying kernel/ASoC driver must expose the exact mixer controls:
  - `rt712-dmic ADC 25 Mux`
  - `rt712-dmic FU1E Capture Switch`
- Hardware topology must support a DMIC1 path on this codec variant.

**Integration role**
- Acts as low-level codec bring-up config consumed by higher-level UCM verb/device logic.
- Provides a known capture baseline so user-space audio servers (PipeWire/PulseAudio via ALSA) see a working mic path without manual mixer changes.

**Risks**
- Fragile control-name coupling: renamed controls in newer kernels/topologies will break init silently or log UCM errors.
- Hardcoded `DMIC1` may be wrong for boards wired to a different DMIC input.
- Forcing capture switch on may conflict with power/noise expectations on some platforms.

**Study notes**
- Verify control presence with `amixer -c <card> scontrols` and current values via `amixer cget`.
- Trace when this file is included by checking parent UCM2 codec/card profiles in the same tree.
- If capture fails, first validate mux target options for `ADC 25 Mux` and whether `FU1E` maps to the intended signal chain on this hardware.

