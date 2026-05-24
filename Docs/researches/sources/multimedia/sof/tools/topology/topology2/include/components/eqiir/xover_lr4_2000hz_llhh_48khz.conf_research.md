# Research: sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/xover_lr4_2000hz_llhh_48khz.conf

Source group: `group-026208-bfd3f4d91ce2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/bandpass.conf`
- **Purpose:** Preset IIR EQ blob for a band-pass effect (comment says generated `02-Feb-2023` by `example_iir_eq.m`).
- **Key config/symbols:** `Object.Base.data."iir_eq"` with `SOF4` byte blob; larger body than single-section presets, indicating multiple cascaded sections.
- **Dependencies/integration:** Consumed by SOF topology2 data-object includes and EQ IIR runtime parser.
- **Risks/study notes:** Opaque hex is hard to audit; verify frequency/Q/gain in Octave script outputs before reuse.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/bassboost.conf`
- **Purpose:** Preset IIR EQ blob for bass boost, generated from `example_iir_eq.m` (`02-Feb-2023`).
- **Key config/symbols:** Same `Object.Base.data."iir_eq"` structure and multi-section-sized blob pattern as `bandpass.conf`, but different coefficients.
- **Dependencies/integration:** Included by topologies needing static bass enhancement.
- **Risks/study notes:** Gain boost can reduce headroom; check clipping behavior in full pipeline.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/flat.conf`
- **Purpose:** “Flat response” baseline preset (neutral EQ path).
- **Key config/symbols:** `iir_eq` data blob with shorter size field (`0x58`), consistent with minimal/single-section config.
- **Dependencies/integration:** Useful as control/reference preset in topology experiments.
- **Risks/study notes:** “Flat” still depends on fixed-point quantization; validate true unity response in measurement tools.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_100hz_0db_16khz.conf`
- **Purpose:** 100 Hz 2nd-order high-pass for 16 kHz, 0 dB.
- **Key config/symbols:** `iir_eq` blob; filename encodes cutoff/rate/gain.
- **Dependencies/integration:** Selected when pipeline sample rate is 16 kHz.
- **Risks/study notes:** Wrong-rate use shifts effective cutoff.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_100hz_0db_48khz.conf`
- **Purpose:** 100 Hz 2nd-order high-pass for 48 kHz, 0 dB.
- **Key config/symbols:** Same structure as 16 kHz variant with rate-specific coefficients.
- **Dependencies/integration:** 48 kHz topology path.
- **Risks/study notes:** Easy to mis-pick due to near-identical file names.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_100hz_16db_16khz.conf`
- **Purpose:** 100 Hz high-pass at +16 dB gain (16 kHz), regenerated `04-Feb-2026`.
- **Key config/symbols:** Comment references `sof_example_iir_eq.m`; header bytes differ from older 0/20 dB files, likely updated gain/scaling metadata.
- **Dependencies/integration:** Requires same EQ blob parser; tuned for boosted output.
- **Risks/study notes:** Boost increases overflow/clipping risk; verify limiter/headroom.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_100hz_16db_48khz.conf`
- **Purpose:** 100 Hz high-pass at +16 dB for 48 kHz.
- **Key config/symbols:** Same generator/date pattern as 16 kHz +16 dB variant, with 48 kHz coefficients.
- **Dependencies/integration:** 48 kHz boosted high-pass preset.
- **Risks/study notes:** Confirm gain staging across downstream components.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_100hz_20db_16khz.conf`
- **Purpose:** 100 Hz high-pass, +20 dB, 16 kHz.
- **Key config/symbols:** Older `03-Jun-2024` generation comment; same structural blob shape as other single-section HPFs.
- **Dependencies/integration:** Alternate high-boost preset.
- **Risks/study notes:** +20 dB is aggressive; likely needs strict input level control.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_100hz_20db_48khz.conf`
- **Purpose:** 100 Hz high-pass, +20 dB, 48 kHz.
- **Key config/symbols:** 48 kHz coefficient set for same target response class.
- **Dependencies/integration:** 48 kHz path.
- **Risks/study notes:** Same clipping/headroom concerns as 16 kHz counterpart.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_20hz_0db_16khz.conf`
- **Purpose:** 20 Hz high-pass, 0 dB, 16 kHz.
- **Key config/symbols:** `example_iir_eq.m`-generated low-cutoff HPF.
- **Dependencies/integration:** Common DC/rumble cleanup preset.
- **Risks/study notes:** At 16 kHz, very low cutoff may be sensitive to coefficient quantization.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_20hz_0db_48khz.conf`
- **Purpose:** 20 Hz high-pass, 0 dB, 48 kHz.
- **Key config/symbols:** Same function, 48 kHz coefficient set.
- **Dependencies/integration:** Used in 48 kHz topologies for subsonic removal.
- **Risks/study notes:** Verify phase/latency impact if chained with other filters.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_20hz_16db_16khz.conf`
- **Purpose:** 20 Hz high-pass, +16 dB, 16 kHz (2026 regeneration).
- **Key config/symbols:** Generated via `sof_example_iir_eq.m` command noted in comments.
- **Dependencies/integration:** Boosted low-end shaping preset for 16 kHz streams.
- **Risks/study notes:** Boost plus low cutoff can amplify LF noise and DC-adjacent content.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_20hz_16db_48khz.conf`
- **Purpose:** 20 Hz high-pass, +16 dB, 48 kHz.
- **Key config/symbols:** 48 kHz coefficients paired with 2026 generation flow.
- **Dependencies/integration:** 48 kHz boosted variant.
- **Risks/study notes:** Ensure matching with 48 kHz pipeline only.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_20hz_20db_16khz.conf`
- **Purpose:** 20 Hz high-pass, +20 dB, 16 kHz.
- **Key config/symbols:** Older-generation +20 dB blob.
- **Dependencies/integration:** Optional strong gain profile.
- **Risks/study notes:** Highest clipping risk among 20 Hz presets.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_20hz_20db_48khz.conf`
- **Purpose:** 20 Hz high-pass, +20 dB, 48 kHz.
- **Key config/symbols:** Rate-specific coefficients for the same gain/cutoff target.
- **Dependencies/integration:** 48 kHz variant.
- **Risks/study notes:** Requires careful end-to-end gain budgeting.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_30hz_0db_16khz.conf`
- **Purpose:** 30 Hz high-pass, 0 dB, 16 kHz.
- **Key config/symbols:** Standard single-section `iir_eq` blob pattern.
- **Dependencies/integration:** Midpoint low-cut option between 20 and 40 Hz families.
- **Risks/study notes:** Filename-only parameter encoding invites manual selection errors.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_30hz_0db_48khz.conf`
- **Purpose:** 30 Hz high-pass, 0 dB, 48 kHz.
- **Key config/symbols:** 48 kHz coefficients; generated date `02-Feb-2023`.
- **Dependencies/integration:** 48 kHz topology matching.
- **Risks/study notes:** Confirm expected crossover behavior with speaker protection filters.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_30hz_16db_16khz.conf`
- **Purpose:** 30 Hz high-pass, +16 dB, 16 kHz (2026).
- **Key config/symbols:** Newer generation script naming (`sof_example_iir_eq.m`).
- **Dependencies/integration:** Boosted 30 Hz option for 16 kHz pipelines.
- **Risks/study notes:** Mixed-era blobs in same folder complicate reproducibility tracking.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_30hz_16db_48khz.conf`
- **Purpose:** 30 Hz high-pass, +16 dB, 48 kHz.
- **Key config/symbols:** 48 kHz coefficient counterpart to previous file.
- **Dependencies/integration:** 48 kHz boosted preset.
- **Risks/study notes:** Re-run script with pinned tool versions if bit-exact regeneration is required.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_30hz_20db_16khz.conf`
- **Purpose:** 30 Hz high-pass, +20 dB, 16 kHz.
- **Key config/symbols:** Older 2023-generated +20 dB family.
- **Dependencies/integration:** Aggressive gain option.
- **Risks/study notes:** Validate fixed-point stability under full-scale input.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_30hz_20db_48khz.conf`
- **Purpose:** 30 Hz high-pass, +20 dB, 48 kHz.
- **Key config/symbols:** 48 kHz coefficients for same response target.
- **Dependencies/integration:** 48 kHz high-boost HPF option.
- **Risks/study notes:** High gain may dominate tonal balance unexpectedly.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_40hz_0db_16khz.conf`
- **Purpose:** 40 Hz high-pass, 0 dB, 16 kHz.
- **Key config/symbols:** Same config skeleton; only coefficient block differs from other cutoff families.
- **Dependencies/integration:** Often used for stronger rumble rejection than 20/30 Hz.
- **Risks/study notes:** Check low-frequency content loss against product requirements.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_40hz_0db_48khz.conf`
- **Purpose:** 40 Hz high-pass, 0 dB, 48 kHz.
- **Key config/symbols:** 48 kHz-tuned coefficient set.
- **Dependencies/integration:** 48 kHz deployment variant.
- **Risks/study notes:** Ensure stereo channel consistency when reusing blobs.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_40hz_16db_16khz.conf`
- **Purpose:** 40 Hz high-pass, +16 dB, 16 kHz (2026).
- **Key config/symbols:** Newer script/date metadata plus boosted gain tail values.
- **Dependencies/integration:** 16 kHz boosted low-cut.
- **Risks/study notes:** Boosted HPF can still increase perceived bass via overall level shift; verify intended psychoacoustic effect.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_40hz_16db_48khz.conf`
- **Purpose:** 40 Hz high-pass, +16 dB, 48 kHz.
- **Key config/symbols:** 48 kHz partner to previous preset.
- **Dependencies/integration:** 48 kHz boosted profile.
- **Risks/study notes:** Keep topology comments synchronized with chosen preset to avoid maintenance drift.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_40hz_20db_16khz.conf`
- **Purpose:** 40 Hz high-pass, +20 dB, 16 kHz.
- **Key config/symbols:** 2023-generation high-boost blob.
- **Dependencies/integration:** Strongest gain in 40 Hz family.
- **Risks/study notes:** Prioritize saturation tests.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_40hz_20db_48khz.conf`
- **Purpose:** 40 Hz high-pass, +20 dB, 48 kHz.
- **Key config/symbols:** 48 kHz coefficient set for same gain/cutoff.
- **Dependencies/integration:** 48 kHz aggressive option.
- **Risks/study notes:** Easy to mistake with +16 dB files due tiny byte differences.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_50hz_0db_16khz.conf`
- **Purpose:** 50 Hz high-pass, 0 dB, 16 kHz.
- **Key config/symbols:** Highest cutoff among shown HPF families, single-section blob shape.
- **Dependencies/integration:** Better LF suppression for small speakers/mics.
- **Risks/study notes:** May thin voice/music low end if overused.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_50hz_0db_48khz.conf`
- **Purpose:** 50 Hz high-pass, 0 dB, 48 kHz.
- **Key config/symbols:** 48 kHz-specific coefficient block.
- **Dependencies/integration:** 48 kHz equivalent of previous file.
- **Risks/study notes:** Validate interaction with any external AEC/NS front-ends.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_50hz_16db_16khz.conf`
- **Purpose:** 50 Hz high-pass, +16 dB, 16 kHz (2026 regeneration).
- **Key config/symbols:** `sof_example_iir_eq.m` provenance and newer metadata bytes.
- **Dependencies/integration:** Boosted 50 Hz path for 16 kHz chains.
- **Risks/study notes:** Gain + high cutoff can exaggerate midbass relative balance.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_50hz_16db_48khz.conf`
- **Purpose:** 50 Hz high-pass, +16 dB, 48 kHz.
- **Key config/symbols:** Rate-specific boosted counterpart.
- **Dependencies/integration:** 48 kHz boosted 50 Hz preset.
- **Risks/study notes:** Maintain test vectors per sample rate.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_50hz_20db_16khz.conf`
- **Purpose:** 50 Hz high-pass, +20 dB, 16 kHz.
- **Key config/symbols:** 2023 high-gain profile.
- **Dependencies/integration:** Extreme-gain option for 16 kHz.
- **Risks/study notes:** Highest practical overload risk in this folder’s HPF set.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/highpass_50hz_20db_48khz.conf`
- **Purpose:** 50 Hz high-pass, +20 dB, 48 kHz.
- **Key config/symbols:** 48 kHz coefficient equivalent.
- **Dependencies/integration:** 48 kHz aggressive variant.
- **Risks/study notes:** Add explicit naming in top-level topology to avoid accidental deployment.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/loudness.conf`
- **Purpose:** Multi-band loudness effect preset (comment: created `02-Feb-2023`).
- **Key config/symbols:** Much larger blob (`0xcc`), `iir_eq` object, and multiple repeated section blocks consistent with cascaded filters/shelves.
- **Dependencies/integration:** Intended for full loudness processing pipeline, not simple single biquad insertion.
- **Risks/study notes:** Complex response and gain staging; requires listening tests plus response plots.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/passthrough.conf`
- **Purpose:** Pass-through/no-EQ preset.
- **Key config/symbols:** `iir_eq` blob includes sentinel-like values (`0xff...`) in config area, likely selecting neutral behavior.
- **Dependencies/integration:** Safe fallback preset in topology switch tables.
- **Risks/study notes:** Confirm that “passthrough” is truly bit-transparent in target format/path.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/xover_lr4_2000hz_hhll_48khz.conf`
- **Purpose:** Linkwitz-Riley 4th-order crossover bank at 2 kHz, 48 kHz (`hhll` routing variant), generated `08-Sep-2025` with `sof_example_lr4.m`.
- **Key config/symbols:** Uses `Object.Base.data."IIR"` (uppercase label) and large `0xcc` blob with two filter-pair groups.
- **Dependencies/integration:** For multiband/speaker crossover topologies needing specific high/high/low/low arrangement.
- **Risks/study notes:** Channel band-order semantics are filename-driven; wiring mistakes can swap bands.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/xover_lr4_2000hz_lhlh_48khz.conf`
- **Purpose:** Same LR4 2 kHz crossover family, `lhlh` band arrangement.
- **Key config/symbols:** Same generator/date and blob size class; differs in control/order metadata bytes versus `hhll`.
- **Dependencies/integration:** Used when channel assignment alternates low/high.
- **Risks/study notes:** Must match downstream mixer/amp channel map exactly.

### `sources/multimedia/sof/tools/topology/topology2/include/components/eqiir/xover_lr4_2000hz_llhh_48khz.conf`
- **Purpose:** LR4 2 kHz crossover variant with `llhh` ordering.
- **Key config/symbols:** Same overall coefficient bank family and `IIR` data object style.
- **Dependencies/integration:** Suitable for topologies expecting low/low then high/high channel layout.
- **Risks/study notes:** Three near-identical crossover files are easy to confuse; enforce explicit preset naming in topology includes.

