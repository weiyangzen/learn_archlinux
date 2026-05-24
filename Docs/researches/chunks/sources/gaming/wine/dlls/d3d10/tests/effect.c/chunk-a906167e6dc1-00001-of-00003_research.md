### Chunk Notes: `sources/gaming/wine/dlls/d3d10/tests/effect.c` (bytes `0-262144`, partial file)

**Purpose**
- This chunk is a conformance-heavy Wine test suite for D3D10 Effects (`ID3D10Effect*` APIs), validating metadata reflection, variable/type behavior, pass/shader behavior, and state object application.
- It verifies both success paths and invalid/null-object behavior (`E_FAIL`, `E_INVALIDARG`, `D3DERR_INVALIDCALL`).

**Important symbols and configuration**
- Utility helpers:
  - `create_device()` tries `HARDWARE -> WARP -> REFERENCE`.
  - `create_effect()` / `create_effect_pool()` use `data[6]` as byte size (important for packed DWORD blobs).
  - `effect_get_d3d_buffer_size()` reflects constant buffer byte width.
- Reflection/type tests:
  - `test_effect_constant_buffer_type()`
  - `test_effect_variable_type()`
  - `test_effect_variable_member()`
  - `test_effect_variable_element()`
  - `test_effect_variable_type_class()`
  - `test_effect_constant_buffer_stride()`
  - `test_effect_get_variable_by()`
- Pass/shader/state tests:
  - `test_effect_local_shader()`
  - `test_effect_state_groups()` (starts here; truncated in this chunk)
- Embedded precompiled effect blobs:
  - `fx_test_evtc[]`, `fx_local_shader[]`, `fx_test_state_groups[]`
  - Used to lock expected behavior independent of runtime compiler variability.

**Dependencies**
- Headers: `d3d10.h`, `d3dcompiler.h`, `wine/test.h`, plus `math.h`, `float.h`.
- Relies on COM-style D3D10 interfaces (`ID3D10Effect*`, `ID3D10Device*`, shader/state interfaces).
- Uses Wine test macros (`ok`, `skip`, `todo_wine`) as assertion/reporting framework.

**Integration role**
- Acts as regression safety net for Wine’s D3D10 effect subsystem:
  - Type/class mapping (`D3D10_SVC_*`, `D3D10_SVT_*`)
  - Constant-buffer packing/stride semantics
  - Variable lookup by name/semantic/index
  - Pass state mask and `Apply()` side effects
  - Shader linkage descriptors, inline shader handling, and signature reflection.

**Risks / fragile areas**
- Hardcoded expected offsets/sizes/stride values can be brittle if parser/packing behavior changes.
- Behavior around invalid/null objects is heavily asserted; subtle API compatibility differences can cause widespread failures.
- Uses precompiled blobs: good for determinism, but opaque and hard to debug when failures occur.
- Contains disabled paths and platform caveat comments (e.g., known crash scenario on W7/DX10 for `GetPassByName(valid_technique, NULL)`).
- Includes `todo_wine` for signature system-value behavior, indicating known divergence.

**Study notes**
- Key design pattern: D3D10 “null object” returns for out-of-range queries, then methods return `E_FAIL`.
- Semantic lookup is treated case-insensitively in many checks.
- Constant buffer packing tests (`packoffset`, structs, arrays) are central to correctness.
- `test_effect_local_shader()` is especially useful for understanding pass shader binding forms:
  - No shader set
  - Explicit `NULL`
  - Anonymous inline compiled shader
  - Named shader variable / array element shader index
  - Stream-output declaration reflection.
- This chunk ends mid-`test_effect_state_groups()`; final state-group assertions and cleanup are in later chunks.
