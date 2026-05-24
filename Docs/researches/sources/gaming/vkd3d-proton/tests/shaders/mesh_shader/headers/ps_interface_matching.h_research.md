# Research: sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ps_interface_matching.h

Source group: `group-018373-5d64b5a6d766`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ps_green.h`

**Purpose**
Precompiled DXIL pixel shader fixture (`ps_green`) for mesh-shader test coverage; likely validates a simple fixed-color PS path (name suggests green output).

**Important symbols / configuration**
- `static const BYTE ps_green_code_dxil[]`: raw DXIL container bytes (`DXBC` + `DXIL` chunks).
- `UNUSED_ARRAY_ATTR static const D3D12_SHADER_BYTECODE ps_green_dxil`: bytecode view passed to D3D12 pipeline setup.
- `UNUSED_ARRAY_ATTR` macro: suppresses unused warnings on GCC builds.

**Dependencies**
- `BYTE`, `D3D12_SHADER_BYTECODE` from D3D12 headers/types.
- Consumed by mesh-shader test code that builds PSO/state objects.

**Integration role**
Acts as a deterministic, checked-in shader artifact so tests do not need runtime HLSL compilation.

**Risks**
- Binary-only blob is hard to review/diff.
- If source HLSL changes but header is not regenerated, tests silently validate stale behavior.
- Compiler/version drift can change DXIL semantics without obvious textual signal.

**Study notes**
- Metadata shows `SV_Target` output and no obvious user inputs in signature blocks, consistent with a minimal PS fixture.

---

## `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ps_interface_matching.h`

**Purpose**
Precompiled DXIL pixel shader fixture focused on interface/signature matching between upstream stage outputs and PS inputs.

**Important symbols / configuration**
- `ps_interface_matching_code_dxil[]`, `ps_interface_matching_dxil`.
- Input semantic strings visible in blob metadata: `UV_COORD`, `UV_COLOR`, `UV_PRIMITIVE_DATA`, `UV_VERTEX_ID`.
- Output semantic includes `SV_Target`.

**Dependencies**
- Same D3D12 shader bytecode types/macros pattern as other headers.
- Relies on test harness building compatible producer stage (likely mesh shader) to validate linkage rules.

**Integration role**
Used to validate cross-stage semantic mapping correctness (names, indices, component masks/interpolation expectations).

**Risks**
- Signature expectations are encoded in opaque bytes; mistakes are non-obvious in code review.
- Interface-matching tests are brittle to compiler-generated signature packing differences.

**Study notes**
- This header is richer than `ps_green`: multiple user-defined semantics strongly indicate explicit IO contract testing.

---

## `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/ps_system_values.h`

**Purpose**
Precompiled DXIL pixel shader fixture for system-value handling in PS input interface.

**Important symbols / configuration**
- `ps_system_values_code_dxil[]`, `ps_system_values_dxil`.
- Metadata includes `UV_COLOR` and `SV_PrimitiveID` as PS inputs.
- Output semantic is `SV_Target`.

**Dependencies**
- D3D12 bytecode structures and test pipeline setup code.
- Upstream shader stage must provide matching user/system values.

**Integration role**
Covers correctness of system-value propagation (not just user varyings), especially mesh/primitive-related IDs.

**Risks**
- System-value behavior can be backend-sensitive; failures may be platform/driver specific.
- Opaque blob increases maintenance cost when tracking semantic regressions.

**Study notes**
- Presence of both user varying and `SV_PrimitiveID` suggests tests compare combined interpolation/system-ID behavior.

---

## `sources/gaming/vkd3d-proton/tests/shaders/mesh_shader/headers/vs_dummy.h`

**Purpose**
Minimal precompiled DXIL vertex shader fixture (`vs_dummy`) used where a lightweight VS object is needed by tests.

**Important symbols / configuration**
- `vs_dummy_code_dxil[]`, `vs_dummy_dxil`.
- Output semantic in metadata: `SV_Position`.
- Same `UNUSED_ARRAY_ATTR` handling pattern.

**Dependencies**
- D3D12 shader bytecode API types.
- Referenced by test paths needing a VS stage artifact (or a placeholder for pipeline permutations).

**Integration role**
Provides a stable, minimal VS binary to satisfy pipeline construction scenarios without introducing extra shader logic.

**Risks**
- “Dummy” behavior is implicit; without source HLSL, intended outputs are inferred from metadata/name only.
- Could mask assumptions if reused outside its narrow placeholder purpose.

**Study notes**
- Very small signature footprint (position output only) makes it suitable as a control/placeholder shader in integration tests.

