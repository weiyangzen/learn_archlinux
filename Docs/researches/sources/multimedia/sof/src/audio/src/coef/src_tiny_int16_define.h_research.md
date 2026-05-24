# Research: sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_define.h

Source group: `group-025808-e512876cd5d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_table.h`
- **Purpose:** Central lookup table for the “standard” 32-bit SRC path; maps `(output_fs, input_fs)` pairs to stage-1 and stage-2 `src_stage` filters.
- **Key symbols/config:** `fir_one` (Q-format unity constant), identity stage `src_int32_1_1_0_0`, null/unsupported stage `src_int32_0_0_0_0`, `src_in_fs[15]`, `src_out_fs[10]`, and two routing matrices `src_table1`/`src_table2`.
- **Dependencies/integration:** Depends on many generated `src_std_int32_*` coefficient headers and a `struct src_stage` definition from elsewhere in the SRC subsystem.
- **Risks:** Heavy header-level static data can increase per-TU footprint; matrix index ordering must stay aligned with `src_in_fs`/`src_out_fs`; unsupported pairs are encoded as a dummy zero stage, so caller behavior for “no real conversion” must be correct.
- **Study notes:** The tables implement a two-stage rational conversion graph; names like `a_b_xxxx_5000` encode ratio and design variant.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_1_2_1814_5000.h`
- **Purpose:** Tiny-profile int16 SRC coefficients for 1:2 conversion.
- **Key symbols/config:** 32-tap FIR (`src_int16_1_2_1814_5000_fir`) and stage descriptor `src_int16_1_2_1814_5000`.
- **Dependencies/integration:** Uses `int16_t`, `__cold_rodata`, and `struct src_stage`; selected by tiny table mappings.
- **Risks:** Header has no include guard; duplicate inclusion in one TU would redefine symbols.
- **Study notes:** Coefficients are symmetric (linear-phase FIR), with strong center taps typical of interpolation low-pass.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_1_3_1814_5000.h`
- **Purpose:** Tiny int16 FIR stage for 1:3 conversion.
- **Key symbols/config:** 48-tap symmetric FIR + `src_stage` metadata indicating 3x interpolation context.
- **Dependencies/integration:** Pulled into tiny table header for 48 kHz-family conversions.
- **Risks:** Fixed tap budget can limit stopband performance vs larger “standard” tables.
- **Study notes:** Symmetry and larger center magnitudes indicate linear-phase anti-imaging filter.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_1_6_1814_5000.h`
- **Purpose:** Tiny int16 1:6 conversion stage.
- **Key symbols/config:** 92-tap FIR, `src_int16_1_6_1814_5000` stage descriptor.
- **Dependencies/integration:** Used where large upsampling ratio is needed in tiny profile.
- **Risks:** Longer filter raises CPU/memory cost relative to smaller tiny stages.
- **Study notes:** Symmetric taps and broad lobe structure fit aggressive interpolation filtering.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_20_21_1667_5000.h`
- **Purpose:** Tiny int16 stage for 20:21 conversion (close-ratio resampling).
- **Key symbols/config:** 320-tap FIR, stage entry `src_int16_20_21_1667_5000`.
- **Dependencies/integration:** Appears in tiny table as a stage-2 element for 44.1/48 kHz family bridging.
- **Risks:** Very long FIR for tiny profile can be expensive; correctness depends on precise phase/index fields in `src_stage`.
- **Study notes:** Highly symmetric kernel with dense coefficients suggests high-quality fractional conversion.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_21_20_1667_5000.h`
- **Purpose:** Companion tiny int16 stage for inverse ratio 21:20.
- **Key symbols/config:** 336-tap FIR + `src_int16_21_20_1667_5000` metadata.
- **Dependencies/integration:** Used in tiny table for the opposite 44.1↔48 direction.
- **Risks:** Same performance/maintenance concerns as 20:21; paired kernels must stay consistent.
- **Study notes:** Near-mirror design of 20:21 family, with symmetric taps and close magnitude envelope.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_24_25_1814_5000.h`
- **Purpose:** Tiny int16 stage for 24:25 conversion.
- **Key symbols/config:** 480-tap FIR (`src_int16_24_25_1814_5000_fir`) and matching stage descriptor.
- **Dependencies/integration:** Referenced in tiny table around 48↔50 kHz pathways.
- **Risks:** Largest tap count in this set, likely highest runtime cost; static data size is substantial.
- **Study notes:** Strong symmetry/length indicates narrow transition band for close-rate conversion.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_25_24_1814_5000.h`
- **Purpose:** Inverse tiny int16 conversion stage for 25:24.
- **Key symbols/config:** 400-tap FIR + stage metadata `src_int16_25_24_1814_5000`.
- **Dependencies/integration:** Partner of 24:25 path in tiny tables.
- **Risks:** Long filter footprint; ratio-pair mismatch with 24:25 could create asymmetric quality if edited independently.
- **Study notes:** Symmetric FIR; coefficient shape matches fractional down/up-sampling anti-alias needs.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_2_1_1814_5000.h`
- **Purpose:** Tiny int16 decimation stage for 2:1.
- **Key symbols/config:** 32-tap FIR and stage `src_int16_2_1_1814_5000`.
- **Dependencies/integration:** Used for 96→48 kHz path in tiny table.
- **Risks:** Short filter may trade off stopband attenuation for compute efficiency.
- **Study notes:** Symmetric structure and compact size make it a low-cost halfband-like style stage.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_2_3_1814_5000.h`
- **Purpose:** Tiny int16 stage for 2:3 conversion.
- **Key symbols/config:** 48-tap FIR + `src_int16_2_3_1814_5000`.
- **Dependencies/integration:** Selected for 32→48 kHz (and related) tiny routes.
- **Risks:** Fractional ratios are sensitive to stage field correctness (phase/count parameters).
- **Study notes:** Coefficient symmetry holds; center energy concentrated around principal lobe.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_3_1_1814_5000.h`
- **Purpose:** Tiny int16 decimator stage for 3:1.
- **Key symbols/config:** 48 taps, stage `src_int16_3_1_1814_5000`.
- **Dependencies/integration:** Used for 48→16 kHz path in tiny profile.
- **Risks:** No include guard; header-only symbol definitions require careful include discipline.
- **Study notes:** Symmetric FIR with large middle taps typical for anti-alias decimation.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_3_2_1814_5000.h`
- **Purpose:** Tiny int16 stage for 3:2 conversion.
- **Key symbols/config:** 48-tap FIR and descriptor `src_int16_3_2_1814_5000`.
- **Dependencies/integration:** Used in tiny table for 48→32 kHz style mappings.
- **Risks:** Close relation to `3_1` kernel means copy/edit mistakes are easy during regeneration/manual patching.
- **Study notes:** Similar spectral intent to `3_1`, adapted for different phase/rate parameters.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_6_1_1814_5000.h`
- **Purpose:** Tiny int16 decimator stage for 6:1.
- **Key symbols/config:** 96 taps and stage `src_int16_6_1_1814_5000`.
- **Dependencies/integration:** Selected for 48→8 kHz conversion.
- **Risks:** Large decimation factor plus fixed taps can expose aliasing/performance tradeoffs.
- **Study notes:** Symmetric long FIR indicates stricter anti-aliasing than short-ratio stages.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_7_8_1814_5000.h`
- **Purpose:** Tiny int16 fractional stage for 7:8 conversion.
- **Key symbols/config:** 140-tap FIR + stage `src_int16_7_8_1814_5000`.
- **Dependencies/integration:** Used in second-stage mapping for 44.1↔48 family conversions.
- **Risks:** Fractional stages are integration-critical; wrong stage placement in table can silently degrade pitch/rate.
- **Study notes:** Coefficient symmetry and length suggest narrow-band fractional resampling design.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_8_7_1814_5000.h`
- **Purpose:** Tiny int16 inverse fractional stage for 8:7.
- **Key symbols/config:** 128-tap FIR and descriptor `src_int16_8_7_1814_5000`.
- **Dependencies/integration:** Primary stage for 48→44.1 path in tiny table stage-1 matrix.
- **Risks:** Must remain numerically coherent with `7_8` companion to avoid directional quality mismatch.
- **Study notes:** Similar shape to `7_8` with adjusted phase/rate metadata.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_define.h`
- **Purpose:** Compile-time limits/constants for tiny int16 SRC implementation.
- **Key symbols/config:** Buffer/tap bounds (`MAX_FIR_DELAY_SIZE`, `MAX_OUT_DELAY_SIZE`, `STAGE_BUF_SIZE`), IO block limits, FS table sizes, and `NUM_ALL_COEFFICIENTS`.
- **Dependencies/integration:** Consumed by SRC runtime/allocation logic and possibly validation/build tooling.
- **Risks:** Hardcoded maxima must match generated tables; drift causes buffer overruns or wasted memory.
- **Study notes:** Constants imply tiny profile is tightly bounded for embedded memory planning.

### `sources/multimedia/sof/src/audio/src/coef/src_tiny_int16_table.h`
- **Purpose:** Master routing table for tiny int16 SRC conversions across a reduced 7x7 sample-rate set.
- **Key symbols/config:** Includes all tiny coefficient headers, defines `fir_one` (int16 unity), identity/null stages, `src_in_fs`/`src_out_fs`, plus two stage matrices `src_table1` and `src_table2`.
- **Dependencies/integration:** Core data source for tiny SRC path selection at runtime; relies on external `struct src_stage` interpretation.
- **Risks:** Unsupported conversions encoded as zero/dummy stage; caller must handle gracefully. Header static objects duplicate across TUs. Table index ordering is a fragile contract.
- **Study notes:** Design mirrors `src_std_int32_table.h` but with fewer rates and fewer kernels, likely targeting low-memory/low-CPU deployments.

