# Research: sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_4x_48000Hz_to_44100Hz.h

Source group: `group-025736-471ca0d92ad6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_4x_48000Hz_to_16000Hz.h`
- **Purpose:** Fixed coefficient table for ASRC conversion `48 kHz -> 16 kHz` in the Farrow `4x` coefficient set.
- **Important symbols/configuration:** `coeff48000to16000[]`, `__cold_rodata`, `int32_t`, `CONVERT_COEFF(...)`; header metadata says `NUM_FILTERS=5`, `FILTER_LENGTH=96`, `alpha=5.7`, `gamma=0.443`.
- **Dependencies:** Requires macro/type definitions from surrounding ASRC code (`CONVERT_COEFF`, `__cold_rodata`, `int32_t`) and a caller that interprets packed filter/phase ordering.
- **Integration role:** Data-only include used by ASRC coefficient/parameter registry for this exact rate pair.
- **Risks:** Any mismatch with paired param header (`96,5`) or expected layout causes wrong indexing/audio artifacts; large magnitudes demand correct fixed-point scaling.
- **Study notes:** Organized as 24 filter blocks, each contributing 4 taps per polynomial branch (branches 5..1), totaling `5*96` entries.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_4x_48000Hz_to_22050Hz.h`
- **Purpose:** Farrow coefficient table for `48 kHz -> 22.05 kHz`.
- **Important symbols/configuration:** `coeff48000to22050[]`; metadata `NUM_FILTERS=5`, `FILTER_LENGTH=80`, `alpha=6.9`, `gamma=0.440`.
- **Dependencies:** Same ASRC coefficient macros/typing conventions as other tables.
- **Integration role:** Selected when pipeline requests 48k/22.05k conversion.
- **Risks:** Must stay consistent with param file (`80,5`); coefficient ordering is positional and fragile.
- **Study notes:** 20 phase/filter blocks with 20 values each (`5` branches × `4` coefficients per block).

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_4x_48000Hz_to_24000Hz.h`
- **Purpose:** Farrow coefficient table for `48 kHz -> 24 kHz`.
- **Important symbols/configuration:** `coeff48000to24000[]`; metadata `NUM_FILTERS=5`, `FILTER_LENGTH=80`, `alpha=7.5`, `gamma=0.440`.
- **Dependencies:** ASRC fixed-point conversion macros and shared Farrow runtime.
- **Integration role:** Core lookup table for half-rate downsampling path in this coefficient family.
- **Risks:** Silent degradation if tap count/order drifts from caller assumptions; hand edits are high-risk.
- **Study notes:** Same structural packing as 48k->22.05k but different tuned values.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_4x_48000Hz_to_32000Hz.h`
- **Purpose:** Farrow coefficient table for `48 kHz -> 32 kHz`.
- **Important symbols/configuration:** `coeff48000to32000[]`; metadata `NUM_FILTERS=6`, `FILTER_LENGTH=80`, `alpha=8.0`, `gamma=0.452`.
- **Dependencies:** Same macro/type environment; runtime must support 6 polynomial branches for this table.
- **Integration role:** Provides 48k->32k conversion taps where 3:2 ratio is needed.
- **Risks:** Param mismatch risk with paired file (`80,6`); higher branch count increases indexing sensitivity.
- **Study notes:** Blocks include branches `6..1` (24 coefficients per block), unlike 5-branch tables.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_4x_48000Hz_to_44100Hz.h`
- **Purpose:** Farrow coefficient table for near-unity conversion `48 kHz -> 44.1 kHz`.
- **Important symbols/configuration:** `coeff48000to44100[]`; metadata `NUM_FILTERS=7`, `FILTER_LENGTH=64`, `alpha=8.15`, `gamma=0.456`.
- **Dependencies:** Same ASRC macro/type dependencies; runtime must handle 7 branches.
- **Integration role:** Critical table for common 48k↔44.1k interoperability path.
- **Risks:** Very large coefficients and high branch count make fixed-point precision and overflow discipline important.
- **Study notes:** 16 blocks, each with 28 values (`7` branches × `4` coeffs), totaling `7*64`.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_coeff_4x_48000Hz_to_48000Hz.h`
- **Purpose:** Farrow coefficient table for identity-rate path `48 kHz -> 48 kHz`.
- **Important symbols/configuration:** `coeff48000to48000[]`; metadata `NUM_FILTERS=7`, `FILTER_LENGTH=48`, `alpha=7.15`, `gamma=0.458`.
- **Dependencies:** Same shared ASRC coefficient infrastructure.
- **Integration role:** Used for same-rate ASRC mode where fractional-delay/pipeline consistency is still required.
- **Risks:** Easy to assume “bypass”; but table still must align with engine expectations (`48,7`) to avoid phase/timing errors.
- **Study notes:** Shorter length than other 7-branch table (48 vs 64), indicating reduced tap span for this case.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_param_24000Hz_to_08000Hz.h`
- **Purpose:** Parameter tuple for `24 kHz -> 8 kHz`.
- **Important symbols/configuration:** `{ 128, 4 }` (filter length, number of filters/branches).
- **Dependencies:** Consumed by ASRC table-selection/initialization code alongside matching coefficient header.
- **Integration role:** Declares shape of coefficient matrix for this rate pair.
- **Risks:** If tuple diverges from coefficient file, runtime indexing breaks.
- **Study notes:** Large length with low branch count suggests heavier FIR span, simpler polynomial order.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_param_24000Hz_to_16000Hz.h`
- **Purpose:** Parameter tuple for `24 kHz -> 16 kHz`.
- **Important symbols/configuration:** `{ 80, 6 }`.
- **Dependencies:** Must match paired coefficient array dimensions.
- **Integration role:** ASRC uses this metadata to size loops/state access.
- **Risks:** Wrong values cause misread taps and distortion/crashes.
- **Study notes:** Higher branch count than many 48k downconversions.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_param_44100Hz_to_48000Hz.h`
- **Purpose:** Parameter tuple for `44.1 kHz -> 48 kHz`.
- **Important symbols/configuration:** `{ 64, 7 }`.
- **Dependencies:** Works with corresponding 44.1->48 coefficient table.
- **Integration role:** Defines runtime dimensions for this widely used upsampling path.
- **Risks:** 7-branch configuration requires strict caller support.
- **Study notes:** Mirrors complexity seen in 48->44.1 direction.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_param_48000Hz_to_08000Hz.h`
- **Purpose:** Parameter tuple for `48 kHz -> 8 kHz`.
- **Important symbols/configuration:** `{ 128, 4 }`.
- **Dependencies:** Coupled to 48k->8k coefficient asset.
- **Integration role:** Shape metadata for large-ratio downsampling.
- **Risks:** Copy/paste errors across many similar headers are plausible.
- **Study notes:** Same tuple as 24k->8k.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_param_48000Hz_to_11025Hz.h`
- **Purpose:** Parameter tuple for `48 kHz -> 11.025 kHz`.
- **Important symbols/configuration:** `{ 96, 4 }`.
- **Dependencies:** Must align with the 48k->11.025k coeff table.
- **Integration role:** Drives coefficient indexing dimensions.
- **Risks:** Non-integer ratio path is sensitive to wrong metadata.
- **Study notes:** Moderate length, low branch count.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_param_48000Hz_to_12000Hz.h`
- **Purpose:** Parameter tuple for `48 kHz -> 12 kHz`.
- **Important symbols/configuration:** `{ 96, 4 }`.
- **Dependencies:** Paired coefficient table and ASRC loader.
- **Integration role:** Runtime shape descriptor for this conversion path.
- **Risks:** Dimension mismatch gives incorrect phase/tap traversal.
- **Study notes:** Same tuple as 48k->11.025k, but coefficients differ.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_param_48000Hz_to_16000Hz.h`
- **Purpose:** Parameter tuple for `48 kHz -> 16 kHz`.
- **Important symbols/configuration:** `{ 96, 5 }`.
- **Dependencies:** Must match `coeff48000to16000[]`.
- **Integration role:** Declares loops/matrix dimensions for this common downsample.
- **Risks:** Central path; regression impact high if params drift.
- **Study notes:** Matches metadata in the corresponding coeff header comment.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_param_48000Hz_to_22050Hz.h`
- **Purpose:** Parameter tuple for `48 kHz -> 22.05 kHz`.
- **Important symbols/configuration:** `{ 80, 5 }`.
- **Dependencies:** Paired with `coeff48000to22050[]`.
- **Integration role:** Provides dimensions for near-half-rate, non-integer-ratio conversion.
- **Risks:** Incorrect tuple causes subtle quality issues before obvious failure.
- **Study notes:** Same dimensions as 48k->24k, different coefficient tuning.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_param_48000Hz_to_24000Hz.h`
- **Purpose:** Parameter tuple for `48 kHz -> 24 kHz`.
- **Important symbols/configuration:** `{ 80, 5 }`.
- **Dependencies:** Must stay synchronized with `coeff48000to24000[]`.
- **Integration role:** Runtime shape metadata for half-rate conversion.
- **Risks:** Any manual refactor of coefficient headers must update this pair.
- **Study notes:** Identical tuple to 48k->22.05k.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_param_48000Hz_to_32000Hz.h`
- **Purpose:** Parameter tuple for `48 kHz -> 32 kHz`.
- **Important symbols/configuration:** `{ 80, 6 }`.
- **Dependencies:** Coupled with `coeff48000to32000[]`.
- **Integration role:** Enables 6-branch runtime setup.
- **Risks:** Branch-count mismatch is especially failure-prone.
- **Study notes:** Distinct from most 48k downsample paths due to 6 filters.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_param_48000Hz_to_44100Hz.h`
- **Purpose:** Parameter tuple for `48 kHz -> 44.1 kHz`.
- **Important symbols/configuration:** `{ 64, 7 }`.
- **Dependencies:** Must match `coeff48000to44100[]`.
- **Integration role:** Shape descriptor for common interoperability path.
- **Risks:** High-traffic conversion path; parameter mistakes are high-impact.
- **Study notes:** Same dimensions as reverse-path 44.1k->48k param.

### FILE: `sources/multimedia/sof/src/audio/asrc/coef/asrc_farrow_param_48000Hz_to_48000Hz.h`
- **Purpose:** Parameter tuple for identity conversion `48 kHz -> 48 kHz`.
- **Important symbols/configuration:** `{ 48, 7 }`.
- **Dependencies:** Paired with `coeff48000to48000[]`.
- **Integration role:** Ensures ASRC still runs with correct matrix dimensions in same-rate mode.
- **Risks:** Temptation to treat as trivial bypass can hide dependency on this metadata.
- **Study notes:** Shortest filter length among listed 48k source paths.

