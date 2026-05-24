## `sources/gaming/wine/dlls/d2d1/tests/d2d1.c` (CHUNK `a1478bcf547f-00003-of-00004`)

### Purpose
This chunk is a dense conformance suite for Wine’s Direct2D implementation, focused on:
- math/color helper APIs (`D2D1SinCos`, `D2D1ConvertColorSpace`, etc.),
- geometry behavior (bounds, stroke hit-testing, area computation, transformed/path geometry),
- factory/render-target capability checks (`IsSupported`, threading, device association),
- built-in and custom effect systems (registration, properties, shader loading, transform graphs, vertex buffers),
- bitmap creation/mapping semantics and DXGI/WIC interop.

### Important symbols and configuration
- Test entrypoints: many `test_*()` functions, almost all gated by `init_test_context(&ctx, d3d11)`.
- Capability gates:
  - function-pointer checks (e.g. `pD2D1ConvertColorSpace`, `pD2D1CreateDevice`),
  - interface version checks (`factory1/factory2/factory3`).
- Custom effect plumbing:
  - `effect_impl_*` COM vtable methods for `ID2D1EffectImpl` / `ID2D1DrawTransform`,
  - `effect_impl_create`, `custom_effect_impl_create`, `create_custom_shader_effect`,
  - XML descriptors (`effect_xml_*`, `effect_variable_input_count`) and `D2D1_PROPERTY_BINDING`.
- Validation helpers reused heavily:
  - `check_system_properties()`, `check_enum_property()`,
  - `compare_*` helpers (`compare_rect`, `compare_colour`, `compare_float`),
  - `check_zero_buffer()` for output-buffer zeroing behavior on invalid calls.
- Known gaps tracked with `todo_wine` annotations in multiple tests.

### Dependencies
- Direct2D COM interfaces across versions: `ID2D1Factory(1/2/3)`, `ID2D1DeviceContext(1)`, `ID2D1Effect*`, `ID2D1TransformGraph`, geometry/bitmap/render-target interfaces.
- Direct3D/DXGI for shader and surface interaction:
  - `D3DCompile`, `ID3D10Blob`,
  - `ID3D11Texture2D`, `IDXGISurface`, `IDXGIDevice`.
- WIC and DWrite paths:
  - `IWICImagingFactory` / WIC bitmap render target format tests,
  - `IDWriteFactory` / `IDWriteTextFormat` in no-target draw-state tests.
- Win32 threading/window primitives: `CreateThread`, `WaitForSingleObject`, HWND creation/destruction.

### Integration role
This chunk acts as behavioral contract coverage for Wine’s `d2d1`:
- verifies API argument validation and HRESULT fidelity,
- verifies default property values and metadata reflection for built-in effects,
- verifies custom effect lifecycle/registration and shader-resource scoping rules,
- verifies CPU-readable bitmap rules and render-target compatibility logic,
- verifies geometry math/hit-testing correctness under transforms/tolerances.

It is central for regression detection across renderer backend paths (`d3d11` flag) and interface-version-dependent features.

### Risks and fragile areas highlighted by this chunk
- Cross-version/platform variance is explicit (`broken(...)`, `todo_wine`, win7/win8 notes).
- Floating-point tolerance sensitivity in geometry/area and color conversion tests.
- COM lifetime hazards in custom effect implementation (`AddRef`/`Release`, retained context/graph/draw info/blob memory).
- Threading lock correctness via `ID2D1Multithread_Enter/Leave` and draw calls on worker threads.
- Resource-visibility boundaries: shaders/vertex buffers tied to effect context/device scope.
- Render-target state edge cases (no target bound, tag propagation, `D2DERR_WRONG_STATE` expectations).

### Study notes
- Read this chunk as a behavior matrix rather than algorithm source: many tests encode exact API contracts.
- Prioritize clusters when studying:
  1. `test_effect_register` + `test_effect_properties` + `test_effect_context`,
  2. transform graph + custom shader effect + vertex buffer tests,
  3. bitmap map/create + target `IsSupported` + DXGI/WIC format derivation.
- `todo_wine` lines are good pointers for currently divergent Wine vs native behavior.
