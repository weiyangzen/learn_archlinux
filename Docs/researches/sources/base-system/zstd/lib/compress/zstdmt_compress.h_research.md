# Research: sources/base-system/zstd/lib/compress/zstdmt_compress.h

Source group: `group-009590-9f59eff3da81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/lib/compress/zstd_opt.c`

**Purpose**
- Implements Zstd’s binary-tree optimal parsing compressors (`btopt`, `btultra`, `btultra2`) and their dictionary variants.
- Combines match finding + dynamic entropy-cost modeling to choose lower-cost sequence paths per block.

**Important symbols / configuration**
- Cost model constants: `ZSTD_LITFREQ_ADD`, `ZSTD_MAX_PRICE`, `ZSTD_PREDEF_THRESHOLD`, `BITCOST_*`, `WEIGHT()`.
- Stats lifecycle: `ZSTD_rescaleFreqs()`, `ZSTD_setBasePrices()`, `ZSTD_updateStats()`, `ZSTD_scaleStats()`.
- Match pricing: `ZSTD_rawLiteralsCost()`, `ZSTD_litLengthPrice()`, `ZSTD_getMatchPrice()`.
- BT matcher core: `ZSTD_insertBt1()`, `ZSTD_updateTree_internal()`, `ZSTD_insertBtAndGetAllMatches()`.
- Dict mode dispatch: generated `ZSTD_btGetAllMatches_*` and `ZSTD_selectBtGetAllMatches()`.
- LDM integration helper path: `ZSTD_optLdm_*` wrappers insert external long-distance candidates into normal match set.
- Main parser: `ZSTD_compressBlock_opt_generic()` with `optLevel` (`0`/`2`) and `dictMode`.
- Exported block compressors: `ZSTD_compressBlock_btopt*`, `ZSTD_compressBlock_btultra*`, `ZSTD_compressBlock_btultra2()`.

**Dependencies**
- Internal compression core (`zstd_compress_internal.h`), histogram (`hist.h`), declarations (`zstd_opt.h`).
- Heavily depends on FSE/HUF tables, repcode machinery, window/dict state, and sequence store APIs.

**Integration role**
- This is the high-ratio strategy engine used by specific strategies in the broader compressor.
- Supplies both first-pass (ultra2 seeding) and normal per-block compression behavior across no-dict/extDict/dictMatchState modes.

**Risks / edge cases**
- Pointer/index safety is heavily assert-driven; many paths rely on invariants (`ip <= iend-8`, window bounds, dict limits).
- Complex branchy logic around dict/external dict transitions and intentional overflow checks can be regression-prone.
- Cost heuristics trade ratio vs decompression speed; small changes can silently shift performance profiles.
- `btultra2` two-pass path has strict preconditions (first block, no dict/prefix/ldm).

**Study notes**
- Read in layers: (1) cost model, (2) BT insertion/search, (3) dynamic programming path reconstruction.
- Trace one block through `ZSTD_compressBlock_opt_generic()` with logs enabled (`DEBUGLOG`) to understand state transitions.
- Compare `optLevel==0` vs `2` to isolate speed/accuracy behavior.

---

## `sources/base-system/zstd/lib/compress/zstd_opt.h`

**Purpose**
- Public internal header for optimal-parser block compressors and tree update helper.

**Important symbols / configuration**
- Declares `ZSTD_updateTree()` (used during dictionary content loading).
- Declares `ZSTD_compressBlock_btopt*`, `ZSTD_compressBlock_btultra*`, `ZSTD_compressBlock_btultra2()`.
- Compile-time feature gating via `ZSTD_EXCLUDE_*` and function-pointer-style macros (`ZSTD_COMPRESSBLOCK_*` -> symbol or `NULL`).

**Dependencies**
- `zstd_compress_internal.h` types (`ZSTD_MatchState_t`, `SeqStore_t`, rep arrays).

**Integration role**
- Strategy-selection glue: callers can pick function pointers/macros based on enabled build features.

**Risks / edge cases**
- Mismatch between compile-time excludes and strategy dispatch can produce `NULL` function targets if not guarded correctly by caller logic.

**Study notes**
- Cross-check where `ZSTD_COMPRESSBLOCK_*` macros are consumed in strategy tables.

---

## `sources/base-system/zstd/lib/compress/zstd_preSplit.c`

**Purpose**
- Implements heuristic block pre-splitting for full 128 KB blocks using lightweight fingerprint comparisons.

**Important symbols / configuration**
- Fixed assumptions: `blockSize == 128 KB`; workspace aligned and at least `ZSTD_SLIPBLOCK_WORKSPACESIZE`.
- Heuristic constants: `BLOCKSIZE_MIN`, threshold penalty constants, `CHUNKSIZE`, hash params.
- Fingerprint pipeline: `hash2()`, `addEvents_generic()`, `recordFingerprint_generic()`, `fpDistance()`, `compareFingerprints()`.
- Split strategies:
  - Fast border-based: `ZSTD_splitBlock_fromBorders()` -> returns `blockSize`, `64 KB`, `32 KB`, or `96 KB`.
  - Chunk-scan levels: `ZSTD_splitBlock_byChunks()` with sampling/hash presets by level.
- Entrypoint: `ZSTD_splitBlock(level 0..4)` chooses strategy.

**Dependencies**
- Common low-level helpers (`compiler.h`, `mem.h`, `zstd_deps.h`, `zstd_internal.h`), histogram helper `HIST_add`.

**Integration role**
- Provides content-change-aware split position hints before/within compression block handling to improve adaptation.

**Risks / edge cases**
- Strict full-block assumption; misuse on non-128KB inputs violates asserts.
- Heuristic thresholds may be data-distribution sensitive (false splits / missed splits).
- Some helper functions (`flushEvents`, `removeEvents`) are present but not active in current flow.

**Study notes**
- Evaluate split quality by corpus type (homogeneous vs abrupt content shifts).
- The level mapping is non-linear: level 0 uses border heuristic; levels 1-4 use chunk logic with increasingly dense sampling.

---

## `sources/base-system/zstd/lib/compress/zstd_preSplit.h`

**Purpose**
- Declares pre-split API and workspace-size contract.

**Important symbols / configuration**
- `ZSTD_SLIPBLOCK_WORKSPACESIZE 8208`.
- `ZSTD_splitBlock(...)` contract: `level in [0,4]`, aligned workspace, currently only `blockSize == 128 KB`.

**Dependencies**
- `stddef.h` only.

**Integration role**
- Thin interface boundary for pre-split heuristic module.

**Risks / edge cases**
- API appears generic, but implementation currently enforces fixed block size; caller must honor that.

**Study notes**
- Keep header+source contract synchronized if extending to variable block sizes.

---

## `sources/base-system/zstd/lib/compress/zstdmt_compress.c`

**Purpose**
- Core multi-threaded streaming compression engine: job scheduling, worker execution, buffer/CCtx pools, ordered flush, rsyncable splitting, and serial LDM/checksum coordination.

**Important symbols / configuration**
- Pooling subsystems:
  - Buffer pool (`ZSTDMT_bufferPool`, `ZSTDMT_getBuffer/releaseBuffer`, resize/expand).
  - Seq pool wrapper over buffer pool (`RawSeqStore_t` conversion).
  - CCtx pool (`ZSTDMT_CCtxPool`).
- Serial shared state (`SerialState`): ordered job ID progression, LDM state/window, checksum (`XXH64_state_t`).
- Worker job struct: `ZSTDMT_jobDescription`.
- Worker routine: `ZSTDMT_compressionJob()`
  - Gets CCtx/seq/output buffers.
  - Serially generates LDM sequences.
  - Initializes context with dict/prefix semantics.
  - Compresses in chunks (`4*ZSTD_BLOCKSIZE_MAX`), signals partial progress.
- MT context: `ZSTDMT_CCtx_s` with job ring table (`jobIDMask` power-of-2), round buffer, prefix tracking.
- Stream pipeline:
  - `ZSTDMT_initCStream_internal()`: parameter normalization, pools resize, buffer sizing, dict handling, serial reset.
  - `ZSTDMT_compressStream_generic()`: fill input slice, optional rsync sync-point cut, create jobs, flush produced.
  - `ZSTDMT_flushProduced()`: preserves job order, appends frame checksum when needed, releases finished buffers.
- Rsyncable support: rolling hash (`RSYNC_LENGTH`, `RSYNC_MIN_BLOCK_SIZE`), `findSynchronizationPoint()`.
- Progress/introspection: `ZSTDMT_getFrameProgression()`, `ZSTDMT_toFlushNow()`.

**Dependencies**
- Threading/pool primitives (`pool.h`, `threading.h`), allocators, zstd internal compression APIs, LDM (`zstd_ldm.h`), checksum (`XXH64` via internals).

**Integration role**
- Backend for `nbWorkers>0` streaming in zstd; bridges single-thread block compressor APIs into ordered multi-thread frame output.

**Risks / edge cases**
- Concurrency correctness depends on fine-grained mutex/cond discipline across job, serial, and LDM window locks.
- Buffer lifetime overlap hazards addressed by overlap checks; regressions here can become use-after-free/data races.
- Error paths must advance serial state (`ensureFinished`) to avoid deadlock/starvation.
- Complex dict/prefix behavior across non-first jobs; repcode invalidation assumptions are explicit.
- Memory footprint can grow with worker count/job size/window/round buffer sizing.

**Study notes**
- Trace state machine by job lifecycle: prepare -> queued -> running -> partially flushed -> completed -> slot reused.
- Validate lock ordering (`serial.mutex` then `ldmWindowMutex` when both needed) to avoid deadlocks.
- Good target for stress tests: tiny output buffers, rsyncable on/off, LDM enabled, injected allocation failures.

---

## `sources/base-system/zstd/lib/compress/zstdmt_compress.h`

**Purpose**
- Internal header for MT compression context lifecycle and streaming entrypoints.

**Important symbols / configuration**
- Limits: `ZSTDMT_NBWORKERS_MAX`, `ZSTDMT_JOBSIZE_MIN/MAX`, `ZSTDMT_JOBLOG_MAX`.
- Opaque context type: `ZSTDMT_CCtx`.
- APIs: create/free/sizeof, init stream, compress stream generic, flush hint (`toFlushNow`), dynamic cparam update, progression query.

**Dependencies**
- `zstd_deps.h`, `zstd.h` (`ZSTD_inBuffer`, `ZSTD_outBuffer`, params types).

**Integration role**
- Private interface used by `zstd_compress.c`; not intended for direct public consumption.

**Risks / edge cases**
- Availability depends on `ZSTD_MULTITHREAD`; create call returns `NULL` otherwise.
- Header exposes internal contracts; misuse outside intended call flow can break invariants.

**Study notes**
- Follow this header alongside `zstd_compress.c` call sites to map public API (`compress2`/`compressStream2`) onto MT backend paths.

