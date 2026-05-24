# Research: sources/multimedia/sof/tools/topology/topology2/include/components/eqfir/passthrough.conf

Source group: `group-026207-4f941494ed54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/multimedia/sof/tools/topology/topology2/include/components/eqfir/flat.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/topology/topology2/include/components/eqfir/flat.conf)
- Purpose: Preset FIR-EQ blob for a neutral/flat response in topology2 controls.
- Important symbols/configuration: Defines `Object.Base.data."fir_eq"` with `SOF4` ABI-prefixed bytes. Decoded FIR payload fields are `size=56`, `channels_in_config=2`, `number_of_responses=1`, `assign_response=[0,0]`. Response 0 has `filter_length=4`, `output_shift=-1`, taps `[16384, 0, 0, 0]` (Q1.15 unity).
- Dependencies: Consumed by EQFIR bytes controls (`IncludeByKey`) and interpreted by SOF FIR ABI (`struct sof_eq_fir_config` semantics from `src/include/user/eq.h`).
- Integration role: One selectable preset (`"flat"`) for EQFIR control blobs in bench/pipeline topology includes.
- Risks: Binary blob is opaque in review; manual byte edits can silently break ABI alignment or channel mapping.
- Study notes: This is effectively a unity FIR like pass-through filtering, but routed through normal response index `0` rather than disable sentinel.

## [sources/multimedia/sof/tools/topology/topology2/include/components/eqfir/loudness.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/topology/topology2/include/components/eqfir/loudness.conf)
- Purpose: Loudness-enhancement FIR preset (strongly shaped response) generated from `example_fir_eq.m`.
- Important symbols/configuration: `Object.Base.data."fir_eq"` blob decodes to `size=584`, `channels_in_config=4`, `number_of_responses=2`, `assign_response=[1,1,1,1]`. Response 0 is flat fallback (`flen=4`, shift `-1`, unity tap). Response 1 is active loudness filter (`flen=252`, shift `0`, Q1.15 taps, min/max about `-5714/+27839`).
- Dependencies: Same FIR-EQ ABI and EQFIR component parser; selectable through `BENCH_EQFIR_PARAMS` include-by-key mapping.
- Integration role: Multi-response blob where all configured channels choose response index `1`; response index `0` remains embedded as an alternate.
- Risks: Larger tap count increases CPU cost and latency vs short FIR presets; 4-channel assignment assumes channel layout compatibility where used.
- Study notes: Contains near-symmetric long-tap data typical of designed magnitude-shaping FIR; useful reference for multi-response blob structure.

## [sources/multimedia/sof/tools/topology/topology2/include/components/eqfir/midboost.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/topology/topology2/include/components/eqfir/midboost.conf)
- Purpose: Mid-band boost FIR preset.
- Important symbols/configuration: `Object.Base.data."fir_eq"` decodes to `size=128`, `channels_in_config=2`, `number_of_responses=1`, `assign_response=[0,0]`. Single response has `filter_length=40`, `output_shift=1`, signed Q1.15 taps (min/max about `-6425/+27898`).
- Dependencies: Parsed by EQFIR module using FIR blob layout from SOF ABI; selected via include-by-key control entries.
- Integration role: Lightweight non-flat tonal preset for stereo EQFIR controls.
- Risks: Nontrivial gain shape can clip downstream if pipeline headroom is tight; output shift and tap scaling must stay coherent with expected gain staging.
- Study notes: Good compact example of one-response non-unity FIR blob with real coefficient payload.

## [sources/multimedia/sof/tools/topology/topology2/include/components/eqfir/passthrough.conf](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/tools/topology/topology2/include/components/eqfir/passthrough.conf)
- Purpose: Explicit bypass preset for EQFIR control.
- Important symbols/configuration: Decodes to `size=56`, `channels_in_config=2`, `number_of_responses=1`, `assign_response=[-1,-1]`. Includes unity response data (`flen=4`, shift `-1`, taps `[16384,0,0,0]`), but channel assignment sentinel `-1` marks channels as unequalized.
- Dependencies: Same topology control plumbing; this file is the common `"default"` mapping in EQFIR bytes controls.
- Integration role: Safe default to keep EQFIR present in graph while functionally bypassed.
- Risks: Confusion with `flat.conf`: both carry unity taps, but behavior differs due to assignment (`-1` bypass vs `0` apply response).
- Study notes: Key file for understanding EQFIR “enabled neutral” vs “disabled/bypass” semantics in SOF blobs.

