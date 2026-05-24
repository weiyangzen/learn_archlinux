# Research: sources/multimedia/sof/src/include/sof/audio/coefficients/pdm_decim/pdm_decim_table.h

Source group: `group-025879-6ccdecb9487a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/include/sof/audio/coefficients/pdm_decim/pdm_decim_fir.h`
- **Purpose:** Defines the common metadata container (`struct pdm_decim`) for PDM decimation FIR coefficient sets.
- **Important symbols/configuration:** `struct pdm_decim` fields: decimation ratio, tap length, output shift/scaling, normalized pass/stop-band edges, ripple specs, and `coef` pointer.
- **Dependencies:** `<stdint.h>` for `int32_t`.
- **Integration role:** Contract type used by all generated filter headers and by the selection table.
- **Risks:** No include of generation/version metadata; consumers must interpret field units correctly.
- **Study notes:** This is the key schema; all other files instantiate it.

### FILE: `sources/multimedia/sof/src/include/sof/audio/coefficients/pdm_decim/pdm_decim_int32_02_4323_5100_010_095.h`
- **Purpose:** Provides one decimate-by-2 FIR design and its descriptor.
- **Important symbols/configuration:**  
  - `fir_int32_02_4323_5100_010_095[95]` (symmetric taps, linear-phase pattern).  
  - `pdm_decim_int32_02_4323_5100_010_095 = {2, 95, 0, 4323, 5100, 10, 95, ...}`.
- **Dependencies:** `<stdint.h>`, and `struct pdm_decim` type from shared header (indirectly via includer).
- **Integration role:** Lower-spec/alternate factor-2 option in filter candidate list.
- **Risks:** Global definition in header can cause multiple-definition issues if included in more than one C translation unit.
- **Study notes:** Center coefficients dominate magnitude; no post-shift suggests direct accumulator scaling.

### FILE: `sources/multimedia/sof/src/include/sof/audio/coefficients/pdm_decim/pdm_decim_int32_02_4375_5100_010_095.h`
- **Purpose:** Provides a second decimate-by-2 FIR variant with different passband edge.
- **Important symbols/configuration:**  
  - `fir_int32_02_4375_5100_010_095[101]`.  
  - `pdm_decim_int32_02_4375_5100_010_095 = {2, 101, 0, 4375, 5100, 10, 95, ...}`.
- **Dependencies:** Same pattern as other generated coefficient headers.
- **Integration role:** Preferred factor-2 entry (placed earlier in table for selection priority).
- **Risks:** Same header-global-definition risk; longer tap count raises compute cost vs the 95-tap alternative.
- **Study notes:** Filename suffix `_095` reflects attenuation spec, not array length.

### FILE: `sources/multimedia/sof/src/include/sof/audio/coefficients/pdm_decim/pdm_decim_int32_03_4375_5100_010_095.h`
- **Purpose:** Decimate-by-3 FIR coefficients and descriptor.
- **Important symbols/configuration:**  
  - `fir_int32_03_4375_5100_010_095[157]`.  
  - Descriptor `{3, 157, 1, 4375, 5100, 10, 95, ...}` (shift=1).
- **Dependencies:** `<stdint.h>` plus shared `struct pdm_decim`.
- **Integration role:** Candidate for CIC/FIR stage planning when factor 3 is compatible.
- **Risks:** 157 taps increase latency/CPU; fixed shift must match accumulator headroom assumptions.
- **Study notes:** Symmetric impulse response indicates linear phase and predictable group delay.

### FILE: `sources/multimedia/sof/src/include/sof/audio/coefficients/pdm_decim/pdm_decim_int32_04_4318_5100_010_095.h`
- **Purpose:** Decimate-by-4 FIR preset.
- **Important symbols/configuration:**  
  - `fir_int32_04_4318_5100_010_095[195]`.  
  - Descriptor `{4, 195, 2, 4318, 5100, 10, 95, ...}`.
- **Dependencies:** Same generated-header pattern.
- **Integration role:** Mid-factor option balancing decimation efficiency and output-rate compatibility.
- **Risks:** Very long tap set (195) impacts memory footprint and per-sample MAC count.
- **Study notes:** Shift grows with decimation factor progression (`0/1/2/...` trend).

### FILE: `sources/multimedia/sof/src/include/sof/audio/coefficients/pdm_decim/pdm_decim_int32_05_4325_5100_010_095.h`
- **Purpose:** Decimate-by-5 FIR preset.
- **Important symbols/configuration:**  
  - `fir_int32_05_4325_5100_010_095[249]`.  
  - Descriptor `{5, 249, 2, 4325, 5100, 10, 95, ...}`.
- **Dependencies:** Same as peers.
- **Integration role:** Available but intentionally lower preference in table ordering notes.
- **Risks:** High computational load; factor 5 can produce less compatible intermediate rates (explicitly noted in table comments).
- **Study notes:** Large center coefficients indicate high gain concentration near midpoint.

### FILE: `sources/multimedia/sof/src/include/sof/audio/coefficients/pdm_decim/pdm_decim_int32_06_4172_5100_010_095.h`
- **Purpose:** Decimate-by-6 FIR preset.
- **Important symbols/configuration:**  
  - `fir_int32_06_4172_5100_010_095[247]`.  
  - Descriptor `{6, 247, 2, 4172, 5100, 10, 95, ...}`.
- **Dependencies:** Standard generated-header dependencies.
- **Integration role:** Preferred over factor 5 in table ordering for better practical compatibility.
- **Risks:** Long filter; tighter passband (`4172`) may be selected only when rate constraints allow.
- **Study notes:** Similar stopband/ripple targets as most 95 dB variants in this group.

### FILE: `sources/multimedia/sof/src/include/sof/audio/coefficients/pdm_decim/pdm_decim_int32_08_4156_5301_010_090.h`
- **Purpose:** Decimate-by-8 FIR preset with different stopband spec family.
- **Important symbols/configuration:**  
  - `fir_int32_08_4156_5301_010_090[249]`.  
  - Descriptor `{8, 249, 3, 4156, 5301, 10, 90, ...}`.
- **Dependencies:** Same base dependencies.
- **Integration role:** Higher-ratio decimation candidate; part of 90 dB attenuation family.
- **Risks:** Different stopband/ripple target set from 95 dB filters may affect quality/perf tradeoff selection.
- **Study notes:** `_090` attenuation and `5301` stopband distinguish it from `_095`/`5100` group.

### FILE: `sources/multimedia/sof/src/include/sof/audio/coefficients/pdm_decim/pdm_decim_int32_10_4156_5345_010_090.h`
- **Purpose:** Decimate-by-10 FIR preset.
- **Important symbols/configuration:**  
  - `fir_int32_10_4156_5345_010_090[250]`.  
  - Descriptor `{10, 250, 3, 4156, 5345, 10, 90, ...}`.
- **Dependencies:** Same generated-header pattern.
- **Integration role:** Provided but lower preference than 12 in table due to factor-10 compatibility concerns.
- **Risks:** Even length (250) and large dynamic range require careful fixed-point accumulation/scaling logic in caller.
- **Study notes:** Table comments explicitly deprioritize factor 10 when nearby alternatives exist.

### FILE: `sources/multimedia/sof/src/include/sof/audio/coefficients/pdm_decim/pdm_decim_int32_12_4156_5345_010_090.h`
- **Purpose:** Decimate-by-12 FIR preset in same spec family as factor-10 variant.
- **Important symbols/configuration:**  
  - `fir_int32_12_4156_5345_010_090[250]`.  
  - Descriptor `{12, 250, 3, 4156, 5345, 10, 90, ...}`.
- **Dependencies:** Same as other coefficient headers.
- **Integration role:** High-ratio candidate, ordered before factor 10 in selection list.
- **Risks:** Heavy compute and memory; quality/performance depends on runtime selector constraints.
- **Study notes:** Same tap count/spec envelope as factor-10 file, but different decimation ratio.

### FILE: `sources/multimedia/sof/src/include/sof/audio/coefficients/pdm_decim/pdm_decim_table.h`
- **Purpose:** Central compile-time registry of available PDM decimation FIR presets and selection order.
- **Important symbols/configuration:**  
  - `#if CONFIG_INTEL_DMIC_FIR_DECIMATE_BY_*` gates which headers/filters are built.  
  - `struct pdm_decim *fir_list[]` ordered by quality and practical preference; `NULL` terminator.
  - Comments define selection policy and naming scheme semantics.
- **Dependencies:** `pdm_decim_fir.h`, `<stddef.h>`, and all enabled generated coefficient headers.
- **Integration role:** Entry point used by DMIC decimation logic to iterate candidate filters.
- **Risks:**  
  - Selection is order-sensitive; accidental reordering can silently change runtime quality/rate behavior.  
  - This header defines `fir_list` (not `extern`), so multi-TU inclusion can cause duplicate symbols unless build discipline ensures single inclusion in one C file.
- **Study notes:** Decimation factors 5 and 10 are intentionally not preferred despite being available, reflecting system-level sample-rate compatibility strategy.

