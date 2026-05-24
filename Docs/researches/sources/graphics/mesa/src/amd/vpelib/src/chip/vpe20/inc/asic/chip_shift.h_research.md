# Research: sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/asic/chip_shift.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/asic/chip_shift.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/asic/chip_shift.h/chunk-258028685ae1-00001-of-00002_research.md` |
| 2 | 262144-286839 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/asic/chip_shift.h/chunk-258028685ae1-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-258028685ae1-00001-of-00002`

## CHUNK Research Notes: `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/asic/chip_shift.h` (bytes 0–262144)

### Purpose
This chunk is an auto-generated register bitfield shift map for AMD VPE 2.0-era blocks.  
It defines `__SHIFT` constants used to place/extract field values in MMIO registers; it contains no executable logic.

### Important Symbols / Configuration
- Naming convention is consistent: `REGISTER__FIELD__SHIFT`.
- Core control domain in this chunk is `VPEC_*`:
  - Microcode load/control (`VPEC_UCODE_*`, `VPEC_F32_CNTL`, checksums/version).
  - Power/clock/reset (`VPEC_POWER_CNTL`, `VPEC_CLK_CTRL`, `VPEC_PG_*`, `VPEC_CLOCK_GATING_STATUS`).
  - Scheduling/preemption/watchdog (`VPEC_PROCESS_QUANTUM*`, `VPEC_CONTEXT_SWITCH_THRESHOLD`, `VPEC_WATCHDOG_CNTL`, `VPEC_FREEZE`).
  - Queue programming (`VPEC_QUEUE0..7_*`): RB/IB/CMDIB/3DLUTIB base, ptrs, doorbell, context status, preempt.
- Display/video pipeline domains included:
  - `VPCDC_*` (front-end/back-end config, sync, debug, mem power),
  - `VPCNVC_*` (format conversion, color keying, pre-CSC/degamma),
  - `VPDSCL_*`/`VPISHARP_*` (scaling, coefficients, sharpen/EASF),
  - `VPCM_*` (post-CSC/gamma/histogram),
  - `VPDPP_*` top controls/CRC/debug,
  - `VPMPC_*` and `VPMPCC_*` (mux/composition/output CSC/OGAM/MCM/RMCM),
  - `PERFCOUNTER_*` perfmon control/state.
- Strong repeated patterns (especially queue 0–7 and many LUT/gamut region registers) suggest generation from IP register specs.

### Dependencies
- Expected companion headers: register address and mask definitions (typically `*_d.h` / `*_mask.h` style), plus MMIO read/write helpers.
- Driver code likely composes fields with shifts+mask macros; this header alone is insufficient for safe bit packing.
- Depends on hardware/IP version alignment (`vpe20`); same field names may differ across ASIC generations.

### Integration Role
- Acts as the low-level ABI layer between vpelib programming code and hardware register layout.
- Central for queue setup, context switching, memory/power state management, and video pipeline programming (CSC/scaling/gamma/composition).

### Risks
- Manual edits are high risk if this file is generated; drift from source register database can silently break hardware programming.
- `__SHIFT` values without widths/masks increase chance of incorrect packing if callers misuse masks.
- Many `RESERVED*` fields are present; accidental writes to reserved bits can trigger undefined behavior.
- Repeated queue blocks invite copy/paste mistakes in consumer code (wrong queue index register symbol).
- This chunk is partial (cuts off mid-definition near `VPMPC_RMCM_SHAPER_RAMA_END_CNTL_G`), so full-file conclusions should be deferred until chunk 2.

### Study Notes
- Treat as reference metadata, not logic.
- When auditing callsites, verify each write uses the matching field mask and queue index.
- For understanding data path, trace in this order: `VPEC queue/dispatch -> VPCNVC/VPDSCL/VPCM -> VPMPC/VPMPCC -> CRC/debug/status`.
- Prioritize validation around preemption, doorbells, and LUT programming paths; those are dense and error-prone.

### Chunk 2: `chunk-258028685ae1-00002-of-00002`

### `sources/graphics/mesa/src/amd/vpelib/src/chip/vpe20/inc/asic/chip_shift.h` (chunk `...00002-of-00002`)

- **Purpose**
  - This chunk is a generated register-field shift map for VPE 2.0 ASIC blocks.
  - It defines `__SHIFT` constants used to place field values into hardware register bit positions.

- **Important symbols / configuration surfaces**
  - `VPMPC_RMCM_*`: color-management/shaper + 3D LUT + gamut-remap programming.
  - `VPMPC_RMCM_SHAPER_RAMA_REGION_*`: repeated region descriptors (`LUT_OFFSET`, `NUM_SEGMENTS`) for many exp regions (0..33 visible here).
  - `VPMPC_RMCM_3DLUT_*`: LUT mode/size/select, read-write control, data paths (`DATA`, `DATA_30BIT`), normalization and RGB output offset/scale.
  - `VPMPC_RMCM_GAMUT_REMAP_*`: coefficient format/mode and matrix coefficient register pairs (`C11..C34`).
  - `VPMPC_RMCM_MEM_PWR_CTRL`: force/disable/low-power/state fields for shaper and 3DLUT memories.
  - `VPFMT_*`: output formatting controls (pixel encoding, truncation, spatial dithering, seeds, clamp, subsampler memory power).
  - `VPOPP_PIPE_*`: per-pipe output control, alpha, background extension/color.
  - `VPOPP_TOP_*`: top-level clock gating, debug bus select, CRC control/results, FROD control/memory power.

- **Dependencies**
  - Consumed with corresponding register addresses and masks (typically sibling autogenerated headers such as offset/mask headers).
  - Used by bitfield packing helpers in driver code that do read-modify-write on MMIO registers.

- **Integration role**
  - Serves as a low-level ABI between software register programming logic and ASIC bit layout.
  - Bridges multiple pipeline stages: RMCM (color transform), VPFMT (format/dither/clamp/subsample), VPOPP pipe/top (pipe behavior, diagnostics, CRC).

- **Risks / correctness concerns**
  - Highly repetitive macros increase copy/paste or generation-drift risk across region indices.
  - Confusion risk between similarly named control vs current-status fields (for example mode/current pairs).
  - Power-control fields (`*_PWR_FORCE`, `*_PWR_DIS`, `*_LOW_PWR_MODE`) can conflict if software sequencing is wrong.
  - Incorrect shift use around packed 16-bit pairs (`...__SHIFT 0x0` and `0x10`) can silently corrupt adjacent fields.

- **Study notes**
  - Naming pattern is consistent: `REGISTER__FIELD__SHIFT`.
  - Many registers are two-field packed words with lower/upper 16-bit halves.
  - This is metadata only: no logic, no validation, no side-effect handling; safety depends on callers using matching masks and legal value ranges.
