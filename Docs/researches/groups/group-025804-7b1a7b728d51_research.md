## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_16_4535_5000.h`
- Purpose: Generated IPC4 SRC FIR stage for the `21_16` conversion profile (tuning variant `4535_5000`).
- Important symbols/configuration: `src_int32_21_16_4535_5000_fir[2436]`; `src_int32_21_16_4535_5000 = {3,4,21,116,2436,16,21,0,0}` (`idm,odm,num_subfilters,subfilter_length,filter_length,blk_in,blk_out,halfband,shift`); `2436 = 21*116`.
- Dependencies: `int32_t`, `__cold_rodata`, `struct src_stage`; consumed by SRC polyphase runtime (`src_polyphase_stage_cir*`).
- Integration role: Included through `src_ipc4_int32_table.h`; referenced in `src_table1` (lines 171, 200, 220).
- Risks: Large rodata footprint; wrong manual edits to tuple/length break runtime assumptions; generated file should not be hand-tuned.
- Study notes: Coefficients are symmetric (linear-phase style), and `shift=0` means no extra output scaling compensation here.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_20_1250_5000.h`
- Purpose: Generated SRC stage for `21_20` profile with shortest `21_20` variant in this set.
- Important symbols/configuration: FIR length 420; stage tuple `{19,20,21,20,420,20,21,0,0}`; consistency check `420 = 21*20`.
- Dependencies: Same shared SRC runtime dependencies (`src_stage`, int32 FIR path).
- Integration role: Present in IPC4 int32 table; referenced in `src_table1` line 222.
- Risks: This compact variant may be quality/stopband tradeoff sensitive versus longer siblings; accidental replacement changes conversion characteristics.
- Study notes: Compare against `2500/3125/4167/4535` variants to see how tap count scales with tuning target.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_20_2500_5000.h`
- Purpose: Generated `21_20` stage variant (`2500_5000`).
- Important symbols/configuration: FIR length 504; tuple `{19,20,21,24,504,20,21,0,0}`; `504 = 21*24`.
- Dependencies: Standard IPC4 SRC coefficient/header pattern.
- Integration role: Used from `src_table1` line 203.
- Risks: Any mismatch between `subfilter_length` and array size would corrupt coefficient stepping.
- Study notes: Mid-size option between 420 and 672+ tap families.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_20_3125_5000.h`
- Purpose: Generated `21_20` stage variant (`3125_5000`).
- Important symbols/configuration: FIR length 672; tuple `{19,20,21,32,672,20,21,0,0}`; `672 = 21*32`.
- Dependencies: Same as other IPC4 FIR headers.
- Integration role: Referenced in `src_table1` line 175.
- Risks: Larger delay/memory than short variants; edits can desync with table expectations.
- Study notes: Acts as one of the “longer” 21/20 designs before 1260/2268 tap variants.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_20_4167_5000.h`
- Purpose: Generated `21_20` long-filter variant (`4167_5000`).
- Important symbols/configuration: FIR length 1260; tuple `{19,20,21,60,1260,20,21,0,0}`; `1260 = 21*60`.
- Dependencies: Standard SRC stage/coef plumbing.
- Integration role: Used in `src_table1` line 175.
- Risks: Big rodata and FIR cost; susceptible to copy/paste mistakes due size.
- Study notes: Good candidate for quality/CPU tradeoff comparison vs the 2268-tap variant.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_20_4535_5000.h`
- Purpose: Generated `21_20` highest-length variant in this subset (`4535_5000`).
- Important symbols/configuration: FIR length 2268; tuple `{19,20,21,108,2268,20,21,0,0}`; `2268 = 21*108`.
- Dependencies: Same int32 SRC runtime path.
- Integration role: Referenced in `src_table1` lines 173 and 202.
- Risks: Highest compute/memory cost among listed `21_20` variants; manual edits are high-risk.
- Study notes: Use as “reference-quality” baseline when validating shorter alternatives.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_2_3239_5000.h`
- Purpose: Generated stage for `21_2` profile (`3239_5000`), used in two-stage chains.
- Important symbols/configuration: FIR length 672; tuple `{1,11,21,32,672,2,21,0,0}`.
- Dependencies: Shared SRC stage runtime.
- Integration role: Referenced in `src_table2` line 336.
- Risks: Non-trivial `idm/odm` pair (`1/11`) means wrong pairing with adjacent stage can break overall ratio.
- Study notes: This is typically part of multi-stage decomposition rather than standalone direct conversion.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_32_4535_5000.h`
- Purpose: Generated stage for `21_32` profile (`4535_5000`).
- Important symbols/configuration: FIR length 3612; tuple `{3,2,21,172,3612,32,21,0,0}`; very large stage.
- Dependencies: Standard.
- Integration role: Referenced in `src_table2` lines 251 and 295.
- Risks: Very high FIR cost and rodata size; highest chance of performance impact if selected frequently.
- Study notes: Strong candidate for profiling cache pressure and cycle cost in high-rate paths.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_40_2381_5000.h`
- Purpose: Generated stage for `21_40` profile (`2381_5000`).
- Important symbols/configuration: FIR length 924; tuple `{19,10,21,44,924,40,21,0,1}`; `shift=1` is notable.
- Dependencies: Same SRC runtime; `shift` used by FIR output scaling logic.
- Integration role: Referenced in `src_table1` line 204.
- Risks: Incorrect `shift` handling would change gain/headroom; must match kernel expectations.
- Study notes: First file in this set with nonzero `shift`, so check amplitude normalization behavior in tests.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_40_3968_5000.h`
- Purpose: Generated stage for `21_40` profile (`3968_5000`), newer copyright year.
- Important symbols/configuration: FIR length 1680; tuple `{19,10,21,80,1680,40,21,0,1}`; `shift=1`.
- Dependencies: Standard SRC stage dependencies.
- Integration role: Referenced in `src_table1` lines 148 and 176.
- Risks: Newer regenerated coefficients may differ from older tuning families; potential regression risk if mixed with old baselines.
- Study notes: Compare with `21_40_2381_5000` for quality/latency/CPU tradeoff; both use same shift.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_4_1080_5000.h`
- Purpose: Generated stage for `21_4` profile (`1080_5000`) using shorter FIR.
- Important symbols/configuration: FIR length 336; tuple `{3,16,21,16,336,4,21,0,0}`.
- Dependencies: Standard.
- Integration role: Referenced in `src_table2` line 335.
- Risks: Shortest `21_4` variant here; likely most sensitive to passband/aliasing compromises.
- Study notes: Useful “fast path” counterpart to longer `21_4_3239` variant.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_4_3239_5000.h`
- Purpose: Generated stage for `21_4` profile (`3239_5000`) with longer FIR.
- Important symbols/configuration: FIR length 672; tuple `{3,16,21,32,672,4,21,0,0}`.
- Dependencies: Standard.
- Integration role: Referenced in `src_table2` lines 318 and 338.
- Risks: Wrong stage selection versus `21_4_1080` changes both quality and CPU cost.
- Study notes: Doubling `subfilter_length` from 16 to 32 aligns with increased filter selectivity expectation.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_5_1728_5000.h`
- Purpose: Generated stage for `21_5` profile (`1728_5000`).
- Important symbols/configuration: FIR length 420; tuple `{4,17,21,20,420,5,21,0,0}`.
- Dependencies: Standard.
- Integration role: Referenced in `src_table2` lines 317 and 336.
- Risks: Appears in multiple table cells; any regression has broad routing impact.
- Study notes: This is the compact `21_5` form compared with the much longer `21_5_4535` variant.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_5_4535_5000.h`
- Purpose: Generated stage for `21_5` profile (`4535_5000`) with long FIR.
- Important symbols/configuration: FIR length 2184; tuple `{4,17,21,104,2184,5,21,0,0}`.
- Dependencies: Standard.
- Integration role: Referenced in `src_table1` line 215.
- Risks: High cycle count and memory compared with `21_5_1728`; mix-ups can heavily affect performance.
- Study notes: Good long-form quality stage for `21/5` ratio chains.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_80_3968_5000.h`
- Purpose: Generated stage for `21_80` profile (`3968_5000`), newest-generation retune.
- Important symbols/configuration: FIR length 3360; tuple `{19,5,21,160,3360,80,21,0,2}`; `shift=2` is unique in this set.
- Dependencies: Standard SRC runtime; depends on proper shift use in FIR accumulation/output.
- Integration role: Referenced in `src_table1` lines 130, 149, and 177.
- Risks: Very large rodata/compute; wrong shift or stage pairing can cause gain/clipping issues.
- Study notes: This is one of the heaviest stages in the table; profile memory and throughput impact explicitly.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_8_2160_5000.h`
- Purpose: Generated stage for `21_8` profile (`2160_5000`).
- Important symbols/configuration: FIR length 420; tuple `{3,8,21,20,420,8,21,0,0}`.
- Dependencies: Standard.
- Integration role: Referenced in `src_table2` lines 290, 318, 338.
- Risks: Multi-entry usage in table increases blast radius of regressions.
- Study notes: Compact `21_8` option; compare against longer `21_8_3239` for quality/perf.

## FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_8_3239_5000.h`
- Purpose: Generated stage for `21_8` profile (`3239_5000`) with longer FIR.
- Important symbols/configuration: FIR length 672; tuple `{3,8,21,32,672,8,21,0,0}`.
- Dependencies: Standard.
- Integration role: Referenced in `src_table2` lines 291, 320, 340.
- Risks: Selecting this instead of `21_8_2160` changes FIR complexity and output characteristics.
- Study notes: Same structural pattern as many `*_3239_*` entries: doubled `subfilter_length` vs shorter sibling, same `num_subfilters=21`.
