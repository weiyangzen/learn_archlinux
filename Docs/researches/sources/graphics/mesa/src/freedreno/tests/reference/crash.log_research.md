# Research: sources/graphics/mesa/src/freedreno/tests/reference/crash.log

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/freedreno/tests/reference/crash.log`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/crash.log/chunk-a2dd8bd1e3f1-00001-of-00002_research.md` |
| 2 | 262144-377167 | `Docs/researches/chunks/sources/graphics/mesa/src/freedreno/tests/reference/crash.log/chunk-a2dd8bd1e3f1-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a2dd8bd1e3f1-00001-of-00002`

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

### Chunk 2: `chunk-a2dd8bd1e3f1-00002-of-00002`

### CHUNK Notes: `sources/graphics/mesa/src/freedreno/tests/reference/crash.log` (chunk `...00002-of-00002`)

**Purpose**
- Captures a late-stage Adreno A6xx GPU crash snapshot for freedreno reference testing.
- This chunk is mostly register-state dumps (multiple hardware clusters, contexts 0/1) plus decoded ringbuffer/IB command stream near the fault.
- It appears intended for post-mortem correlation between pipeline state and CP parser failure (`bad type! deadd00d`, `ESTIMATED CRASH LOCATION!`).

**Important symbols / configuration observed**
- `GRAS_*`, `RB_*`, `VPC_*`, `PC_*`, `VFD_*`, `SP_*`, `TPL1_*`, `HLSQ_*` dominate; this is full graphics pipeline state coverage.
- `context: 0` and `context: 1` dumps are nearly identical, useful for checking context-switch corruption vs deterministic bad state.
- Many blocks are zeroed or disabled-like:
  - `MSAA_ONE`, many `*_BASE: 0`, `*_PITCH: 0`, `SP_*_INSTR_SIZE: 0`, `RB_DEPTH_FORMAT = DEPTH6_NONE`.
- Repeated sentinel/debug patterns:
  - `deadbeef` in several regs (`HLSQ_2D_EVENT_CMD`, `0xb380..0xb382`).
  - CP parser later reports `bad type! deadd00d`.
- Suspicious geometry/front-end inputs:
  - `VFD_VERTEX_BUFFER[*]` bases/sizes/strides look highly irregular/implausible for real draws.
  - `VFD_FETCH_INSTR[*]`/`STEP_RATE` also appear noisy.
- Explicit command decode at end:
  - `CP_REG_TO_MEM`, `CP_EVENT_WRITE` (invalidate + flush), `CP_INDIRECT_BUFFER`.
  - IB at `0x100000000` mostly `CP_NOP`; fault marker appears mid-IB.

**Dependencies / related subsystems**
- Depends on A6xx register decode tables and packet decoder logic in freedreno tooling.
- Tied to command processor packet definitions (`CP_*`) and cluster-specific register maps (`RB`, `SP`, `VFD`, `VPC`, `GRAS`, `TPL1`, `HLSQ`).
- Debugbus section lists sampled blocks (`A6XX_DBGBUS_*`), indicating cross-block diagnostics were collected.

**Integration role in test/research flow**
- Serves as a golden/reference crash artifact under `tests/reference`.
- Used to validate decoder stability and expected crash-signature parsing in regression tests.
- Provides a canonical “known bad stream” for comparing future parser or kernel-driver behavior.

**Risks / caveats**
- Highly noisy/random-looking register values can mislead root-cause analysis if treated as valid runtime configuration.
- `deadbeef`/`deadd00d` suggest poisoning/sentinel data; may indicate deliberate fault injection or memory corruption, not normal workload state.
- Duplicate context dumps may hide temporal ordering; this chunk alone cannot prove which write triggered the crash.
- Missing earlier file portion limits interpretation of setup history and test harness intent.

**Study notes**
- Focus first on end-of-chunk CP sequence and IB contents; that is the strongest crash-local signal.
- Compare `context 0/1` diffs mechanically; in this chunk they look effectively mirrored.
- Track the reported `ESTIMATED CRASH LOCATION` against packet boundaries and expected IB size (`IB_SIZE = 0xc`) for parser consistency checks.
- Treat zeroed shader/output/depth state plus noisy VFD bindings as a potential “invalid pipeline state” testcase rather than a real app capture.
