## `sources/graphics/mesa/src/freedreno/tests/reference/crash.log` (chunk 1/2, bytes 0-262144)

### Purpose
This is a **reference GPU crash snapshot** for Freedreno A6xx test coverage. It captures a full post-fault state (kernel metadata, ring/BO state, register files, indexed debug blocks, shader memory banks, and cluster contexts) so tooling/decoders can be regression-tested.

### Important symbols/configuration seen
- Crash metadata: `module: msm`, `comm: crashit`, `cmdline: ./crashit IB1 4 5`, `chip_id=0x6030002`.
- Queue progress: ringbuffer `last-fence: 1`, `retired-fence: 0`, `rptr: 40`, `wptr: 56` (pending work at crash capture).
- Busy/hang hints:
  - `RBBM_STATUS` shows `CP_BUSY` and `CP_AHB_BUSY_CX_MASTER`.
  - `CP_CRASH_DUMP_CNTL/STATUS` enabled.
  - `CP_IB1_BASE` populated; `CP_IB1_REM_SIZE: 0` at snapshot.
- Broad register families dumped: `RBBM_*`, `CP_*`, `VBIF_*`, `UCHE_*`, `GRAS_*`, `VPC_*`, `RB_*`, `HLSQ_*`, `SP_*`, and `GMU_*`.
- Indexed debug blocks include `CP_SQE_STAT`, `CP_DRAW_STATE`, `CP_UCODE_DBG_DATA`, `CP_ROQ`, `CP_MEMPOOL`.
- Shader memory blocks enumerate many `A6XX_*` regions (TP/SP/HLSQ banks, tags, const RAM, metadata).
- Repeated poison/sentinel patterns: `deadbeef`, `deafbead`, and decode lines marked `no match`.

### Dependencies and integration role
- Depends on Linux `msm` crash-dump interfaces plus Freedreno register naming/decoding tables.
- Serves as a **golden input** for reference tests under `freedreno/tests/reference`, validating:
  - register decode stability,
  - instruction decode behavior on corrupted/unknown words,
  - parser resilience on very large mixed text+hex dumps.

### Risks / caveats
- This appears intentionally adversarial (`crashit`, many poisoned values), so not all fields represent normal runtime semantics.
- Large portions are opaque binary/unknown blocks; naive parsers can mis-handle formatting or overflow assumptions.
- Chunk is partial (1/2): root-cause interpretation is incomplete without the second half.
- Architecture-specific (A6xx); portability of conclusions is limited.

### Study notes
- Treat as a **decoder robustness specimen**, not just a hardware failure report.
- Prioritize these correlation points when reviewing parser logic:
  - header/ringbuffer fence state vs `CP_RB_*`/`CP_ROQ_*`,
  - crash-dump enable/status registers,
  - sections with `no match` and poisoned instruction banks,
  - duplicated context dumps (e.g., GRAS context blocks) for consistency checks.
- Good candidate for building targeted tests around:
  - sentinel-filled banks,
  - malformed/unknown opcode decode output,
  - extremely large contiguous register regions.
