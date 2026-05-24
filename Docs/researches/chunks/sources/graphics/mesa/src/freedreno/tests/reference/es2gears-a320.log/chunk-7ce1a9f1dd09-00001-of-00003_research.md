## CHUNK Notes: `sources/graphics/mesa/src/freedreno/tests/reference/es2gears-a320.log` (bytes `0-262144`)

### Purpose
This chunk is a **reference GPU command stream trace** for `es2gears` on freedreno (`gpu_id: 330`), capturing low-level CP packet traffic and register programming for one fence/frame sequence. It appears intended for **driver regression comparison** rather than human-authored logic.

### Important symbols/configuration seen
- Command packets: `CP_INVALIDATE_STATE`, `CP_EVENT_WRITE`, `CP_DRAW_INDX`, `CP_LOAD_STATE`, `CP_REG_RMW`, `CP_WAIT_FOR_IDLE`, `CP_INDIRECT_BUFFER_PFD`, `CP_NOP`.
- Render/binner setup:
  - `RB_RENDER_CONTROL` enables GMEM path with bin width (`BIN_WIDTH=160`, `ENABLE_GMEM`).
  - `VSC_BIN_SIZE` and `VSC_PIPE[*]` configure binning; only pipe 0 is active in this excerpt.
  - Frame/depth targets set via `RB_FRAME_BUFFER_DIMENSION` (`300x300`), `RB_MRT[0].BUF_INFO` (`R8G8B8A8` tiled), `RB_DEPTH_INFO` (`DEPTHX_16`).
- Shader state:
  - Early minimal shader pass (`VS/FS length=1`) then later “real” pass (`VS length=36`, `FS length=4`).
  - `CP_LOAD_STATE` loads VS/FS instruction blobs from GPU addresses and pushes VS constant data (matrix-like float block + material/light-like values).
- Vertex fetch/decode:
  - `VFD_FETCH`/`VFD_DECODE` switch from single attribute/stride 12 to multi-attribute/stride 24.
- Draw pattern:
  - Large repeated `DI_PT_TRISTRIP` `CP_DRAW_INDX` batches with rolling `VFD_INDEX_MIN/MAX/OFFSET` windows and mostly `NUM_INDICES` 4 or 7.
  - `CP_SCRATCH_REG5/6/7` monotonic markers appear around draws (likely trace/debug checkpoints).

### Dependencies
- Depends on freedreno/A3xx packet/register definitions for decode readability.
- Depends on test harness outputs from `freedreno/tests/reference` and the `es2gears` workload.
- Uses GPU memory addresses for shaders/constants/VSC buffers supplied by runtime allocation.

### Integration role
- Acts as a **golden/reference trace** for CI/manual diffing when command emission changes.
- Helps validate correct programming order across CP, UCHE invalidation, shader load, VFD config, and repeated draw submission.

### Risks / caveats
- Contains many `UNKNOWN_*` registers (`0x0C3D`, `0x0E43`, `0x0EE0`, `0x0F03`), so semantics are partially opaque.
- Frequent `NEEDS WFI` warnings around scratch writes suggest ordering/synchronization sensitivity.
- GPU virtual addresses and scratch counters are volatile across runs; naive diffing can be noisy.
- This is only chunk `1/3`; end-of-frame behavior and teardown are not visible here.

### Study notes
- Best way to read this chunk is by phases:
  1. Global state init + cache/binner setup.
  2. Small bootstrap draw(s) and scissor/viewport setup.
  3. Full shader/constant load.
  4. Long indexed tristrip draw loop with repeating state template and changing index windows.
