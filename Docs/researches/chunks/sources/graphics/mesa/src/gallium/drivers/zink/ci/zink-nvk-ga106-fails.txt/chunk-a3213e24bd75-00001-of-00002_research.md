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
