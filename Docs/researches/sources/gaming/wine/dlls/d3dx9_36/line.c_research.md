# Research: sources/gaming/wine/dlls/d3dx9_36/line.c

Source group: `group-018688-b34e505df8be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/d3dx9_36/line.c`

**Purpose**  
Implements Wine’s `ID3DXLine` COM object for D3DX9 line rendering helpers. It provides lifecycle/state handling and API surface, but most drawing features are still stubbed.

**Important symbols / configuration**  
- `struct d3dx9_line`: COM iface, refcount, `IDirect3DDevice9 *device`, saved `IDirect3DStateBlock9 *state`, `width`.
- `d3dx9_line_vtbl`: full `ID3DXLine` vtable.
- `D3DXCreateLine()`: constructor; validates args, allocates object, stores device, default `width = 1.0f`.
- `Begin()/End()`: capture and restore full D3D state block; set orthographic projection using current viewport; force render states for alpha-blended flat-shaded lines.
- `SetWidth()/GetWidth()`: only concrete style setting currently implemented.

**Dependencies**  
- Internal header: `d3dx9_private.h`.
- D3D9 COM interfaces: `IDirect3DDevice9`, `IDirect3DStateBlock9`.
- D3DX math helpers: `D3DXMatrixIdentity`, `D3DXMatrixOrthoOffCenterLH`.
- Wine debug/log macros and COM helpers (`TRACE`, `FIXME`, `CONTAINING_RECORD`, `Interlocked*`).

**Integration role**  
Acts as the compatibility implementation behind `D3DXCreateLine` in `d3dx9_36`; intended for apps expecting legacy D3DX utility line drawing behavior.

**Risks / gaps**  
- Core rendering calls are unimplemented: `Draw`, `DrawTransform`, pattern APIs, antialias/gl-lines, device lost/reset behavior.
- `OnResetDevice()` returns `S_OK` despite being stubbed; may hide missing recovery.
- Behavioral mismatch risk with native D3DX for anything beyond `Begin/End` and width.

**Study notes**  
- This file is mostly COM/state-scaffolding; rendering logic is absent.
- Useful anchor for tracking missing D3DX utility coverage in Wine.

---

### `sources/gaming/wine/dlls/d3dx9_36/main.c`

**Purpose**  
Small entry-point utility file for D3DX9 version/CPU optimization helpers.

**Important symbols / configuration**  
- `D3DXCheckVersion(d3d_sdk_ver, d3dx_sdk_ver)`: strict equality check against `D3D_SDK_VERSION` and `D3DX_SDK_VERSION`.
- `D3DXCpuOptimizations(BOOL enable)`: stub, logs `FIXME`, returns `0`.

**Dependencies**  
- `initguid.h`, `d3dx9_private.h`.
- D3D/D3DX SDK version constants.

**Integration role**  
Provides low-level exported utility functions expected by consumers linking against `d3dx9_36`.

**Risks / gaps**  
- CPU optimization API is non-functional; callers depending on flags/effects get no-op behavior.
- Version check is strict; no compatibility tolerance layer.

**Study notes**  
- Minimal logic; mostly ABI surface completion rather than feature implementation.

---

### `sources/gaming/wine/dlls/d3dx9_36/math.c`

**Purpose**  
Large implementation hub for D3DX9 math/runtime helpers: colors, matrices, vectors, planes, quaternions, matrix stack COM object, float16 conversion, and spherical harmonics (SH) lighting/rotation/projection.

**Important symbols / configuration**  
- `struct ID3DXMatrixStackImpl` + `D3DXCreateMatrixStack()`: COM matrix stack with dynamic growth/shrink (`INITIAL_STACK_SIZE = 32`), push/pop/multiply/transform operations.
- Matrix builders and transforms: `D3DXMatrix*` family (`AffineTransformation`, `LookAt*`, `Perspective*`, `Ortho*`, `Rotation*`, `Scaling`, `Translation`, `Inverse`, `Decompose`, etc.).
- Vector families with array variants and stride support: `D3DXVec2*`, `D3DXVec3*`, `D3DXVec4*`.
- Quaternion operations: interpolation, exp/ln, inverse, conversions, squad setup.
- Plane operations: construction, normalization, line intersection, transform.
- SH pipeline:
  - Basis eval: `D3DXSHEvalDirection`.
  - Light eval: directional/hemisphere/cone/spherical.
  - Algebra ops: add/dot/scale/multiply (`D3DXSHMultiply2/3/4`).
  - Rotation: `D3DXSHRotate`, `D3DXSHRotateZ`.
  - Cubemap projection: `D3DXSHProjectCubeMap` (locks each face, samples texels, accumulates weighted SH coefficients).

**Dependencies**  
- C math/libc: `sqrtf`, `sinf`, `cosf`, `atan2f`, `acosf`, `asinf`, `tanf`, `malloc/realloc/free`.
- D3DX/D3D9 types and helpers from `d3dx9_private.h`.
- Texture format utilities used by `D3DXSHProjectCubeMap`: `get_format_info`, `format_to_d3dx_color`, format classification helpers.
- Direct3D interfaces for cubemap access (`IDirect3DCubeTexture9_*`).

**Integration role**  
Core numerical backbone of `d3dx9_36`; many higher-level D3DX and game code paths depend on these functions for transforms, interpolation, projection/unprojection, and SH lighting workflows.

**Risks / gaps**  
- Many routines assume non-null pointers and valid ranges; limited defensive checks vs invalid inputs.
- Several normalization/inverse paths divide by norms/determinants without full zero guards in every function (possible inf/NaN propagation).
- Matrix/vector transform functions divide by homogeneous `w` (`norm`) without universal zero checks.
- Numerical behavior is hand-coded; precision/edge-case differences from native D3DX may surface in sensitive content.
- SH code is dense and constant-heavy; regression risk is high if edited without strict validation.

**Study notes**  
- File combines broad API coverage with mixed robustness: mature formulas plus minimal input validation.
- `ID3DXMatrixStack` implementation is relatively clean and self-contained COM code.
- `D3DXSHProjectCubeMap` is a critical integration point between math and texture-format subsystems.

