# Research: sources/graphics/mesa/src/freedreno/tests/traces/crash.devcore

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/freedreno/tests/traces/crash.devcore`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/traces/crash.devcore/chunk-6080575b5eb9-00001-of-00002_research.md` |
| 2 | 262144-510704 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/traces/crash.devcore/chunk-6080575b5eb9-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6080575b5eb9-00001-of-00002`

## `sources/graphics/mesa/src/freedreno/tests/traces/crash.devcore` (CHUNK `chunk-6080575b5eb9-00001-of-00002`, bytes `0-262144`)
- **Purpose:** Serialized GPU crash snapshot (`devcore`) for Freedreno trace/crash testing. It captures enough state to reproduce or analyze a fault path without live hardware interaction.
- **Format/signals in this chunk:** YAML-like structure with scalar metadata plus large `ascii85` blobs for binary payloads.
- **Top-level metadata:** `kernel: 5.8.0-rc1-c630+`, `module: msm`, `comm: crashit`, `cmdline: ./crashit IB1 4 5`, `revision: 630 (6.3.0.2)`, `rbbm-status: 0x00000000`.
- **Important state groups:** `ringbuffer` (IOVA, fences, `rptr/wptr`, command data), `bos` (buffer objects + contents), `registers` (large MMIO snapshot), `registers-gmu` (GMU block), `indexed-registers` (`CP_SEQ_STAT`, `CP_DRAW_STATE`, `CP_UCODE_DBG_DATA`, `CP_ROQ`, `CP_MEMPOOL`), and `shader-blocks` (`A6XX_*` banks including TP TMO/SMO/MIPMAP and SP instruction data).
- **Hardware/driver cues:** Repeated `A6XX_*` block names and CP/GMU register regions indicate Adreno 6xx + MSM DRM/Freedreno tooling context.
- **Dependencies implied:** Consumers must decode `ascii85`, understand register maps/indexed-register layouts, and map IOVAs/BOs consistently with Freedreno crash-replay/parsing utilities.
- **Integration role in repo:** Acts as a trace fixture under `freedreno/tests/traces`, likely used by replay/regression/crash-analysis tests to validate parser behavior and GPU-state handling.
- **Notable diagnostic markers in data:** Presence of sentinel-like values (`deadbeef`, `babeface`) and extensive zeroed regions; useful for detecting uninitialized/poisoned or intentionally marked paths during analysis.
- **Risks/limitations:** Highly device/kernel-specific snapshot; replay portability may be limited. Large embedded blobs make diffs noisy and manual review hard. This is only chunk 1/2, so conclusions about file completeness or terminal state are incomplete.
- **Study notes:** For targeted debugging, prioritize `ringbuffer` pointers/data, BO mappings, and CP/GMU register subsets first; defer huge microcode/mempool blobs until needed for exact fault reconstruction.

### Chunk 2: `chunk-6080575b5eb9-00002-of-00002`

## `sources/graphics/mesa/src/freedreno/tests/traces/crash.devcore` (chunk `262144-510704`)
### Purpose
This chunk is a structured GPU crash-state payload (A6xx/freedreno) rather than normal source code. It captures memory banks, tagged RAM snapshots, register clusters, and debug bus block metadata used for offline replay/diagnostics in Mesa freedreno trace tests.

### Important symbols / configuration seen
- Repeated RAM sections keyed by `type:` with A6xx block names, e.g.:
  - `A6XX_SP_*` (`LB_*`, `CB_BINDLESS_DATA`, `CB_LEGACY_DATA`, `UAV_DATA`, `INST_TAG`, `STATE_DATA`)
  - `A6XX_HLSQ_*` (`CHUNK_CVS_RAM`, `CHUNK_CPS_RAM`, `*_TAG`, `*_MISC_RAM`, `INST_RAM`, `GFX_*_CONST_RAM`, power/meta blocks)
- Per-section banking (`bank: 0/1/2`) with explicit `size` and large `!!ascii85` payloads.
- Register snapshots grouped by `clusters` and `context` (mostly contexts `0` and `1`), including:
  - `CLUSTER_GRAS`, `CLUSTER_PS`, `CLUSTER_FE`, `CLUSTER_PC_VS`, `CLUSTER_SP_VS`, `CLUSTER_SP_PS`
  - `{ offset, value }` pairs, with many zeros and some significant non-zero state.
- Sentinel/debug-like constants:
  - Multiple `0xdeadbeef` values in SP-related regions.
  - Large zeroed ranges and repeated context mirroring.
- `debugbus` inventory listing many `A6XX_DBGBUS_*` blocks with fixed `count: 512` (and `VBIF` with `170`).

### Dependencies
- Depends on freedreno/Mesa tooling that can parse this custom trace/devcore format, decode `ascii85`, and map A6xx register offsets to semantic fields.
- Requires A6xx hardware knowledge (register maps, block meanings) for interpretation beyond raw state capture.

### Integration role
This file chunk appears to be test input/state artifact for crash reproduction workflows in `freedreno/tests/traces`. It likely feeds parser/replay/debug paths (not runtime rendering code), enabling deterministic regression checking for driver crash handling.

### Risks / caveats
- High opacity: most payload is encoded binary (`ascii85`), so manual review is limited without decoder tooling.
- Chunk-local analysis risk: this is only part of the file; earlier metadata/instructions may define interpretation details.
- Potential parser fragility: very large repeated encoded blocks and repeated section names can expose size/perf or dedup assumptions.
- Misread risk from context duplication: many context 0/1 blocks are identical, so real deltas can be easy to miss.

### Study notes
- First step: decode and diff bank payloads per `type` (especially `SP/HLSQ` blocks) to find non-default regions.
- Compare `context: 0` vs `context: 1` offsets to isolate meaningful divergence.
- Prioritize non-zero cluster values and sentinel regions (`deadbeef`) when tracing crash origin.
- Cross-reference `A6XX_DBGBUS_*` block list with the collector path to confirm expected capture coverage and any missing blocks.
