# Research: sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_4x_48000Hz_to_11025Hz.h

Source group: `group-025735-1888302c8a4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_48000Hz_to_32000Hz.h`
- **Purpose:** Farrow ASRC coefficient table for 48 kHz → 32 kHz conversion.
- **Key symbols/config:** `coeff48000to32000[]`, `NUM_FILTERS=6`, `FILTER_LENGTH=80`, `alpha=8.0`, `gamma=0.452`, entries wrapped by `CONVERT_COEFF(...)`.
- **Dependencies:** Relies on `int32_t`, `__cold_rodata`, and `CONVERT_COEFF` definitions from shared ASRC headers.
- **Integration role:** Selected by ASRC runtime when source/sink rates match 48k/32k; provides fixed polynomial/filter taps only (no control logic).
- **Risks:** Large-magnitude constants make Q-format assumptions critical; comment labels repeatedly saying `Filter #1` after the first block are easy to misread during manual review.
- **Study notes:** Verify table length matches `NUM_FILTERS * FILTER_LENGTH` interpretation used by loader/interleaver; confirm coefficient ordering expected by the Farrow kernel.

### `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_48000Hz_to_44100Hz.h`
- **Purpose:** Farrow ASRC coefficients for 48 kHz → 44.1 kHz conversion.
- **Key symbols/config:** `coeff48000to44100[]`, `NUM_FILTERS=7`, `FILTER_LENGTH=64`, `alpha=8.15`, `gamma=0.456`.
- **Dependencies:** Same macro/type dependencies (`CONVERT_COEFF`, `__cold_rodata`, `int32_t`).
- **Integration role:** Covers a common 160:147-ish family conversion path used in mixed 48k/44.1k systems.
- **Risks:** High dynamic range coefficients increase sensitivity to scaling/rounding changes in `CONVERT_COEFF`; repeated block comment title (`Filter #1`) is misleading metadata.
- **Study notes:** Good candidate for regression checks against spectral metrics (alias suppression, passband ripple) after any coefficient-generation or fixed-point format change.

### `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_48000Hz_to_48000Hz.h`
- **Purpose:** Coefficients for 48 kHz → 48 kHz Farrow path (same nominal rate, fractional-delay capable path).
- **Key symbols/config:** `coeff48000to48000[]`, `NUM_FILTERS=7`, `FILTER_LENGTH=48`, `alpha=7.15`, `gamma=0.458`.
- **Dependencies:** Same ASRC coefficient infrastructure macros and integer format.
- **Integration role:** Used when nominal rates match but ASRC path still needs fractional phase handling/timing adaptation.
- **Risks:** Easy to assume identity/no-op; this table is nontrivial and can affect latency/phase/noise if altered.
- **Study notes:** Validate against “transparent pass-through” expectations (THD+N/noise floor/phase) rather than assuming bit-exact behavior.

### `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_4x_24000Hz_to_08000Hz.h`
- **Purpose:** `4x` coefficient-set variant for 24 kHz → 8 kHz conversion.
- **Key symbols/config:** `coeff24000to08000[]`, `NUM_FILTERS=4`, `FILTER_LENGTH=128`, `alpha=6.2`, `gamma=0.454`.
- **Dependencies:** Same static-table macro chain; uses 2025 copyright block (newer generation lineage).
- **Integration role:** Downsampling path for 3:1 ratio in the `4x` coefficient family.
- **Risks:** Very long table size raises copy/paste and indexing risk; wrong table selection can silently degrade voice-band quality.
- **Study notes:** Confirm parser expects this file’s explicit sequential filter-block comments (`Filter #1`…`#32`) and tap packing layout.

### `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_4x_24000Hz_to_16000Hz.h`
- **Purpose:** `4x` Farrow coefficients for 24 kHz → 16 kHz conversion.
- **Key symbols/config:** `coeff24000to16000[]`, `NUM_FILTERS=6`, `FILTER_LENGTH=80`, `alpha=6.8`, `gamma=0.460`.
- **Dependencies:** Shared macro/type infrastructure as other ASRC coefficient headers.
- **Integration role:** 3:2 resampling path in the `4x` bank, relevant for telephony/wideband interop pipelines.
- **Risks:** Large coefficients near center regions imply sensitivity to fixed-point headroom and accumulator width.
- **Study notes:** Compare against non-`4x` families for the same ratio to understand why this profile is split (quality/perf mode differences likely handled outside this file).

### `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_4x_44100Hz_to_48000Hz.h`
- **Purpose:** `4x` coefficient set for 44.1 kHz → 48 kHz upsampling.
- **Key symbols/config:** `coeff44100to48000[]`, `NUM_FILTERS=7`, `FILTER_LENGTH=64`, `alpha=7.8`, `gamma=0.459`.
- **Dependencies:** `CONVERT_COEFF`, `__cold_rodata`, fixed-point integer representation.
- **Integration role:** Core bridge path between 44.1k and 48k ecosystems in the `4x` table family.
- **Risks:** This path is commonly exercised; any coefficient drift can create broad audible regressions and interoperability issues.
- **Study notes:** Pair analysis with the inverse direction tables during validation to check for asymmetry-induced quality differences.

### `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_4x_48000Hz_to_08000Hz.h`
- **Purpose:** `4x` coefficients for strong downsampling 48 kHz → 8 kHz.
- **Key symbols/config:** `coeff48000to08000[]`, `NUM_FILTERS=4`, `FILTER_LENGTH=128`, `alpha=5.6`, `gamma=0.4155`.
- **Dependencies:** Same ASRC coefficient macro and storage conventions.
- **Integration role:** Narrowband output path from 48k sources; likely critical for voice/low-bandwidth endpoints.
- **Risks:** Aggressive decimation ratio increases alias-rejection demands; metadata/ordering mistakes will be audible quickly.
- **Study notes:** Focus review on stopband behavior expectations and consistency with other 8k-target tables.

### `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_4x_48000Hz_to_11025Hz.h`
- **Purpose:** `4x` coefficients for 48 kHz → 11.025 kHz conversion.
- **Key symbols/config:** `coeff48000to11025[]`, `NUM_FILTERS=4`, `FILTER_LENGTH=96`, `alpha=5.7`, `gamma=0.417`.
- **Dependencies:** Standard ASRC coefficient macros/types.
- **Integration role:** Non-integer-ratio downsampling path serving 11.025k endpoints/content families.
- **Risks:** Less common target rate can get weaker test coverage; subtle quality regressions may go unnoticed.
- **Study notes:** Ensure this table is included in automated rate-pair coverage, not only “popular” 8k/16k/44.1k/48k cases.

### `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_4x_48000Hz_to_12000Hz.h`
- **Purpose:** `4x` coefficients for 48 kHz → 12 kHz conversion.
- **Key symbols/config:** `coeff48000to12000[]`, `NUM_FILTERS=4`, `FILTER_LENGTH=96`, `alpha=5.7`, `gamma=0.424`.
- **Dependencies:** Same static coefficient infrastructure as sibling headers.
- **Integration role:** Quarter-rate downsampling path from 48k in the `4x` bank.
- **Risks:** Close relationship to nearby rate targets (8k/11.025k/16k) makes table mix-ups possible if selector mapping is wrong.
- **Study notes:** Cross-check rate-pair dispatch keys and naming conventions (`08000`, `12000`) to prevent runtime table mis-selection.

