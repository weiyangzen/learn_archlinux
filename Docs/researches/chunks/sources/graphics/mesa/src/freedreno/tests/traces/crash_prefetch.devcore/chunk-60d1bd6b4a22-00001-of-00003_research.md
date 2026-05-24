## `sources/graphics/mesa/src/freedreno/tests/traces/crash_prefetch.devcore` (chunk `00001/00003`)

### Purpose
This chunk is a **freedreno GPU devcore crash snapshot** for a Vulkan dEQP run (`deqp-vk`) on `msm`, capturing GPU/GMU state at crash time for later offline diagnosis/replay.

### Important symbols / configuration captured
- Run context:
  - `kernel: 5.19.0-rc6+`
  - `module: msm`
  - `comm: deqp-vk`
  - specific dEQP case: `dEQP-VK.renderpass2.dedicated_allocation.attachment_allocation.roll.46`
  - `gpu-initialized: 1`, `revision: 618 (6.1.8.0)`
- Ringbuffer state:
  - `id: 0`, `size: 32768`
  - `rptr: 12`, `wptr: 83`
  - `last-fence: 252991`, `retired-fence: 252990` (one fence appears outstanding)
  - command/data payload is `!!ascii85` encoded.
- BO snapshots (`bos`):
  - many BOs with `iova`, `size`, and partial `data` blobs (also `ascii85`).
  - includes large allocations (e.g., 1 MiB at `0x00000001000e7000`) and many smaller descriptor/state-looking BOs.
- GMU state:
  - `gmu-log`, `gmu-hfi`, `gmu-debug` regions with IOVA/size.
  - `gmu-hfi` includes `queue-history` arrays and encoded queue memory.
- Register dumps:
  - large `registers` and `registers-gmu` maps (`offset`, `value`) plus `indexed-registers` sections:
    - `CP_SQE_STAT`
    - `CP_DRAW_STATE`
    - `CP_UCODE_DBG_DATA`

### Dependencies and integration role
- Depends on:
  - Linux `msm` kernel driver state format.
  - Freedreno/Mesa trace tooling that emits and later parses `.devcore`.
  - dEQP Vulkan test harness invocation context.
- Integration role:
  - Artifact for **post-mortem GPU debugging** (command stream + memory + register snapshots).
  - Likely consumed by internal replay/decoder/debug scripts in freedreno trace test workflows.

### Risks / caveats in this chunk
- This is only **chunk 1/3**; interpretation is incomplete without later chunks.
- Most meaningful payloads are binary in `ascii85`; manual reading is low-signal without decoding tools.
- Register meaning is hardware-specific; values alone are hard to classify without register DB/maps.
- Some fields show sentinel/debug patterns (`deadbeef`, `babeface`) that can indicate uninitialized/debug fill areas and should not be over-interpreted.

### Study notes
- Start triage from:
  - ringbuffer delta (`wptr-rptr`) + fence gap for “stuck vs progressing” clues.
  - `gmu-hfi queue-history` for host/firmware queue pressure.
  - BOs near CP/descriptor regions referenced by active ringbuffer packets.
- For next chunk(s), prioritize:
  - continuation/completion of large register tables and BO blobs.
  - any explicit fault/interrupt status fields that identify the failing engine/stage.
