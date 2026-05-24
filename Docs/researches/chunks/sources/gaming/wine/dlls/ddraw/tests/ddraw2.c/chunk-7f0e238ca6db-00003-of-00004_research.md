## CHUNK Notes — `sources/gaming/wine/dlls/ddraw/tests/ddraw2.c` (bytes 524288–786432)

### Purpose
This chunk is a large compatibility/spec-behavior test block for legacy `IDirectDraw2` / `IDirect3D2` paths. It validates API semantics that games depend on: surface/DC locking rules, color keying, viewport transforms, mode changes, device caps/enumeration, and many driver-specific edge cases.

### Important symbols / configuration
- Heavy use of legacy COM interfaces: `IDirectDraw2`, `IDirectDrawSurface(2/7)`, `IDirect3DDevice2`, `IDirect3DViewport2`, `IDirect3D2`.
- Key test fixtures/constants:
  - Pixel formats (`DDPIXELFORMAT`, many `D3DFMT_*` mappings and bitmasks).
  - Render states (`D3DRENDERSTATE_*`, alpha/blend/z/fog/cull).
  - Transform/viewport structs (`D3DTRANSFORMDATA`, `D3DVIEWPORT`, `D3DVIEWPORT2`, `D3DHVERTEX`).
  - Color key flags (`DDBLT_KEYSRC`, `DDBLT_KEYDEST`, `*OVERRIDE`).
- Behavior gates:
  - `todo_wine`, `broken(...)` for known native/Wine divergence.
  - GPU/driver checks (`ddraw_is_nvidia`, `ddraw_is_amd`, `ddraw_is_vmware`, `ddraw_is_warp`).
- Chunk starts mid-test and ends mid-`START_TEST(ddraw2)` call list.

### Dependencies
- Internal test helpers (not defined in this chunk): `create_window`, `create_ddraw`, `create_device(_ex)`, `create_viewport`, `get_surface_color`, `compare_color`, `fill_surface`, etc.
- Win32/GDI APIs: `CreateWindowA`, `GetObjectA`, `ClipCursor`, `EnumDisplaySettingsA`, `EnumDisplayMonitors`, window proc/focus handling.
- DirectDraw/Direct3D runtime behavior, including hardware/driver-specific quirks.

### Integration role
- This is conformance coverage for Wine’s ddraw implementation against Windows behavior.
- Tests encode subtle contract details (including undefined/unsafe legacy behavior) used by old games.
- `START_TEST(ddraw2)` orchestrates many focused tests; this chunk contributes most of that suite’s compatibility matrix.

### Risks and fragile areas
- Driver-dependent expectations are extensive; regressions can be false positives without vendor-aware baselines.
- Some tested paths intentionally probe crash-prone/invalid-parameter behavior (null pointers, invalid sizes, stale references).
- Interface-version differences (`Surface2` vs `Surface7`) affect semantics (notably destination color key source).
- Timing/windowing/cooperative-level tests can be flaky in CI or window-manager-dependent environments.
- Many expectations are empirical (“no scheme found”, old hardware comments), so refactors can accidentally “clean up” behavior games rely on.

### Study notes
- `TransformVertices` section is especially valuable: it documents real output layout/stride behavior, clipping flags, and `dwOffscreen` semantics (logical AND of flags).
- Color key tests are a dense reference for precedence: surface key vs override key vs missing key vs interface version.
- Surface desc size tests clarify strict struct-size validation across API generations.
- Viewport/clear/filling-convention tests capture rasterization rules and coordinate-space gotchas that are easy to break in translation layers.
- Multi-device tests show state/material/texture handle isolation assumptions across devices sharing surfaces/ddraw instances.
