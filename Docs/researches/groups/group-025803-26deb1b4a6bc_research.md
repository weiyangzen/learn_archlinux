### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_10_21_2500_5000.h`
- **Purpose:** Generated IPC4 SRC FIR profile for the 10↔21 family (`2500_5000` tuning point).
- **Key symbols/config:** `src_int32_10_21_2500_5000_fir[480]`; stage tuple `{2,1,10,48,480,21,10,0,1}`.
- **Dependencies/integration:** Needs `<stdint.h>`, `__cold_rodata`, and `struct src_stage` from SRC core; consumed by runtime stage-selection tables.
- **Risks/study notes:** Large static table; wrong profile selection will cause spectral errors. Coefficients are symmetric (linear-phase FIR).

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_10_21_3455_5000.h`
- **Purpose:** Alternate 10↔21 FIR set tuned for `3455_5000`.
- **Key symbols/config:** `..._fir[640]`; tuple `{2,1,10,64,640,21,10,0,1}` (longer than 2500 variant).
- **Dependencies/integration:** Same SRC infrastructure; selected when this quality/ratio point is requested.
- **Risks/study notes:** More taps increase CPU/cache pressure but improve transition-band behavior.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_10_21_4535_5000.h`
- **Purpose:** High-length 10↔21 FIR set for `4535_5000`.
- **Key symbols/config:** `..._fir[2320]`; tuple `{2,1,10,232,2320,21,10,0,1}`.
- **Dependencies/integration:** Plugged into the same IPC4 SRC stage graph; this is the heavy-duty option in this subgroup.
- **Risks/study notes:** Very large ROM footprint and compute load; good candidate to profile for MIPS hotspots.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_10_9_4535_5000.h`
- **Purpose:** FIR profile for the 10↔9 family at `4535_5000`.
- **Key symbols/config:** `..._fir[1080]`; tuple `{8,9,10,108,1080,9,10,0,0}`.
- **Dependencies/integration:** Uses the same `src_stage` interface; ratio family differs from 10↔21 set.
- **Risks/study notes:** Distinct tuple shape vs 10↔21 indicates different polyphase layout assumptions.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_16_21_4319_5000.h`
- **Purpose:** 16↔21 FIR coefficients (`4319_5000`).
- **Key symbols/config:** `..._fir[1472]`; tuple `{17,13,16,92,1472,21,16,0,0}`.
- **Dependencies/integration:** Consumed by SRC conversion path for this ratio family.
- **Risks/study notes:** Long filter; mismatch with scheduler/buffer sizing could increase latency.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_16_21_4535_5000.h`
- **Purpose:** 16↔21 FIR coefficients (`4535_5000`) with larger kernel.
- **Key symbols/config:** `..._fir[2048]`; tuple `{17,13,16,128,2048,21,16,0,0}`.
- **Dependencies/integration:** Same stage API, different fidelity point than 4319 set.
- **Risks/study notes:** Heavier than 4319 version; likely better stopband, higher cost.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_16_7_4082_5000.h`
- **Purpose:** 16↔7 ratio profile (`4082_5000`).
- **Key symbols/config:** `..._fir[896]`; tuple `{3,7,16,56,896,7,16,0,0}`.
- **Dependencies/integration:** Used in conversion paths where 7/16 family is needed.
- **Risks/study notes:** Non-21 denominator family; verify selector logic handles family boundaries correctly.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_1_2_2268_5000.h`
- **Purpose:** Compact 1↔2 half-band-like SRC profile (`2268_5000`).
- **Key symbols/config:** `..._fir[36]`; tuple `{1,0,1,36,36,2,1,0,1}`.
- **Dependencies/integration:** Minimal-tap up/down conversion building block.
- **Risks/study notes:** Small tap count means cheaper compute but weaker transition than longer 1↔2 variants.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_1_2_2500_5000.h`
- **Purpose:** 1↔2 profile at `2500_5000`.
- **Key symbols/config:** `..._fir[40]`; tuple `{1,0,1,40,40,2,1,0,1}`.
- **Dependencies/integration:** Drop-in alternative to 1↔2 2268 set.
- **Risks/study notes:** Similar structure with slightly longer kernel; likely incremental quality gain.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_1_2_2721_5000.h`
- **Purpose:** 1↔2 profile (`2721_5000`).
- **Key symbols/config:** `..._fir[44]`; tuple `{1,0,1,44,44,2,1,0,1}`.
- **Dependencies/integration:** Same runtime interface as other 1↔2 files.
- **Risks/study notes:** Progressively increasing taps across 2268→2721 variants suggests quality laddering.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_1_2_3401_5000.h`
- **Purpose:** 1↔2 profile (`3401_5000`).
- **Key symbols/config:** `..._fir[60]`; tuple `{1,0,1,60,60,2,1,0,1}`.
- **Dependencies/integration:** Selected by SRC quality/rate table.
- **Risks/study notes:** Larger kernel; check if this variant is used on low-power paths.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_1_2_3887_5000.h`
- **Purpose:** 1↔2 profile (`3887_5000`).
- **Key symbols/config:** `..._fir[84]`; tuple `{1,0,1,84,84,2,1,0,1}`.
- **Dependencies/integration:** Same family, longer response.
- **Risks/study notes:** Rising coefficient magnitude near center implies strong low-pass concentration.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_1_2_4535_5000.h`
- **Purpose:** Long 1↔2 profile (`4535_5000`).
- **Key symbols/config:** `..._fir[192]`; tuple `{1,0,1,192,192,2,1,0,1}`.
- **Dependencies/integration:** High-fidelity option in 1↔2 set.
- **Risks/study notes:** Significant per-sample cost vs smaller 1↔2 filters.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_1_3_2268_5000.h`
- **Purpose:** 1↔3 profile (`2268_5000`).
- **Key symbols/config:** `..._fir[52]`; tuple `{1,0,1,52,52,3,1,0,2}`.
- **Dependencies/integration:** Uses same SRC stage abstraction; distinct `3` denominator family.
- **Risks/study notes:** Final tuple field `2` differs from many peers; worth checking semantic meaning in core code.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_1_3_4535_5000.h`
- **Purpose:** 1↔3 high-length profile (`4535_5000`).
- **Key symbols/config:** `..._fir[260]`; tuple `{1,0,1,260,260,3,1,0,1}`.
- **Dependencies/integration:** Higher-fidelity 1↔3 alternative.
- **Risks/study notes:** Same family as prior file but different last-field flag (`1` vs `2`), so stage behavior may differ.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_1_4_1512_5000.h`
- **Purpose:** 1↔4 profile (`1512_5000`).
- **Key symbols/config:** `..._fir[52]`; tuple `{1,0,1,52,52,4,1,0,2}`.
- **Dependencies/integration:** Low-complexity branch for 1↔4 conversions.
- **Risks/study notes:** Smaller table likely chosen for lighter mode.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_1_4_2268_5000.h`
- **Purpose:** 1↔4 profile (`2268_5000`).
- **Key symbols/config:** `..._fir[60]`; tuple `{1,0,1,60,60,4,1,0,2}`.
- **Dependencies/integration:** Same family; moderate tap increase from 1512 set.
- **Risks/study notes:** Verify profile mapping avoids accidental cross-family picks (1↔3 vs 1↔4).

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_1_4_4535_5000.h`
- **Purpose:** Long 1↔4 profile (`4535_5000`).
- **Key symbols/config:** `..._fir[332]`; tuple `{1,0,1,332,332,4,1,0,2}`.
- **Dependencies/integration:** High-fidelity endpoint for this family.
- **Risks/study notes:** Large impulse response increases latency and footprint.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_1_6_1134_5000.h`
- **Purpose:** 1↔6 profile (`1134_5000`).
- **Key symbols/config:** `..._fir[68]`; tuple `{1,0,1,68,68,6,1,0,3}`.
- **Dependencies/integration:** Used where 6-ratio path is required.
- **Risks/study notes:** Unique final flag `3`; inspect core parser for mode meaning.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_20_21_1250_5000.h`
- **Purpose:** 20↔21 profile (`1250_5000`), near-unity ratio fine conversion.
- **Key symbols/config:** `..._fir[320]`; tuple `{1,1,20,16,320,21,20,0,0}`.
- **Dependencies/integration:** For precise clock-domain alignment with small ratio delta.
- **Risks/study notes:** Near-unity conversions are sensitive to selector mistakes; artifacts can be subtle.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_20_21_2500_5000.h`
- **Purpose:** 20↔21 profile (`2500_5000`).
- **Key symbols/config:** `..._fir[560]`; tuple `{1,1,20,28,560,21,20,0,0}`.
- **Dependencies/integration:** Same family with longer kernel than 1250 set.
- **Risks/study notes:** Increased taps improve rejection but add processing overhead.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_20_21_3125_5000.h`
- **Purpose:** 20↔21 profile (`3125_5000`).
- **Key symbols/config:** `..._fir[640]`; tuple `{1,1,20,32,640,21,20,0,0}`.
- **Dependencies/integration:** Mid/high complexity option in 20↔21 ladder.
- **Risks/study notes:** Ensure scheduling budget accounts for this step-up in tap count.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_20_21_4167_5000.h`
- **Purpose:** 20↔21 profile (`4167_5000`).
- **Key symbols/config:** `..._fir[1200]`; tuple `{1,1,20,60,1200,21,20,0,0}`.
- **Dependencies/integration:** Long-kernel variant for stricter response.
- **Risks/study notes:** ROM + compute heavy; likely not ideal for constrained DSP loads.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_20_21_4535_5000.h`
- **Purpose:** Maximum-length 20↔21 profile (`4535_5000`).
- **Key symbols/config:** `..._fir[2080]`; tuple `{1,1,20,104,2080,21,20,0,0}`.
- **Dependencies/integration:** Top-end quality point for this ratio family.
- **Risks/study notes:** Highest complexity in this subset; prime target for performance profiling.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_20_7_2976_5000.h`
- **Purpose:** 20↔7 profile (`2976_5000`).
- **Key symbols/config:** `..._fir[560]`; tuple `{1,3,20,28,560,7,20,0,0}`.
- **Dependencies/integration:** Non-21 family, likely used in decimation/interpolation chains with 7 denominator.
- **Risks/study notes:** Different tuple prefix (`1,3,...`) vs 20↔21 may imply different phase scheduling.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_10_2500_5000.h`
- **Purpose:** 21↔10 profile (`2500_5000`).
- **Key symbols/config:** `..._fir[504]`; tuple `{9,19,21,24,504,10,21,0,0}`.
- **Dependencies/integration:** Part of 21↔10 conversion set; used by selector according to requested operating point.
- **Risks/study notes:** Tuple prefix differs strongly from 20↔21/1↔N files; avoid assuming uniform field semantics.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_10_3455_5000.h`
- **Purpose:** 21↔10 profile (`3455_5000`).
- **Key symbols/config:** `..._fir[756]`; tuple `{9,19,21,36,756,10,21,0,0}`.
- **Dependencies/integration:** Higher-length alternative in same ratio family.
- **Risks/study notes:** More taps than 2500 profile; potential MIPS jump.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_10_4535_5000.h`
- **Purpose:** Longest 21↔10 profile (`4535_5000`).
- **Key symbols/config:** `..._fir[2520]`; tuple `{9,19,21,120,2520,10,21,0,0}`.
- **Dependencies/integration:** High-fidelity edge of the 21↔10 ladder.
- **Risks/study notes:** Very large kernel and table; carefully validate memory placement (`__cold_rodata`) in final image.

### FILE: `sources/multimedia/sof/src/audio/src/coef/src_ipc4_int32_21_16_4319_5000.h`
- **Purpose:** 21↔16 profile (`4319_5000`).
- **Key symbols/config:** `..._fir[1596]`; tuple `{3,4,21,76,1596,16,21,0,0}`.
- **Dependencies/integration:** Separate ratio family used by IPC4 SRC graph when 16/21-related conversion is needed.
- **Risks/study notes:** Complex family-specific tuple; confirm parser supports all prefix patterns (`3,4`, `9,19`, `1,1`, `1,0`, etc.).
