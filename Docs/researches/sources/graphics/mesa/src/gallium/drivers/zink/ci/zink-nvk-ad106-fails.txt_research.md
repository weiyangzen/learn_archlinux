# Research: sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ad106-fails.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ad106-fails.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ad106-fails.txt/chunk-3419af744b26-00001-of-00002_research.md` |
| 2 | 262144-294828 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ad106-fails.txt/chunk-3419af744b26-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3419af744b26-00001-of-00002`

## CHUNK: `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ad106-fails.txt` (part 1/2)

- **Purpose**
  - This file is a CI failure baseline/denylist for Zink on an `nvk` + `ad106` target.
  - It enumerates tests currently expected to `Fail` or `Crash`, likely so CI can classify known breakage separately from new regressions.

- **Observed structure and key “symbols”**
  - Line format is consistent: ``<test-identifier>,<status>``.
  - Status values seen in this chunk: `Fail`, `Crash`.
  - Test namespace prefixes act like logical symbols/categories:
  - `dEQP-GLES31...`
  - `glx@...`
  - `spec@...` (OpenGL/ARB/EXT/EGL-style piglit naming)
  - `api@...`, `program@...`, `custom@...` (large OpenCL-style conformance/runtime coverage)
  - Filename keying: `zink-nvk-ad106` encodes backend/hardware-specific baseline.

- **Major failure clusters in this chunk**
  - **MSAA/sample behavior**: `interpolate_at_sample`, `arb_sample_locations`, `arb_sample_shading`, `ext_framebuffer_multisample`.
  - **Legacy/fixed-function GL paths**: rasterpos/polygon mode/copy pixels/stipple-like tests.
  - **GLX/EGL sync/context paths**: `glx_arb_sync_control`, `egl_chromium_sync_control`, context/termination cases.
  - **External/sync/image interop**: `ext_external_objects` includes at least one `Crash`.
  - **OpenCL breadth failures**: extremely wide failures across API queries, predefined macros, builtins, atomics, vector/scalar arithmetic, memory access (`vload`/`store`), work-item intrinsics (`get_global_id`, `get_local_id`, etc.), call/stack ABI tests. This suggests foundational runtime/compiler gaps, not isolated edge cases.

- **Dependencies and integration role**
  - Depends on CI/test harness logic that reads this file as expected outcomes for this target.
  - Integrates with Mesa Zink CI triage flow: compare actual test output vs this baseline to detect unexpected regressions/improvements.

- **Risks**
  - **Masking risk**: very large expected-fail list can hide real regressions in already-failing areas.
  - **Staleness risk**: fixed tests may remain listed and silently under-report progress.
  - **Stability risk**: explicit `Crash` entries indicate potential driver/runtime robustness issues.
  - **Maintenance risk**: repetitive, high-volume entries are error-prone to update manually.

- **Study notes**
  - Treat this as a **known-issues map**, not root-cause evidence.
  - Prioritize triage by subsystem buckets (MSAA/sample positions, GLX/EGL sync, OpenCL core runtime/ABI).
  - The chunk ends mid-entry (`...vloada_half-float-constant...`), so final parsing/classification requires chunk 2 before any automated counting or diff conclusions.

### Chunk 2: `chunk-3419af744b26-00002-of-00002`

### CHUNK Notes — `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ad106-fails.txt` (bytes 262144–294828)

**Purpose (in this chunk)**  
This section is a flat failure manifest: each line maps a fully-qualified test case name to `Fail`. It appears to encode known CI failures for the `zink+nvk` path on AD106, likely used as an allowlist/baseline for expected failures.

**Important symbols / configuration patterns**  
- Record format: `<test-identifier>,Fail` (CSV-like, no extra metadata in this chunk).
- Dominant test families in this slice:
  - `program@execute@vload@vloada_half-*`
  - `program@execute@vstore@vstore-*`
  - `program@execute@vstore@vstore_half-*`
  - `program@execute@vstore@vstorea_half-*`
- Strong coverage pattern across:
  - Address spaces: `global`, `local`, `private` (and `constant` for some loads).
  - Vector widths: `2/3/4/8/16`.
  - Type families: signed/unsigned integer widths (`char/short/int/long`, `uchar/ushort/uint/ulong`) plus `float/half`.
  - Offset and non-offset variants (`offset` appears broadly).

**Dependencies**  
- Depends on CI/parser logic that consumes this text format and matches exact test names.
- Depends on upstream test naming stability (if test IDs change, this list can silently desync).
- Semantically tied to the compute test suite generating these `program@execute@...` cases.

**Integration role**  
- Acts as a device/driver-specific failure contract for CI triage.
- Prevents known failures from failing the whole pipeline while preserving visibility of unexpected new failures (outside this list).

**Risks / technical concerns**  
- Very broad failure surface in vector memory builtins suggests systemic issues (not isolated edge cases), especially around vectorized load/store and half conversion paths.
- Includes both integer and float, multiple address spaces, and offset variants, hinting at shared lowering/codegen/memory-layout weaknesses.
- Large static fail lists can mask regressions if not regularly pruned/revalidated.
- Exact-string matching makes the file brittle to test renames.

**Study notes**  
- Treat this chunk as evidence of a concentrated failure cluster around vector memory intrinsics and half-related operations.  
- For root-cause analysis, group failures by:
  1. op family (`vload` vs `vstore` vs `vstore_half`/`vstorea_half`),
  2. address space,
  3. scalar type width/sign,
  4. vector width and `offset` usage.  
- Cross-check against driver paths handling:
  - vector memory access lowering,
  - half packing/unpacking/conversion,
  - alignment/stride rules,
  - 64-bit integer vector stores (`long/ulong`) in particular.
