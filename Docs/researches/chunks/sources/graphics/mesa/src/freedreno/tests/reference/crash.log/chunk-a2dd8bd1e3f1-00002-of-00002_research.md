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
