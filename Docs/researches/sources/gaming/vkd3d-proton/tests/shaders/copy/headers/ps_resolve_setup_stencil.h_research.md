# Research: sources/gaming/vkd3d-proton/tests/shaders/copy/headers/ps_resolve_setup_stencil.h

Source group: `group-018365-0be33476ee15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/copy/headers/ps_copy_sample_float.h`

- **Purpose**: Embedded DXBC pixel shader bytecode for a copy path that samples from a texture and outputs **float** data.
- **Important symbols/config**
  - `ps_copy_sample_float_code_dxbc[]`: raw shader blob (`DWORD` words).
  - `ps_copy_sample_float_dxbc`: `D3D12_SHADER_BYTECODE` wrapper used by test code.
  - `UNUSED_ARRAY_ATTR`: GCC-only `__attribute__((unused))` to avoid warnings in translation units that include but do not consume this shader.
- **Dependencies**
  - Requires `DWORD` and `D3D12_SHADER_BYTECODE` types (D3D12 headers / test harness includes).
  - Consumed by copy-test plumbing that binds precompiled shaders.
- **Integration role**
  - Acts as a static shader asset; no runtime compilation path needed in tests.
  - Likely paired with typed variants (`uint`, etc.) to validate format-specific copy behavior.
- **Risks**
  - Opaque binary makes review/debug difficult.
  - Easy to desync from source HLSL if regeneration workflow is not enforced.
  - Type mismatch at bind-time (resource/view format vs shader expectation) can produce subtle failures.
- **Study notes**
  - Signature chunks (`ISGN`/`OSGN`) indicate standard pixel shader IO (SV semantics present).
  - Best validated by locating the original HLSL generator or shader build script in the test tree.

---

### `sources/gaming/vkd3d-proton/tests/shaders/copy/headers/ps_copy_sample_uint.h`

- **Purpose**: Embedded DXBC pixel shader bytecode for copy sampling path with **unsigned integer** output semantics.
- **Important symbols/config**
  - `ps_copy_sample_uint_code_dxbc[]`
  - `ps_copy_sample_uint_dxbc`
  - Same `UNUSED_ARRAY_ATTR` portability pattern as other headers.
- **Dependencies**
  - Same D3D12/test harness type dependencies as float variant.
  - Relies on test code selecting this variant when integer formats are under test.
- **Integration role**
  - Complements float shader to cover typed copy paths in the copy test suite.
- **Risks**
  - Wrong variant selection (float vs uint) can invalidate expected results.
  - Precompiled blob portability is tied to DXBC consumer behavior in vkd3d-proton.
- **Study notes**
  - File structure mirrors `ps_copy_sample_float.h`, suggesting automated generation and a variant matrix.

---

### `sources/gaming/vkd3d-proton/tests/shaders/copy/headers/ps_resolve_setup_rt.h`

- **Purpose**: Embedded DXBC pixel shader for a more complex **resolve setup** path, likely writing multiple render-target outputs and/or auxiliary resolve metadata.
- **Important symbols/config**
  - `ps_resolve_setup_rt_code_dxbc[]` (largest blob in this group).
  - `ps_resolve_setup_rt_dxbc`.
  - `ISGN` appears to include `SV_Position` plus `SV_SampleIndex`; `OSGN` includes multiple outputs (consistent with “rt” naming).
- **Dependencies**
  - D3D12 shader bytecode types.
  - Test pass expecting specific RT layout and semantics.
- **Integration role**
  - Prepares per-sample/per-pixel values for resolve tests where simple one-channel setup is insufficient.
  - Likely used before resolve/copy verification passes.
- **Risks**
  - Multi-output contract is brittle: RT slot/order/type mismatches break correctness.
  - Sample-index-dependent logic is sensitive to MSAA configuration.
- **Study notes**
  - Presence of several output signatures and longer instruction stream suggests arithmetic/packing beyond pass-through setup.
  - Useful next step is cross-checking pass setup code that binds RTV formats/count.

---

### `sources/gaming/vkd3d-proton/tests/shaders/copy/headers/ps_resolve_setup_simple.h`

- **Purpose**: Embedded DXBC pixel shader for a **simple resolve setup** path.
- **Important symbols/config**
  - `ps_resolve_setup_simple_code_dxbc[]`
  - `ps_resolve_setup_simple_dxbc`
  - Input signature includes `SV_SampleIndex`; output is single target (`SV_Target`).
- **Dependencies**
  - Same D3D12/test harness dependencies.
  - Used where resolve setup only needs straightforward sample-derived output.
- **Integration role**
  - Baseline setup shader for resolve tests; likely contrasted with `rt` and `stencil` specialized paths.
- **Risks**
  - Assumes specific sample index semantics; can misbehave if test sample count/state differs.
  - Binary-only artifact reduces maintainability.
- **Study notes**
  - Smaller instruction stream indicates compact logic (likely transform/sample-index encode and write).

---

### `sources/gaming/vkd3d-proton/tests/shaders/copy/headers/ps_resolve_setup_stencil.h`

- **Purpose**: Embedded DXBC pixel shader for **stencil-focused resolve setup**.
- **Important symbols/config**
  - `ps_resolve_setup_stencil_code_dxbc[]`
  - `ps_resolve_setup_stencil_dxbc`
  - Output signature includes `SV_Coverage` (visible in `OSGN` text), matching stencil/coverage-oriented setup.
- **Dependencies**
  - D3D12 bytecode types and pipeline state that enables relevant coverage/stencil behavior.
- **Integration role**
  - Specialized setup stage for tests validating stencil/coverage interactions in resolve/copy flows.
- **Risks**
  - Coverage/stencil semantics are API/hardware sensitive; regressions may appear backend-specific.
  - Very compact shader may encode assumptions not obvious without original HLSL.
- **Study notes**
  - Minimal blob size and no declared inputs suggest fixed-function-adjacent setup behavior rather than data-dependent shading.
  - Pair analysis with stencil resolve test expectations to confirm intended coverage values.

