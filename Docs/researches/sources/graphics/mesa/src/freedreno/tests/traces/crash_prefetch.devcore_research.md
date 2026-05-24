# Research: sources/graphics/mesa/src/freedreno/tests/traces/crash_prefetch.devcore

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/freedreno/tests/traces/crash_prefetch.devcore`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/traces/crash_prefetch.devcore/chunk-60d1bd6b4a22-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/traces/crash_prefetch.devcore/chunk-60d1bd6b4a22-00002-of-00003_research.md` |
| 3 | 524288-656627 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/traces/crash_prefetch.devcore/chunk-60d1bd6b4a22-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-60d1bd6b4a22-00001-of-00003`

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

### Chunk 2: `chunk-60d1bd6b4a22-00002-of-00003`

## `sources/graphics/mesa/src/freedreno/tests/traces/crash_prefetch.devcore` (chunk `262144-524288`)

- **Purpose (from this chunk):** This is a structured GPU crash/replay snapshot payload, not source code. The chunk is dominated by serialized register/memory state for a Freedreno/Adreno A6xx trace used by tests (`crash_prefetch`).
- **Important symbols/configuration:**  
  `regs-name` blocks like `CP_ROQ` (`dwords: 1024`) and `CP_MEMPOOL` (`dwords: 8288`), plus many `shader-blocks` entries (`A6XX_TP*_TMO_DATA`, `A6XX_TP*_SMO_DATA`, `A6XX_SP_INST_DATA`, `A6XX_SP_LB_*`, `A6XX_SP_CB_*`, `A6XX_HLSQ_*`, tags).  
  Each block has `bank` (0/1/2), `size`, and `data: !!ascii85`.
- **Data characteristics:** Large ASCII85 blobs with repeated patterns (`zz...`, `hQ=N\`, repeated tag payloads) indicate packed/encoded binary dumps and likely repeated/zero-like regions.
- **Dependencies:** Requires the Freedreno trace/crash parser and replay path in Mesa tests; content is tightly coupled to A6xx register/memory layout and expected decode rules for ASCII85 payloads.
- **Integration role:** Feeds regression/crash reproduction for `prefetch` behavior by restoring low-level CP/SP/HLSQ/TP state in replay tooling.
- **Risks:**  
  High fragility to manual edits; a single byte/size mismatch can break decode/replay.  
  Architecture-specific semantics are opaque here, so review-by-diff is weak.  
  Duplication across banks and large blobs make corruption hard to detect without validation.
- **Study notes:**  
  Treat this as binary fixture data.  
  Validate by parser/replay, not visual inspection.  
  If changes are needed, focus on block metadata consistency (`dwords`, `size`, bank count) and replay outcome rather than payload readability.

### Chunk 3: `chunk-60d1bd6b4a22-00003-of-00003`

## `sources/graphics/mesa/src/freedreno/tests/traces/crash_prefetch.devcore` (chunk `...00003-of-00003`)

- **Purpose (in this chunk):** Tail of an A6xx devcore-style GPU state snapshot used by the freedreno trace/crash reproduction path. This part is mostly serialized RAM/register state, not human-authored logic.
- **Important symbols/configuration:**
  - HLSQ RAM tags and metadata blocks: `A6XX_HLSQ_*` entries (`*_INST_RAM_TAG`, `*_MISC_RAM_TAG`, `*_CONST_RAM_TAG`, `*_PWR_REST_*`, `*_DATAPATH_META`, `*_FRONTEND_META`, `*_INDIRECT_META`), each split by `bank` with fixed `size` and `ascii85` payload.
  - Register clusters for multiple hardware blocks and stages: `CLUSTER_GRAS`, `CLUSTER_PS`, `CLUSTER_FE`, `CLUSTER_PC_VS`, `CLUSTER_SP_VS`, `CLUSTER_SP_PS`.
  - Dual contexts (`context: 0` and `context: 1`) with mostly mirrored values plus a few deltas.
  - Sentinel/debug-like markers: repeated `0xdeadbeef` at several SP offsets (for example `0x02f600`, `0x02ce00+`).
- **Dependencies:**
  - Requires the freedreno devcore/trace loader that understands this schema (`type/bank/size/data`, cluster+offset register writes).
  - Depends on A6xx register map semantics; raw values are meaningful only when interpreted against corresponding GRAS/PS/SP/FE register definitions.
  - `ascii85` decoding is required before RAM contents can be inspected or replayed.
- **Integration role:**
  - Provides the late-file state needed to restore shader/core pipeline state during crash-prefetch reproduction.
  - The context-paired register dumps suggest replay/compare across two GPU contexts in the same capture.
- **Risks / pitfalls:**
  - High risk of mis-analysis if treating this as source code; it is data.
  - Context 0/1 near-equality can hide critical single-register differences (example: some PS/SP values differ in small fields/hashes).
  - `0xdeadbeef` and long zero runs may be intentional sentinels/uninitialized regions; wrong assumptions can cause false bug conclusions.
  - Chunk ends at `debugbus:` with no visible payload here, so debugbus interpretation is incomplete from this slice alone.
- **Study notes / next checks:**
  - Diff `context:0` vs `context:1` programmatically to isolate true behavioral deltas.
  - Decode and inspect `A6XX_HLSQ_INST_RAM_TAG` banks first; they are likely most relevant to shader/prefetch behavior.
  - Correlate cluster offsets (`0x02a*`, `0x02c*`, `0x02e*`) with A6xx register docs to label PS vs VS/SP control paths.
  - Validate whether repeated `CLUSTER_PS`/`CLUSTER_SP_*` sections represent incremental snapshots or duplicated emit blocks in the format.
