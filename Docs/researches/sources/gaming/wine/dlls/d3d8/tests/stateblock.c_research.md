# Research: sources/gaming/wine/dlls/d3d8/tests/stateblock.c

Source group: `group-018615-62a1ac258686`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3d8/tests/Makefile.in`

**Purpose**
- Declares the D3D8 test module build inputs for Wine’s test harness.

**Important symbols / configuration**
- `TESTDLL = d3d8.dll`: associates these tests with the D3D8 DLL test target.
- `IMPORTS = d3d8 user32 gdi32`: links test binary against Direct3D 8 and Win32 windowing/graphics libs needed for device/window setup.
- `SOURCES = device.c stateblock.c visual.c`: test coverage is split across device behavior, state block/state management, and visual checks.

**Dependencies**
- Wine test infrastructure (implicit via test build system).
- Runtime availability of D3D8 interfaces and basic windowing APIs.

**Integration role**
- Build-system entry point that ensures `stateblock.c` participates in automated regression runs for D3D8 behavior.

**Risks**
- If source list or imports drift from actual test code needs, build/link failures or silently missing coverage can occur.

**Study notes**
- Use this file to quickly map which source files define the D3D8 test surface and what external DLLs the tests assume.

---

## `sources/gaming/wine/dlls/d3d8/tests/stateblock.c`

**Purpose**
- Implements a reusable state-testing framework for Direct3D8 device state and state-block semantics.
- Verifies read/write/default behavior, state-block capture/apply behavior, and vertex-vs-pixel partitioning across many state categories.

**Important symbols / configuration**
- Core harness:
- `struct state_test`: per-state-family test contract (`init`, `apply_data`, `check_data`, optional `cleanup`, plus expected datasets).
- `struct event` + `enum stateblock_data`: event-machine describing staged operations and expected snapshots.
- `execute_test_chain()` and `execute_test_chain_all()`: orchestrate scenario sequences and global reset to defaults.
- State-block event ops:
- `begin_stateblock`, `end_stateblock`, `create_stateblock_all/vertex/pixel`, `capture_stateblock`, `apply_stateblock`, `delete_stateblock`.
- Render-target interruption scenarios:
- `switch_render_target` / `revert_render_target` validate behavior across swapchain/backbuffer target changes.
- State families covered:
- Shader constants (`Set/GetVertexShaderConstant`, `Set/GetPixelShaderConstant`).
- Lights (`SetLight`, `LightEnable`, `GetLight`, `GetLightEnable`) including initial invalid-call expectation.
- Transforms (`Set/GetTransform`) including view/projection/texture/world matrices and high world index (`WORLDMATRIX(255)`).
- Render states (`Set/GetRenderState`) with explicit default/test tables and split into vertex/pixel ownership lists.
- Bound resources: VS/PS handles, index buffer, stream sources, textures; includes creation of shader bytecode and buffers/textures.
- Runtime capability-driven config:
- `texture_stages = caps.MaxTextureBlendStages`.
- Conditional queuing based on shader version support.
- Resource test sizes from `caps.MaxStreams` and `caps.MaxTextureBlendStages`.

**Dependencies**
- Direct3D8 COM interfaces and enums (`d3d8.h`).
- Wine test macros (`ok`, `trace`, `skip`) from `wine/test.h`.
- Win32 window creation for device initialization (`CreateWindowA`, `DestroyWindow`).

**Integration role**
- Acts as a conformance/regression suite for Wine’s D3D8 implementation, especially around state persistence and state-block fidelity.
- Exercises both API return codes and concrete value round-trips, helping detect subtle behavior mismatches with native D3D8.

**Risks**
- Capability-dependent paths may vary by GPU/driver/backend, creating flaky expectations if defaults differ.
- Some render states are intentionally excluded/commented as driver-dependent or not stateblock-recorded; coverage is selective.
- Potential fragility around large capability-derived counts (`MaxStreams`, `MaxTextureBlendStages`) because loops allocate and iterate directly.
- Pointer/COM lifetime checks are strict; backend reference-count quirks can surface as failures.
- Minor correctness smell: stream-source release path uses `IDirect3DIndexBuffer8_Release` cast on vertex-buffer pointers; COM layout usually tolerates this but it is type-unsafe.

**Study notes**
- The event-machine pattern is the key architecture: each scenario is just a short `event[]` script plus per-test expected datasets.
- `initial_data` vs `default_data` distinction is crucial for states where first read differs until a write side-effect occurs (lights case).
- Vertex/pixel split expectations are encoded explicitly per state family; this is where D3D8 behavior contracts are most visible.
- `test_state_management()` is the top-level integration map: device setup, caps probing, test queue construction, then unified execution.

