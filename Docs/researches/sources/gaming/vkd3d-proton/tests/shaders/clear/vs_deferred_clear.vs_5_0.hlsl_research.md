# Research: sources/gaming/vkd3d-proton/tests/shaders/clear/vs_deferred_clear.vs_5_0.hlsl

Source group: `group-018360-2dc82d1386bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/vkd3d-proton/tests/shaders/clear/ps_deferred_clear.ps_5_0.hlsl`

**Purpose**
- Test pixel shader for a deferred-clear path that writes to 4 MRTs (`SV_TARGET0..3`) with a deterministic constant color.

**Important symbols / configuration**
- `struct ps_out`: explicit 4 render-target outputs (`rt0`–`rt3`).
- `main()`: no inputs; emits identical `float4(1, 0, 1, 1)` (magenta, full alpha) to all targets.
- Shader model in filename: `ps_5_0` (D3D11-era capability baseline).

**Dependencies**
- Relies on pipeline state having at least 4 bound color attachments compatible with `float4` writes.
- Consumed by test harness expecting exact per-RT values for validation.

**Integration role**
- Serves as the fragment stage paired with a fullscreen-style VS to validate multi-render-target clear/write behavior in vkd3d-proton shader tests.

**Risks / caveats**
- If fewer than 4 RTs are bound, behavior depends on runtime/API rules and test setup correctness.
- Constant output means it does not exercise interpolation, texture sampling, blending math, or per-pixel branching.

**Study notes**
- Good minimal fixture for isolating MRT write correctness.
- Color choice (magenta) is visually distinctive and easy to detect in debug captures.

---

### FILE: `sources/gaming/vkd3d-proton/tests/shaders/clear/vs_deferred_clear.vs_5_0.hlsl`

**Purpose**
- Minimal vertex shader generating clip-space positions procedurally from `SV_VERTEXID`, with configurable depth via constant buffer.

**Important symbols / configuration**
- `cbuffer vs_args : register(b0) { float depth; }`: single test-controlled depth parameter.
- `main(uint vid : SV_VERTEXID) -> SV_POSITION`:
  - `x = float(vid & 2u) * 2 - 1`
  - `y = float(vid & 1u) * 4 - 1`
  - `z = depth`, `w = 1`
- Shader model in filename: `vs_5_0`.

**Dependencies**
- Requires constant buffer `b0` populated with `depth`.
- Depends on draw call topology/vertex count matching the intended fullscreen/covering primitive generation strategy.

**Integration role**
- Supplies geometry coverage for the deferred-clear test without a vertex buffer, pairing with the PS above to stamp deterministic outputs across render targets at a chosen depth.

**Risks / caveats**
- Bit-manipulated `SV_VERTEXID` mapping is topology-sensitive; wrong draw parameters can yield unexpected coverage.
- Single `depth` value only tests uniform depth output, not depth gradients or clipping edge cases.

**Study notes**
- Classic test-shader pattern: no vertex inputs, no resource fetch, deterministic positions.
- Useful for isolating raster/depth behavior from vertex data setup issues.

