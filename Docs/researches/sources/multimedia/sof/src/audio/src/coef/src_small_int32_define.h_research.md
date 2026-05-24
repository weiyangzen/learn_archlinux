# Research: sources/multimedia/sof/src/audio/src/coef/src_small_int32_define.h

Source group: `group-025807-a5e6b2e6fa0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_6_5_4354_5000.h`
- **Purpose:** Small-profile SRC FIR stage for `6:5` conversion (token `4354_5000` design variant).
- **Key symbols:** `src_int32_6_5_4354_5000_fir[384]`, `src_int32_6_5_4354_5000` (`struct src_stage` with stage tuple and FIR pointer).
- **Dependencies:** `<stdint.h>`, external `struct src_stage`, `__cold_rodata` storage macro.
- **Integration/risk notes:** Used via small SRC tables; data is symmetric and fixed-point tuned, so edits/regeneration mismatches can break phase response or overflow margins.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_7_8_4535_5000.h`
- **Purpose:** Small-profile SRC FIR stage for `7:8` conversion (`4535_5000` family).
- **Key symbols:** `src_int32_7_8_4535_5000_fir[644]`, stage descriptor `src_int32_7_8_4535_5000`.
- **Dependencies:** Same coefficient/header pattern as other SRC coefficient files.
- **Integration/risk notes:** Large tap count for “small” profile; careful with RAM/cache and delay budgeting in pipeline sizing.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_8_7_4535_5000.h`
- **Purpose:** Small-profile SRC FIR stage for `8:7` conversion.
- **Key symbols:** `src_int32_8_7_4535_5000_fir[640]`, `src_int32_8_7_4535_5000`.
- **Dependencies:** `<stdint.h>`, `struct src_stage`, section-placement macro.
- **Integration/risk notes:** Reciprocal partner of `7:8`; coefficient pair consistency is important for predictable round-trip behavior.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_define.h`
- **Purpose:** Compile-time limits for the small int32 SRC coefficient set.
- **Key symbols/config:** `MAX_FIR_DELAY_SIZE 452`, `MAX_OUT_DELAY_SIZE 401`, `MAX_BLK_IN/OUT 21`, `NUM_IN_FS/OUT_FS 7`, `STAGE*_TIMES_MAX 21`, `STAGE_BUF_SIZE 168`, `NUM_ALL_COEFFICIENTS 7536`.
- **Dependencies:** Included by small SRC implementation/planning code.
- **Integration/risk notes:** These constants must stay aligned with actual table contents; mismatch causes buffer sizing bugs.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_table.h`
- **Purpose:** Routing tables for all small SRC conversions between 7 input and 7 output sample rates.
- **Key symbols/config:** `fir_one`, sentinel stages `src_int32_1_1_0_0` (identity) and `src_int32_0_0_0_0` (unsupported), `src_in_fs[]`, `src_out_fs[]`, `src_table1[7][7]`, `src_table2[7][7]`.
- **Dependencies:** Includes many `src_small_int32_*` headers and `struct src_stage`.
- **Integration/risk notes:** This is the integration hub; wrong matrix entry silently selects wrong conversion path or “unsupported” stage.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_10_21_4535_5000.h`
- **Purpose:** Standard-profile high-ratio SRC stage for `10:21`.
- **Key symbols:** `src_int32_10_21_4535_5000_fir[1720]`, stage `src_int32_10_21_4535_5000`.
- **Dependencies:** Standard SRC graph/tables consume this stage.
- **Integration/risk notes:** Very large filter; major contributor to latency/memory.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_1_2_2268_5000.h`
- **Purpose:** Standard `1:2` upsampler (2268 family, short variant).
- **Key symbols:** 40-tap FIR + stage descriptor.
- **Dependencies:** Standard SRC tables/pipeline.
- **Integration/risk notes:** Small footprint, but family code (`2268`) must match selected quality/path assumptions.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_1_2_4535_5000.h`
- **Purpose:** Standard `1:2` upsampler (4535 family, longer/higher-selectivity).
- **Key symbols:** `fir[200]`, stage tuple for `2:1` output/input relation.
- **Dependencies:** Standard table selection logic.
- **Integration/risk notes:** Multiple `1:2` variants exist; wrong family selection changes stopband/CPU tradeoff.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_1_3_2268_5000.h`
- **Purpose:** Standard `1:3` upsampler (2268 set).
- **Key symbols:** `fir[56]`, stage descriptor `..._1_3_2268_5000`.
- **Dependencies:** Used where 3x interpolation appears in multi-stage routes.
- **Integration/risk notes:** Shorter kernel may be lower cost but less selective than 4535 counterpart.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_1_3_4535_5000.h`
- **Purpose:** Standard `1:3` upsampler (4535 set, long filter).
- **Key symbols:** `fir[268]`, stage object.
- **Dependencies:** Standard conversion routing.
- **Integration/risk notes:** Heavier than 2268 version; routing must balance quality vs resource limits.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_20_21_4167_5000.h`
- **Purpose:** Fine-ratio converter `20:21` (near-unity adjustment).
- **Key symbols:** `fir[1120]`, stage tuple `...20_21_4167_5000`.
- **Dependencies:** Used in 44.1k/48k-family bridging routes.
- **Integration/risk notes:** High tap count for tiny ratio correction; latency-sensitive paths should account for it.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_20_7_2976_5000.h`
- **Purpose:** Standard `20:7` conversion stage.
- **Key symbols:** `fir[480]`, descriptor `...20_7_2976_5000`.
- **Dependencies:** Included in standard coefficient collection (not shown in small table).
- **Integration/risk notes:** Distinct family `2976`; avoid mixing with `4535/4167` expectations.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_21_20_4167_5000.h`
- **Purpose:** Reciprocal fine-ratio converter `21:20`.
- **Key symbols:** `fir[1092]`, stage object.
- **Dependencies:** Paired with `20:21` in standard/small routing.
- **Integration/risk notes:** Pair consistency matters for bidirectional conversion accuracy.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_21_40_3968_5000.h`
- **Purpose:** Standard `21:40` conversion stage (`3968` family).
- **Key symbols:** `fir[1596]`, stage descriptor.
- **Dependencies:** Multi-stage high-quality paths.
- **Integration/risk notes:** Heavy kernel; likely chosen when large rational factor is needed with strong rejection.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_21_80_3968_5000.h`
- **Purpose:** Standard `21:80` conversion stage, very high upsampling factor.
- **Key symbols:** `fir[3108]`, stage descriptor.
- **Dependencies:** Standard tables/routes for extreme factors.
- **Integration/risk notes:** One of the largest kernels here; strongest impact on code/data size and runtime.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_2_1_2268_5000.h`
- **Purpose:** Standard `2:1` decimator (2268 family, compact).
- **Key symbols:** `fir[40]`, stage descriptor with `2` input / `1` output relation.
- **Dependencies:** Used in downsampling branches.
- **Integration/risk notes:** Compact decimator; ensure anti-aliasing performance is acceptable for selected path.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_2_1_4535_5000.h`
- **Purpose:** Standard `2:1` decimator (4535 family, longer).
- **Key symbols:** `fir[200]`, stage descriptor.
- **Dependencies:** Alternative to 2268 variant.
- **Integration/risk notes:** Better selectivity vs higher cost; route choice is quality/perf critical.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_2_3_4535_5000.h`
- **Purpose:** Standard `2:3` converter.
- **Key symbols:** `fir[272]`, stage descriptor.
- **Dependencies:** Used as a rational stage in chained conversions.
- **Integration/risk notes:** Non-trivial ratio stage; coefficient corruption likely produces obvious pitch/timing artifacts.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_32_21_4535_5000.h`
- **Purpose:** Standard `32:21` conversion stage.
- **Key symbols:** `fir[2816]`, descriptor `...32_21_4535_5000`.
- **Dependencies:** Large-ratio standard conversion graph.
- **Integration/risk notes:** Very high complexity; memory pressure and startup cold-cache effects are expected.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_3_1_2268_5000.h`
- **Purpose:** Standard `3:1` decimator (2268 set).
- **Key symbols:** `fir[60]`, stage descriptor.
- **Dependencies:** Downsampling routes with factor 3.
- **Integration/risk notes:** Short kernel variant; compare against 4535 for alias rejection requirements.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_3_1_4535_5000.h`
- **Purpose:** Standard `3:1` decimator (4535 set).
- **Key symbols:** `fir[276]`, descriptor.
- **Dependencies:** Higher-quality 3x decimation path.
- **Integration/risk notes:** Substantially larger than 2268 version.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_3_2_4535_5000.h`
- **Purpose:** Standard `3:2` converter.
- **Key symbols:** `fir[276]`, descriptor `...3_2_4535_5000`.
- **Dependencies:** Ratio-conversion chain component.
- **Integration/risk notes:** Coefficients are identical to `3_1_4535` file content shape here; only stage tuple differs, so tuple correctness is critical.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_3_4_4535_5000.h`
- **Purpose:** Standard `3:4` upsampling converter.
- **Key symbols:** `fir[348]`, stage descriptor.
- **Dependencies:** Used in multi-stage standard paths.
- **Integration/risk notes:** Medium-large kernel, sensitive to indexing/phase ordering errors.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_40_21_3968_5000.h`
- **Purpose:** Standard `40:21` converter (`3968` family).
- **Key symbols:** `fir[1600]`, stage descriptor.
- **Dependencies:** Companion to `21:40` style conversions.
- **Integration/risk notes:** Large stage with many phases; testing should include edge buffer lengths.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_4_3_4535_5000.h`
- **Purpose:** Standard `4:3` converter.
- **Key symbols:** `fir[352]`, stage descriptor.
- **Dependencies:** Standard SRC routing.
- **Integration/risk notes:** Symmetric fixed-point taps; accidental regeneration drift can break bit-exact validation.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_4_5_4535_5000.h`
- **Purpose:** Standard `4:5` converter.
- **Key symbols:** `fir[448]`, stage descriptor.
- **Dependencies:** Standard conversion table entries (where supported).
- **Integration/risk notes:** More taps than `4:3`; check block-size assumptions against `MAX_BLK_*`.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_5_4_4535_5000.h`
- **Purpose:** Standard `5:4` reciprocal converter.
- **Key symbols:** `fir[440]`, descriptor.
- **Dependencies:** Paired with `4:5` routes.
- **Integration/risk notes:** Reciprocal pair should be validated together for drift/latency expectations.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_5_6_4354_5000.h`
- **Purpose:** Standard `5:6` converter (`4354` family).
- **Key symbols:** `fir[380]`, descriptor.
- **Dependencies:** Often paired with `6:5_4354`.
- **Integration/risk notes:** Different family tag from many `4535` files; keep family-consistent pathing.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_5_7_4535_5000.h`
- **Purpose:** Standard `5:7` converter.
- **Key symbols:** `fir[580]`, descriptor.
- **Dependencies:** High-ratio stage for standard profile.
- **Integration/risk notes:** Large dynamic range in coefficients; fixed-point headroom assumptions matter.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_6_5_4354_5000.h`
- **Purpose:** Standard `6:5` converter (`4354` family).
- **Key symbols:** `fir[384]`, descriptor; values match small-profile counterpart in this group.
- **Dependencies:** Standard routes; likely also reused in small table.
- **Integration/risk notes:** Duplicate data across profiles implies maintenance risk if one copy updates independently.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_7_8_4535_5000.h`
- **Purpose:** Standard `7:8` converter.
- **Key symbols:** `fir[644]`, descriptor; same tap sequence as small counterpart here.
- **Dependencies:** Standard routing for 48k↔44.1k-like rational chains.
- **Integration/risk notes:** Another duplicated stage across small/std trees; synchronization is a key audit point.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_8_21_3239_5000.h`
- **Purpose:** Standard `8:21` converter (`3239` family).
- **Key symbols:** `fir[480]`, descriptor with larger stage factors.
- **Dependencies:** Specialized route component.
- **Integration/risk notes:** Family `3239` is unique in this set; verify compatibility assumptions before reuse.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_8_7_2468_5000.h`
- **Purpose:** Standard `8:7` converter (`2468` family, compact 160 taps).
- **Key symbols:** `fir[160]`, descriptor.
- **Dependencies:** Alternative to longer `8:7_4535` depending on profile/quality.
- **Integration/risk notes:** Major quality/performance contrast with `8:7_4535`; table choice materially changes behavior.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_8_7_4535_5000.h`
- **Purpose:** Standard `8:7` converter (`4535` family, long filter).
- **Key symbols:** `fir[640]`, descriptor; same coefficients as small `8:7_4535`.
- **Dependencies:** Standard routing.
- **Integration/risk notes:** Duplicate with small profile plus alternative 2468 variant increases configuration complexity.

### `sources/multimedia/sof/src/audio/src/coef/src_std_int32_define.h`
- **Purpose:** Global limits for standard int32 SRC coefficient set.
- **Key symbols/config:** `MAX_FIR_DELAY_SIZE 698`, `MAX_OUT_DELAY_SIZE 900`, `MAX_BLK_IN 80`, `MAX_BLK_OUT 40`, `NUM_IN_FS 15`, `NUM_OUT_FS 10`, `STAGE1_TIMES_MAX 21`, `STAGE2_TIMES_MAX 32`, `STAGE_BUF_SIZE 224`, `NUM_ALL_COEFFICIENTS 20076`.
- **Dependencies:** Included by standard SRC planner/runtime sizing logic.
- **Integration/risk notes:** Governs memory allocation and supported matrix size; stale constants can cause latent buffer overruns or disabled routes.

