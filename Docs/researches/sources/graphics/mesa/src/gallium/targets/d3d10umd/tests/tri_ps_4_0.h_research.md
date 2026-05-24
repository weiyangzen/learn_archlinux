# Research: sources/graphics/mesa/src/gallium/targets/d3d10umd/tests/tri_ps_4_0.h

Source group: `group-021221-363c7bd9d9ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/targets/d3d10umd/tests/tri.cpp`

- **Purpose**: Minimal Windows/D3D11 smoke test that loads Gallium’s D3D10 UMD software DLL (`libgallium_d3d10.dll`), creates a swapchain/device at feature level 10.0, draws one colored triangle, and presents.
- **Important symbols/config**: `main`, `D3D11CreateDeviceAndSwapChain`, `FeatureLevels = { D3D_FEATURE_LEVEL_10_0 }`, `DXGI_SWAP_CHAIN_DESC` (R8G8B8A8, 2 buffers, windowed discard), `Vertex` struct, `InputElementDescs`, `g_VS`, `g_PS`, `IASetPrimitiveTopology(D3D11_PRIMITIVE_TOPOLOGY_TRIANGLESTRIP)`.
- **Dependencies**: Win32 windowing (`windows.h`), D3D11/DXGI (`d3d11.h`), COM smart pointers (`Microsoft::WRL::ComPtr`), and local shader bytecode headers (`tri_vs_4_0.h`, `tri_ps_4_0.h`).
- **Integration role**: End-to-end validation path for Gallium D3D10 UMD target: adapter load, shader creation, input layout matching, render target setup, draw/Present, and basic teardown.
- **Risks/limitations**: No message loop (uses `Sleep(1000)`), so this is non-interactive and timing-sensitive. Hard-coded DLL name/path assumptions. Dynamic vertex buffer usage is unnecessary for static data. Limited error diagnostics (`EXIT_FAILURE` only).
- **Study notes**: Verify shader IO semantics match input layout (`POSITION`, `COLOR`). Confirm adapter description output (`printf("using %S\n", Desc.Description)`) to ensure Gallium software path is actually selected.

## FILE: `sources/graphics/mesa/src/gallium/targets/d3d10umd/tests/tri_ps_4_0.h`

- **Purpose**: Embedded precompiled pixel shader bytecode (`g_PS`) used by `tri.cpp`.
- **Important symbols/config**: `const BYTE g_PS[]`; comment block shows `fxc` invocation (`/T ps_4_0 /E PS /Fh`) and disassembly summary.
- **Dependencies**: Consumed by `ID3D11Device::CreatePixelShader`; expects VS output semantic `COLOR`.
- **Integration role**: Fragment stage pass-through: takes interpolated color input and writes to `SV_Target`.
- **Risks/limitations**: Binary blob is opaque in code review; correctness depends on matching shader model and runtime expectations. Regeneration toolchain (`fxc`) and source (`tri.fx`) are external to this file.
- **Study notes**: Disassembly indicates `mov o0.xyzw, v1.xyzw`; this confirms color passthrough and helps validate pipeline wiring.

## FILE: `sources/graphics/mesa/src/gallium/targets/d3d10umd/tests/tri_vs_4_0.h`

- **Purpose**: Embedded precompiled vertex shader bytecode (`g_VS`) used by `tri.cpp`.
- **Important symbols/config**: `const BYTE g_VS[]`; comment block documents `fxc` command (`/T vs_4_0 /E VS /Fh`) and input/output signatures.
- **Dependencies**: Used by `CreateVertexShader` and `CreateInputLayout`; requires vertex attributes matching `POSITION` and `COLOR`.
- **Integration role**: Vertex stage pass-through: outputs input position to `SV_POSITION` and input color to `COLOR` for interpolation to pixel shader.
- **Risks/limitations**: Same binary-blob maintainability issue; if `Vertex` layout or semantic names change in `tri.cpp`, shader/input-layout creation can fail.
- **Study notes**: Signature table is the key contract: `POSITION/COLOR` in, `SV_POSITION/COLOR` out. Keep this aligned with `D3D11_INPUT_ELEMENT_DESC` offsets and formats.

