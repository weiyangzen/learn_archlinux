### CHUNK Notes: `sources/graphics/mesa/src/freedreno/tests/reference/crash_prefetch.log` (chunk `8b61726bc9af-00002-of-00007`)

**Purpose**
- This chunk is a decoded A6xx GPU crash/reference trace for freedreno tests, showing mid-run state snapshots plus debugbus command-stream decode.
- It captures per-cluster register state (`GRAS`, `RB/PS`, `VPC/VFD/PC`, `SP_*`) for two contexts and a long CP packet sequence (IB nesting, draw-state groups, blits, resolves, cache events).

**Important symbols/configuration seen**
- Repeated dual-context dumps (`context: 0` and `context: 1`) with mostly mirrored state.
- Render-target setup is MRT-heavy: active RT0-RT3 with formats including `FMT6_5_6_5_UNORM`, `FMT6_16_16_16_16_UNORM`, `FMT6_16_16_UNORM`, and later `FMT6_16_16_16_16_SNORM`.
- Frequent 2D/resolve path: `CP_BLIT`, `CCU_RESOLVE`, `PC_CCU_FLUSH_*`, `PC_CCU_INVALIDATE_*`, `CACHE_INVALIDATE`, `CP_WAIT_FOR_IDLE`.
- Shader loads via `CP_LOAD_STATE6_GEOM/FRAG`; tiny VS and short FS programs are disassembled inline.
- `SP_PS_INITIAL_TEX_LOAD[*]` uses `TEX_PREFETCH_UNK0` commands (relevant to filename `crash_prefetch`).
- Multiple `deadbeef` values appear in HLSQ/TPL1-related fields (likely sentinels/poison markers).
- Warnings: `64b discontinuity` around `RB_COLOR_FLAG_BUFFER` address pairs indicate malformed/incomplete 64-bit register sequencing in captured stream.

**Dependencies / decoding assumptions**
- Depends on freedreno packet/register decoders and A6xx register database for symbolic field expansion.
- Semantic interpretation relies on CP packet formats (`CP_SET_DRAW_STATE`, `CP_INDIRECT_BUFFER`, `CP_COND_REG_EXEC`, etc.) and stage-specific blocks (`HLSQ`, `SP`, `VPC`, `RB`, `GRAS`).

**Integration role in repo/tests**
- Acts as a golden/reference artifact for regression testing decoder output and crash-analysis tooling.
- Useful for verifying that command-stream parsing and register pretty-printing remain stable across code changes.

**Risks / red flags in this chunk**
- Many clearly invalid-looking values (huge viewport/scissor numbers, odd VFD buffer addresses/strides, `d0d0d0d0` constants) suggest poisoned/uninitialized/corrupted state.
- Partial-chunk view means causality is incomplete; this is state-heavy evidence, not definitive root cause by itself.
- Repeated near-duplicate context blocks can hide subtle deltas unless diffed mechanically.

**Study notes**
- Focus follow-up on prefetch path: `SP_PS_INITIAL_TEX_LOAD*`, FS `CP_LOAD_STATE6_FRAG`, and the transition into repeated `CP_BLIT` passes.
- Track address lineage for MRT/flag buffers (`0x100095000`, `0x10009c000`, `0x1000af000`, `0x1000b6000`, `0x1000bf000`) across resolve/store/clear operations.
- Compare context 0 vs 1 at the first non-identical viewport/scissor and bindless descriptor entries to isolate corruption onset.
