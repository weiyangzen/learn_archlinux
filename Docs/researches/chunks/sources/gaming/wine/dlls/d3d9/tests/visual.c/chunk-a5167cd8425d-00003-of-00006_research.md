## `sources/gaming/wine/dlls/d3d9/tests/visual.c` (chunk `a5167cd8425d-00003-of-00006`)

### Purpose
This chunk is a dense conformance block for D3D9 visual behavior in Wine/wined3d. It validates fixed-function and shader pipeline semantics by rendering known patterns, reading back pixels, and comparing against expected colors/sizes with vendor-tolerant paths (`broken()`, `todo_wine_if()`).

### Important symbols / configuration under test
- Device/caps gating:
  - `D3DCAPS9` checks such as `MaxPointSize`, `NumSimultaneousRTs`, `PixelShaderVersion`, `VertexShaderVersion`, `TextureOpCaps`, `PrimitiveMiscCaps`.
- Render-state heavy tests:
  - Point behavior: `D3DRS_POINTSIZE`, `POINTSIZE_MIN/MAX`, `POINTSPRITEENABLE`, `POINTSCALEENABLE`, attenuation coefficients `POINTSCALE_A/B/C`.
  - Depth behavior: `ZENABLE`, `ZWRITEENABLE`, `ZFUNC`, clipping and viewport behavior.
  - Alpha/color pipeline: `ALPHATESTENABLE`, `ALPHAFUNC`, `ALPHAREF`, `TEXTUREFACTOR`, `SRGBWRITEENABLE`, texture-stage ops (`D3DTOP_*`, `D3DTSS_*`).
- Shader paths:
  - VS/PS assembly blobs for MRT, special math (`sincos`, `loop`/`aL`, `sgn`), depth sampling (`INTZ`), Fetch4 sampling behavior (`GET4`/`GET1` via `D3DSAMP_MIPMAPLODBIAS`), and shadow/depth texture reads.
- Format coverage:
  - Color/float formats (`R16F`, `A32B32G32R32F`, etc.), YUV (`UYVY`, `YUY2`, `YV12`, `NV12`), depth/stencil and vendor FOURCC formats (`INTZ`, `DF16`, `DF24`, `NVDB`).

### Dependencies
- Direct3D9 COM interfaces and runtime behavior (`IDirect3D9`, `IDirect3DDevice9`, surfaces/textures/shaders).
- Wine test harness macros and helpers:
  - Assertions/control: `ok`, `skip`, `broken`, `todo_wine_if`, `winetest_push_context`.
  - Utility helpers: `create_window`, `create_device`, `getPixelColor`, `get_rt_readback`, `color_match`, `get_readback_color`, `release_surface_readback`.
- Backend/driver variance is explicitly modeled (NVIDIA/AMD/Intel/WARP-specific branches and tolerances).

### Integration role
This file functions as a regression net for wined3d backend correctness across:
- Fixed-function emulation.
- Shader model behavior and instruction edge cases.
- Render target/depth-stencil aliasing/blitting semantics.
- Legacy vendor extensions/quirks that real Windows drivers exposed and applications may rely on.

### Risks / fragile areas visible in this chunk
- High vendor-quirk tolerance can hide real regressions if “expected broken” paths become too broad.
- Heavy reliance on undefined/extension behavior (`GET4`, `INTZ`, `NVDB`) makes cross-driver stability difficult.
- Several tests intentionally accept divergent outcomes, so interpretation requires backend + GPU context.
- Two suspicious code points worth re-checking:
  - `ps` release in one loop uses `IDirect3DVertexShader9_Release(ps)` (type-mismatched API call, though COM `Release` slot compatibility may mask it).
  - `stream_test()` reset path appears to use `act.idxColor` / `act.idxInstance` where stream index fields likely should be `act.strColor` / `act.strInstance`.

### Study notes
- Best reading order in this chunk:
  1. Point sprite/point size block (state interaction baseline).
  2. MRT and pixelshader blending tests (RT write semantics).
  3. Texop/YUV/depth/fetch4/shadow blocks (format + sampling edge behavior).
- When debugging failures, correlate by capability gates first; many “failures” are intentionally skipped or tolerated by adapter profile.
- This chunk ends mid-`unbound_sampler_test`, so final expectations/setup for that test are not present here.
