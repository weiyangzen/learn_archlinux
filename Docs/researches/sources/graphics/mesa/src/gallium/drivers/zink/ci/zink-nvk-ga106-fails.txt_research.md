# Research: sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ga106-fails.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ga106-fails.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ga106-fails.txt/chunk-a3213e24bd75-00001-of-00002_research.md` |
| 2 | 262144-295114 | `Docs/researches/chunks/sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ga106-fails.txt/chunk-a3213e24bd75-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a3213e24bd75-00001-of-00002`

## Chunk Notes: `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ga106-fails.txt` (chunk 1/2)

- **Purpose:** Hardware/driver-specific failure baseline for Zink CI on NVK + GA106 (Ampere). It enumerates tests currently expected to fail or crash so CI can classify known breakage.
- **Format/Symbols:** Plain line-based CSV-ish entries: `<test-id>,<status>`. Observed statuses are `Fail` and `Crash`. Test IDs are hierarchical (`suite@group@case`), spanning `dEQP-GLES31`, `glx@...`, `spec@...` (Piglit-style), `egl...`, and large OpenCL sections (`api@...`, `program@execute@...`).
- **Important configuration signals in IDs:**
  - API/version gates: `spec@!opengl 1.x`, `opengl 2.1/3.0`, extension namespaces (`arb_*`, `ext_*`, `khr_*`).
  - Multisample stress matrix: many `sample_n`, `MSAA {1,2,4,8}`, interpolation/centroid/shading variants.
  - Severity markers: explicit `Crash` entries (e.g., depth/stencil samples, SSBO size, external object paths) indicate stability issues, not just correctness mismatches.
  - OpenCL coverage is extremely broad: builtins, atomics, address spaces, vector loads/stores, work-item builtins, scalar/vector math/comparison/bitwise behavior.
- **Dependencies:** Consumed by CI test runners/report tooling that understand this naming/status convention and map against external suites (dEQP, Piglit/GL, EGL, OpenCL tests).
- **Integration role:** Acts as an expected-fail allowlist to keep pipelines actionable while tracking unresolved functionality gaps on this GPU/driver combo.
- **Risks:**
  - Very large baseline can hide regressions if stale.
  - Presence of many `Crash` entries suggests potential runtime instability and triage priority.
  - Broad clustered failures (MSAA/sample interpolation; OpenCL execution semantics) imply subsystem-level issues rather than isolated tests.
  - This chunk ends mid-record (`...vload_half-float-private...`), so conclusions are partial until chunk 2 is reviewed.
- **Study notes:**
  - Triage by cluster first: `MSAA/sample locations/shading`, legacy fixed-function GL paths, GLX/EGL sync paths, then OpenCL runtime/compiler correctness.
  - Separate **crash** vs **fail** dashboards; crashes should gate earlier.
  - For OpenCL, start with foundational builtins (`get_global_id`, memory/address spaces, scalar ops) since higher-level failures likely cascade from these.

### Chunk 2: `chunk-a3213e24bd75-00002-of-00002`

### CHUNK Notes — `sources/graphics/mesa/src/gallium/drivers/zink/ci/zink-nvk-ga106-fails.txt` (chunk-a3213e24bd75-00002-of-00002)

- **Purpose**
  - This chunk is a failure-list segment for CI on `zink` + `nvk` (GA106), recording test cases that currently fail.
  - Entries are machine-readable tuples like: `<test-id>,Fail`.

- **Important symbols / configuration patterns**
  - Test ID namespace pattern: `program@execute@<op-group>@<case-id>@<human label>,Fail`.
  - Dominant op groups in this chunk:
    - `vload` / `vloada_half` / `vload_half`
    - `vstore` / `vstore_half` / `vstorea_half`
  - Address spaces covered: `constant`, `global`, `local`, `private`.
  - Data types covered broadly: `char/uchar`, `short/ushort`, `int/uint`, `long/ulong`, `half`, `float`.
  - Vector widths repeatedly affected: scalar (some cases), `2`, `3`, `4`, `8`, `16`.
  - Variants include both base and `offset` forms, suggesting pointer/indexing-path failures are tracked separately.

- **Dependencies and context visible from chunk**
  - Depends on upstream test naming conventions (likely OpenCL/vector builtin conformance-style cases).
  - Depends on CI tooling that consumes this text list as known-fail expectations for this GPU/driver stack.
  - No executable logic is present here; this is data/configuration for test result handling.

- **Integration role**
  - Acts as a suppression/expectation artifact so CI can distinguish known regressions from new failures on GA106.
  - The breadth of entries suggests this file gates many vector memory builtins across multiple address spaces and type families.

- **Risks**
  - High masking risk: broad wildcard-like coverage by enumeration can hide newly introduced regressions in already-listed categories.
  - Maintenance risk: large manual lists are error-prone (duplicates/stale entries/hard-to-spot removals).
  - Signal quality risk: if underlying fixes land but list is not pruned, CI may underreport real progress.

- **Study notes**
  - Group failures by `(operation, address space, type, vector width, offset)` to find minimal failing dimensions.
  - Prioritize root-cause analysis around shared lowering paths for vector load/store and half conversions (`*_half`, `*a_half`).
  - Track whether failures are symmetric (`global/local/private`) or space-specific to isolate memory model vs type-conversion issues.
