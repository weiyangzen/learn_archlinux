# Research: sources/gaming/wine/dlls/d3d9/tests/stateblock.c

Source group: `group-018620-0bd83d99aa96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/d3d9/tests/stateblock.c`

**Purpose**
- End-to-end conformance/regression test for D3D9 state management and `IDirect3DStateBlock9` behavior in Wine.
- Verifies plain set/get, stateblock begin/end/apply/capture flows, and differences between `D3DSBT_ALL`, `D3DSBT_VERTEXSTATE`, and `D3DSBT_PIXELSTATE`.

**Important symbols / configuration**
- `struct state_test`: generic test contract (`init`, `apply_data`, `check_data`, `cleanup`) plus expected datasets (`default`, `initial`, `test_*`).
- Event machine:
  - `struct event`, `enum stateblock_data`, `execute_test_chain()`, `execute_test_chain_all()`.
  - Chains model state transitions and assertions per stage.
- Quirk flags:
  - `SB_QUIRK_RECORDED_VDECL_CAPTURE`
  - `SB_QUIRK_STREAM_OFFSET_NOT_UPDATED`
- Major test families:
  - Shader constants (`shader_constant_*`)
  - Lights (`light_*`)
  - Transforms (`transform_*`)
  - Render states (`render_state_*`, large canonical state list + default/test vectors)
  - Resource bindings (`resource_*`: decl/shaders/IB/VBs/stream offsets/textures)
- Runtime capability shaping:
  - `caps.VertexShaderVersion`, `caps.PixelShaderVersion`
  - `caps.MaxTextureBlendStages` (`texture_stages`)
  - `caps.MaxStreams`, `caps.MaxPointSize`

**Dependencies**
- D3D9 COM API (`d3d9.h`) and Win32 window/device creation.
- Wine test harness (`wine/test.h`) for `ok()/trace()/skip()`.
- Heavy reliance on exact D3D9 semantics for Get/Set/Capture/Apply behavior.

**Integration role**
- Acts as a behavior oracle for Wine’s d3d9 implementation across state categories.
- Encodes Windows-observed quirks and expected partitioning of vertex vs pixel stateblock restore behavior.
- Supports regression detection when changing stateblock/resource/state handling code.

**Risks / edge cases**
- Hardware/driver sensitivity is partially handled but still present (some driver-dependent states are excluded with `#if 0`).
- Exact `memcmp` on float/matrix payloads assumes bit-exact roundtrip.
- Uses `texture_stages - 1`; relies on caps guaranteeing non-zero texture stages.
- Suspicious COM release call in `resource_check_data()` for stream sources:
  - casts vertex buffer pointer then calls `IDirect3DIndexBuffer9_Release(...)`; works only because COM `Release` vtable slot is shared, but it is type-incorrect and fragile.
- Long, manually aligned render-state tables are maintenance-heavy; index drift would silently invalidate expectations.

**Study notes**
- Read this file as: framework first (`state_test` + event chains), then each state family implementation.
- The most valuable logic is in chain definitions in `execute_test_chain_all()`; they describe intended lifecycle semantics.
- Render-state init functions (`render_state_default_data_init`, `render_state_test_data_init`) are key reference maps for expected defaults vs mutated values.
- Resource tests are the best place to understand stateblock capture/apply coverage of bound objects and stream metadata.

---

## `sources/gaming/wine/dlls/d3d9/tests/utils.h`

**Purpose**
- Small shared test utility to wait for completion of asynchronous D3D9 queries.

**Important symbols / configuration**
- `wait_query(a)` macro wraps `wait_query_(__FILE__, __LINE__, a)` for precise failure location.
- `wait_query_()` polling loop:
  - Up to 500 iterations
  - `IDirect3DQuery9_GetData(..., D3DGETDATA_FLUSH)`
  - `Sleep(10)` between polls
  - Total timeout budget ~5 seconds

**Dependencies**
- `wine/test.h` (`ok_()` diagnostics).
- D3D9 query interface (`IDirect3DQuery9`).

**Integration role**
- Synchronization helper used by D3D9 tests to make async GPU/query results deterministic before assertions.

**Risks / edge cases**
- No null-pointer guard for `query`.
- Fixed timeout may be too short on heavily loaded/slow environments, causing flaky failures.
- Flush polling can perturb timing/perf characteristics (acceptable in tests, not production code).

**Study notes**
- Keep this helper in mind when diagnosing sporadic query-related failures: failures are often timeout/environment issues, not direct logic breakage.

