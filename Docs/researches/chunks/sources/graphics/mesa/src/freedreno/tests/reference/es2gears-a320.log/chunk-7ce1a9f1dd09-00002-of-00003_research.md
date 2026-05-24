## CHUNK Notes — `sources/graphics/mesa/src/freedreno/tests/reference/es2gears-a320.log` (chunk-7ce1a9f1dd09-00002-of-00003)

### Purpose
This chunk is a decoded Adreno A320 command stream segment from the `es2gears` reference run, showing sustained indexed draw submission (`CP_DRAW_INDX`) plus periodic shader-state refreshes. It appears to capture the middle of a frame or repeated frame pattern rather than setup/teardown.

### Important symbols and configuration
- Draw packet pattern:
  - `CP_DRAW_INDX` with `PRIM_TYPE = DI_PT_TRISTRIP`
  - `SOURCE_SELECT = DI_SRC_SEL_AUTO_INDEX`
  - `NUM_INDICES` alternates mainly between `4` and `7`
  - `NUM_INSTANCES = 0` (non-instanced path)
- Index window programming before each draw:
  - `VFD_INDEX_MIN / VFD_INDEX_MAX / VFD_INDEX_OFFSET` advance in small ranges
  - `PC_RESTART_INDEX = 0xffffffff` consistently set
- Reused fixed state:
  - `PC_VERTEX_REUSE_BLOCK_CNTL = 0xb`
  - frequent `CP_WAIT_FOR_IDLE`
- Tracking/debug registers:
  - `CP_SCRATCH_REG5` and `CP_SCRATCH_REG7` increment monotonically, acting like CPU/GPU progress markers
  - many writes flagged with `NEEDS WFI`
- Periodic state reload sequence:
  - `UCHE_CACHE_INVALIDATE{0,1}_REG` (`ENTIRE_CACHE`)
  - `CP_LOAD_STATE` to `SB_VERT_SHADER` constants (`NUM_UNIT = 20`, then `NUM_UNIT = 2`)
  - `VFD_FETCH`/`VFD_DECODE` reprogrammed for two vertex attributes (`VFMT_32_32_32_FLOAT`, stride `24`)
  - vertex buffer base changes observed (`0x127ee000` then `0x127f0000`)

### Dependencies and integration role
- Depends on freedreno packet decoding conventions and Adreno register semantics.
- Serves as a golden/reference trace for Mesa freedreno test validation (command ordering, state transitions, draw decomposition).
- Integrates as evidence of how GLES2 `es2gears` geometry is lowered into many small strip draws and periodic constant updates.

### Risks / correctness concerns
- Very high command churn (`WAIT_FOR_IDLE` + per-draw index reprogramming) may mask performance regressions if reused as a “normal” workload baseline.
- Full UCHE invalidations around constant loads are heavy; unexpected frequency could indicate conservative synchronization.
- Any parser/analyzer that assumes one-time vertex format setup will fail on this trace because fetch/decode state is rebound mid-stream.

### Study notes
- Treat this as a repetitive motif:
  1. scratch writes
  2. wait-for-idle
  3. index window update
  4. draw(4/7)
  5. occasionally: cache invalidate + VS constant reload + VFD rebinding
- For deeper understanding, correlate draw ranges (`VFD_INDEX_*`) with original gear mesh batches to see why strips are split into 4/7 index groups.

