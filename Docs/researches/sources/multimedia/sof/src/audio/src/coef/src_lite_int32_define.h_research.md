# Research: sources/multimedia/sof/src/audio/src/coef/src_lite_int32_define.h

Source group: `group-025806-eafad9cca02f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_64_21_2381_5000.h`
- **Purpose:** Auto-generated IPC4 SRC coefficient header for a `64 -> 21` conversion path (int32 pipeline).
- **Key symbols/config:** `src_int32_64_21_2381_5000_fir[1536]` and `src_stage src_int32_64_21_2381_5000 = {20, 61, 64, 24, 1536, 21, 64, 0, 0, ...}`.
- **Dependencies/integration:** Uses `int32_t`; consumed via `src_ipc4_int32_table.h`.
- **Risks/study notes:** Large tap set (memory/cache pressure). Generated file; manual edits are likely to be overwritten.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_6_1_1134_5000.h`
- **Purpose:** IPC4 SRC FIR for `6 -> 1`.
- **Key symbols/config:** `src_int32_6_1_1134_5000_fir[96]`, `src_stage ... = {0, 1, 6, 16, 96, 1, 6, 0, 0, ...}`.
- **Integration:** Included by IPC4 table for route selection.
- **Risks/study notes:** Shorter filter than many others; verify quality/performance tradeoff for this path.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_7_3_4535_5000.h`
- **Purpose:** IPC4 FIR stage for `7 -> 3`.
- **Key symbols/config:** `fir[728]`; `src_stage ... = {2, 5, 7, 104, 728, 3, 7, 0, 0, ...}`.
- **Integration:** Referenced by IPC4 conversion matrices.
- **Risks/study notes:** Symmetric-looking taps suggest linear-phase FIR; confirm group delay assumptions in runtime pipeline.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_7_40_2976_5000.h`
- **Purpose:** IPC4 SRC path `7 -> 40`.
- **Key symbols/config:** `fir[784]`; `src_stage ... = {17, 3, 7, 112, 784, 40, 7, 0, 2, ...}`.
- **Integration:** Used for uncommon high-ratio conversion combinations in table lookup.
- **Risks/study notes:** Nonzero final stage field (`... , 2`) differs from many peers; check semantics in `src_stage` definition.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_7_5_4535_5000.h`
- **Purpose:** IPC4 FIR for `7 -> 5`.
- **Key symbols/config:** `fir[812]`; `src_stage ... = {2, 3, 7, 116, 812, 5, 7, 0, 0, ...}`.
- **Integration:** Selected via IPC4 table for relevant fs pairs.
- **Risks/study notes:** Large kernel and polyphase-like metadata; keep in sync with table indexes.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_7_8_1361_5000.h`
- **Purpose:** IPC4 FIR for `7 -> 8` (1361 variant).
- **Key symbols/config:** `fir[140]`; `src_stage ... = {1, 1, 7, 20, 140, 8, 7, 0, 0, ...}`.
- **Integration:** One of multiple 7:8 designs tuned for different passbands/constraints.
- **Risks/study notes:** Multiple variant headers exist for same ratio; table choice is critical.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_7_8_2468_5000.h`
- **Purpose:** IPC4 `7 -> 8` (2468 variant).
- **Key symbols/config:** `fir[196]`; `src_stage ... = {1, 1, 7, 28, 196, 8, 7, 0, 0, ...}`.
- **Integration:** Alternate kernel for same ratio.
- **Risks/study notes:** Filter length differs from 1361/2721/4535 variants; verify why this variant is chosen for a given route.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_7_8_2721_5000.h`
- **Purpose:** IPC4 `7 -> 8` (2721 variant).
- **Key symbols/config:** `fir[224]`; `src_stage ... = {1, 1, 7, 32, 224, 8, 7, 0, 0, ...}`.
- **Integration:** Another table-selectable option for 7:8.
- **Risks/study notes:** More taps than 1361/2468; likely better rejection at higher cost.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_7_8_4535_5000.h`
- **Purpose:** IPC4 `7 -> 8` (4535 variant).
- **Key symbols/config:** `fir[840]`; `src_stage ... = {1, 1, 7, 120, 840, 8, 7, 0, 0, ...}`.
- **Integration:** High-order 7:8 kernel listed in IPC4 table.
- **Risks/study notes:** Very large kernel; highest cost among shown 7:8 variants.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_8_21_2160_5000.h`
- **Purpose:** IPC4 FIR for `8 -> 21` (2160 variant).
- **Key symbols/config:** `fir[384]`; `src_stage ... = {13, 5, 8, 48, 384, 21, 8, 0, 1, ...}`.
- **Integration:** Used in IPC4 route matrix for fs up-conversion cases.
- **Risks/study notes:** Nonzero penultimate/last metadata fields should be validated against runtime stage parser.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_8_21_3239_5000.h`
- **Purpose:** IPC4 `8 -> 21` (3239 variant).
- **Key symbols/config:** `fir[544]`; `src_stage ... = {13, 5, 8, 68, 544, 21, 8, 0, 1, ...}`.
- **Integration:** Alternate 8:21 kernel.
- **Risks/study notes:** More taps than 2160; check table route decisions for quality mode differences.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_8_21_4535_5000.h`
- **Purpose:** IPC4 `8 -> 21` (4535 variant).
- **Key symbols/config:** `fir[1984]`; `src_stage ... = {13, 5, 8, 248, 1984, 21, 8, 0, 1, ...}`.
- **Integration:** Highest-order 8:21 variant in shown set.
- **Risks/study notes:** Very high memory/CPU footprint; likely best attenuation but most expensive.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_8_7_1361_5000.h`
- **Purpose:** IPC4 `8 -> 7` (1361 variant).
- **Key symbols/config:** `fir[160]`; `src_stage ... = {6, 7, 8, 20, 160, 7, 8, 0, 0, ...}`.
- **Integration:** Used for down-conversion paths from 8-based rates.
- **Risks/study notes:** One of several 8:7 kernels; ensure fs mapping picks intended variant.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_8_7_2468_5000.h`
- **Purpose:** IPC4 `8 -> 7` (2468 variant).
- **Key symbols/config:** `fir[192]`; `src_stage ... = {6, 7, 8, 24, 192, 7, 8, 0, 0, ...}`.
- **Integration:** Alternate 8:7 conversion.
- **Risks/study notes:** Length and coefficients differ materially from 1361; test spectral behavior per platform profile.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_8_7_2721_5000.h`
- **Purpose:** IPC4 `8 -> 7` (2721 variant).
- **Key symbols/config:** `fir[192]`; `src_stage ... = {6, 7, 8, 24, 192, 7, 8, 0, 0, ...}`.
- **Integration:** Same nominal stage shape as 2468 but different taps.
- **Risks/study notes:** Easy to confuse with 2468 because metadata matches; only tap payload differs.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_8_7_4082_5000.h`
- **Purpose:** IPC4 `8 -> 7` (4082 variant).
- **Key symbols/config:** `fir[480]`; `src_stage ... = {6, 7, 8, 60, 480, 7, 8, 0, 0, ...}`.
- **Integration:** Higher-order 8:7 option.
- **Risks/study notes:** Mid/high complexity; candidate for quality-focused paths.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_8_7_4535_5000.h`
- **Purpose:** IPC4 `8 -> 7` (4535 variant).
- **Key symbols/config:** `fir[896]`; `src_stage ... = {6, 7, 8, 112, 896, 7, 8, 0, 0, ...}`.
- **Integration:** High-order 8:7 kernel in IPC4 table.
- **Risks/study notes:** Biggest 8:7 shown; cost-sensitive builds may avoid this.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_define.h`
- **Purpose:** Global constants for IPC4 int32 SRC build sizing.
- **Key symbols/config:** `MAX_FIR_DELAY_SIZE`, `MAX_OUT_DELAY_SIZE`, block maxima, fs counts, stage maxima, total coefficient count.
- **Integration:** Compile-time bounds used by SRC framework and possibly static alloc sizing.
- **Risks/study notes:** Any mismatch vs generated tables/headers can cause overrun or wasted memory.

### `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_table.h`
- **Purpose:** Master include-and-routing table for IPC4 int32 SRC conversions.
- **Key symbols/config:** Includes all conversion headers, defines `fir_one`, sentinel stages (`src_int32_1_1_0_0`, `src_int32_0_0_0_0`), `src_in_fs[16]`, `src_out_fs[13]`, and two stage matrices `src_table1/src_table2`.
- **Integration:** Central dispatch map from input/output sample-rate index to one or two SRC stages.
- **Risks/study notes:** Sparse table uses sentinel entries; caller must handle “no route” sentinel safely. Table/index alignment with `src_*_fs` arrays is critical.

### `sources/multimedia/sof/src/audio/src/coef/src_lite_int32_10_21_3455_5000.h`
- **Purpose:** Lite profile SRC FIR for `10 -> 21`.
- **Key symbols/config:** `fir[560]`; exported `const struct src_stage src_int32_10_21_3455_5000`.
- **Integration:** Referenced by `src_lite_int32_table.h`.
- **Risks/study notes:** Symbol is non-`static` (intended external visibility); avoid duplicate-definition collisions across translation units.

### `sources/multimedia/sof/src/audio/src/coef/src_lite_int32_16_21_4535_5000.h`
- **Purpose:** Lite profile `16 -> 21` conversion FIR.
- **Key symbols/config:** `fir[1728]`; exported `src_stage ... = {17,13,16,108,1728,21,16,0,0,...}`.
- **Integration:** Used as stage2 for 44.1k->16k style routes in lite table.
- **Risks/study notes:** Largest lite kernel shown; memory/latency impact in constrained builds.

### `sources/multimedia/sof/src/audio/src/coef/src_lite_int32_1_2_4535_5000.h`
- **Purpose:** Lite profile `1 -> 2` upsampling FIR.
- **Key symbols/config:** `fir[184]`; exported `src_stage ... = {1,0,1,184,184,2,1,0,1,...}`.
- **Integration:** Stage1 entry in lite conversion matrix.
- **Risks/study notes:** Nonzero last field (`... ,1`) differs from many decimating stages; confirm semantics.

### `sources/multimedia/sof/src/audio/src/coef/src_lite_int32_1_3_4535_5000.h`
- **Purpose:** Lite profile `1 -> 3` FIR.
- **Key symbols/config:** `fir[236]`; exported `src_stage ... = {1,0,1,236,236,3,1,0,1,...}`.
- **Integration:** Used for 48k->16k route pre-stage.
- **Risks/study notes:** Same generation pattern as other lite kernels; do not hand-edit.

### `sources/multimedia/sof/src/audio/src/coef/src_lite_int32_20_21_4167_5000.h`
- **Purpose:** Lite profile `20 -> 21` near-unity conversion FIR.
- **Key symbols/config:** `fir[1200]`; exported `src_stage ... = {1,1,20,60,1200,21,20,0,0,...}`.
- **Integration:** Secondary stage in lite 44.1k↔48k paths.
- **Risks/study notes:** High tap count for fine-ratio conversion; expensive in low-power modes.

### `sources/multimedia/sof/src/audio/src/coef/src_lite_int32_3_2_4535_5000.h`
- **Purpose:** Lite profile `3 -> 2` FIR.
- **Key symbols/config:** `fir[276]`; exported `src_stage ... = {1,2,3,92,276,2,3,0,0,...}`.
- **Integration:** Used for 48k->32k-like transformation within lite tables.
- **Risks/study notes:** Coefficients mirror many “small”/“ipc4” analogs but are distinct assets.

### `sources/multimedia/sof/src/audio/src/coef/src_lite_int32_8_7_4535_5000.h`
- **Purpose:** Lite profile `8 -> 7` FIR.
- **Key symbols/config:** `fir[768]`; exported `src_stage ... = {6,7,8,96,768,7,8,0,0,...}`.
- **Integration:** Stage used by 44.1k↔48k-family lite conversions.
- **Risks/study notes:** Large for lite profile; verify that table routes only invoke when needed.

### `sources/multimedia/sof/src/audio/src/coef/src_lite_int32_define.h`
- **Purpose:** Compile-time limits for lite int32 SRC set.
- **Key symbols/config:** Smaller maxima than IPC4 (`MAX_FIR_DELAY_SIZE 384`, `NUM_IN_FS 3`, etc.).
- **Integration:** Bounds/layout config matching lite tables and kernels.
- **Risks/study notes:** Tight limits mean adding new lite kernels may require updating these constants.

### `sources/multimedia/sof/src/audio/src/coef/src_lite_int32_table.h`
- **Purpose:** Routing table for lite int32 SRC.
- **Key symbols/config:** Includes 7 lite kernels; declares `fir_one`, sentinel stages, fs arrays (`in: 32k/44.1k/48k`, `out:16k/48k`), and two-stage matrices.
- **Integration:** Minimal conversion graph for reduced-footprint SRC deployment.
- **Risks/study notes:** Globals are non-`static`; ensure single-definition linkage expectations across build units.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_1_2_2268_5000.h`
- **Purpose:** Small-profile `1 -> 2` FIR (legacy 2020 set).
- **Key symbols/config:** `fir[40]`; `static const src_stage ... = {1,0,1,40,40,2,1,0,1,...}`.
- **Integration:** Candidate in small-profile SRC tables (not shown here).
- **Risks/study notes:** Very short kernel; likely lowest cost/quality among 1:2 variants.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_1_2_4535_5000.h`
- **Purpose:** Small-profile `1 -> 2` higher-order variant.
- **Key symbols/config:** `fir[200]`; `src_stage ... = {1,0,1,200,200,2,1,0,1,...}`.
- **Integration:** Alternative to 2268 design.
- **Risks/study notes:** Same ratio, very different complexity; route selection determines quality/cost.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_1_3_2268_5000.h`
- **Purpose:** Small-profile `1 -> 3` FIR (short).
- **Key symbols/config:** `fir[56]`; `src_stage ... = {1,0,1,56,56,3,1,0,2,...}`.
- **Integration:** Used where compact 1:3 is sufficient.
- **Risks/study notes:** Last field `2` differs from many entries; confirm internal meaning if extending format.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_1_3_4535_5000.h`
- **Purpose:** Small-profile `1 -> 3` high-order variant.
- **Key symbols/config:** `fir[268]`; `src_stage ... = {1,0,1,268,268,3,1,0,1,...}`.
- **Integration:** Higher-quality option vs 2268.
- **Risks/study notes:** Large quality/cost delta between variants for same ratio.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_20_21_4167_5000.h`
- **Purpose:** Small-profile near-unity `20 -> 21` conversion FIR.
- **Key symbols/config:** `fir[1120]`; `src_stage ... = {1,1,20,56,1120,21,20,0,0,...}`.
- **Integration:** Part of 44.1k/48k bridging in small profile.
- **Risks/study notes:** Heavy kernel; likely dominates CPU when active.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_21_20_4167_5000.h`
- **Purpose:** Small-profile inverse-ish path `21 -> 20`.
- **Key symbols/config:** `fir[1092]`; `src_stage ... = {19,20,21,52,1092,20,21,0,0,...}`.
- **Integration:** Complementary direction for same family of rates.
- **Risks/study notes:** Not a trivial transpose; separate tuned taps must be maintained with routing correctness.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_2_1_2268_5000.h`
- **Purpose:** Small-profile `2 -> 1` short FIR.
- **Key symbols/config:** `fir[40]`; `src_stage ... = {0,1,2,20,40,1,2,0,0,...}`.
- **Integration:** Downsampling pair to 1:2 assets.
- **Risks/study notes:** Very compact; potential stopband compromise versus longer variants.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_2_1_4535_5000.h`
- **Purpose:** Small-profile `2 -> 1` larger FIR.
- **Key symbols/config:** `fir[200]`; `src_stage ... = {0,1,2,100,200,1,2,0,0,...}`.
- **Integration:** Higher-order alternative to `2_1_2268`.
- **Risks/study notes:** Ratio pair consistency with `1_2_4535` should be verified in response/latency tests.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_2_3_4535_5000.h`
- **Purpose:** Small-profile `2 -> 3` FIR.
- **Key symbols/config:** `fir[272]`; `src_stage ... = {1,1,2,136,272,3,2,0,0,...}`.
- **Integration:** Intermediate-ratio converter in small graph.
- **Risks/study notes:** Uses asymmetric metadata vs pure integer up/down entries; ensure parser handles correctly.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_3_1_2268_5000.h`
- **Purpose:** Small-profile `3 -> 1` short FIR.
- **Key symbols/config:** `fir[60]`; `src_stage ... = {0,1,3,20,60,1,3,0,0,...}`.
- **Integration:** Down-conversion option paired with 1:3 family.
- **Risks/study notes:** Compact path may be used for low-resource configurations.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_3_1_4535_5000.h`
- **Purpose:** Small-profile `3 -> 1` higher-order variant.
- **Key symbols/config:** `fir[276]`; `src_stage ... = {0,1,3,92,276,1,3,0,0,...}`.
- **Integration:** Better rejection than short variant; same ratio.
- **Risks/study notes:** Keep table-level mapping explicit to avoid accidental downgrade.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_3_2_4535_5000.h`
- **Purpose:** Small-profile `3 -> 2` FIR.
- **Key symbols/config:** `fir[276]`; `src_stage ... = {1,2,3,92,276,2,3,0,0,...}`.
- **Integration:** Used for 48k↔32k class transitions.
- **Risks/study notes:** Coefficient body matches some other profile files; duplication increases maintenance burden.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_3_4_4535_5000.h`
- **Purpose:** Small-profile `3 -> 4` FIR.
- **Key symbols/config:** `fir[348]`; `src_stage ... = {1,1,3,116,348,4,3,0,0,...}`.
- **Integration:** Upsampling path in small profile.
- **Risks/study notes:** Large ratio-conversion kernels can significantly increase per-frame latency.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_4_3_4535_5000.h`
- **Purpose:** Small-profile `4 -> 3` FIR.
- **Key symbols/config:** `fir[352]`; `src_stage ... = {2,3,4,88,352,3,4,0,0,...}`.
- **Integration:** Counterpart direction to 3:4.
- **Risks/study notes:** Similar lengths to 3:4 but independent tuning; do not assume interchangeability.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_4_5_4535_5000.h`
- **Purpose:** Small-profile `4 -> 5` FIR.
- **Key symbols/config:** `fir[448]`; `src_stage ... = {1,1,4,112,448,5,4,0,0,...}`.
- **Integration:** Upsampling route in small profile.
- **Risks/study notes:** Check interaction with companion `5 -> 4` path for roundtrip behavior.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_5_4_4535_5000.h`
- **Purpose:** Small-profile `5 -> 4` FIR.
- **Key symbols/config:** `fir[440]`; `src_stage ... = {3,4,5,88,440,4,5,0,0,...}`.
- **Integration:** Downsampling counterpart to 4:5.
- **Risks/study notes:** Slightly different length/metadata than 4:5; verify expected delay alignment.

### `sources/multimedia/sof/src/audio/src/coef/src_small_int32_5_6_4354_5000.h`
- **Purpose:** Small-profile `5 -> 6` FIR (4354 variant).
- **Key symbols/config:** `fir[380]`; `src_stage ... = {1,1,5,76,380,6,5,0,0,...}`.
- **Integration:** Additional rational conversion not present in lite sample set.
- **Risks/study notes:** Variant id `4354` differs from common `4535`; likely distinct design target, so keep routing explicit.

