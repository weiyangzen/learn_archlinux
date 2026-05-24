# Research: sources/graphics/xserver/hw/xfree86/modes/xf86RandR12.c

Source group: `group-022394-03b65d03d45c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xfree86/modes/xf86RandR12.c`

- **Purpose:** Core Xorg DDX bridge between xf86 CRTC/output internals and RandR protocol paths (RandR 1.2/1.3/1.4/1.6 features), covering mode set, screen resize, panning, transforms, gamma, provider/offload wiring, monitor objects, and leasing lifecycle.
- **Important symbols/config:**
  - `XF86RandRInfoRec` stores per-screen RandR state (virtual size, physical size, rotation, palette/gamma compatibility, panning flag, wrapped hooks like `EnterVT` and `ConstrainCursorHarder`).
  - Key entrypoints: `xf86RandR12Init`, `xf86RandR12CreateScreenResources`, `xf86RandR12SetConfig`, `xf86RandR12ScreenSetSize`, `xf86RandR12TellChanged`, `xf86RandR12CloseScreen`.
  - Panning pipeline: `xf86RandR13VerifyPanningArea`, `xf86RandR13Pan`, `xf86ComputeCrtcPan`, `xf86RandR13SetPanning`.
  - RandR object plumbing under `#if RANDR_12_INTERFACE`: CRTC/output creation, mode mapping (`xf86RandRModeConvert`, `xf86RandRModeMatches`), property dispatch, provider hooks, lease hooks.
  - Compile-time feature gates: `RANDR_12_INTERFACE`, `RANDR_13_INTERFACE`, `PANORAMIX`.
- **Dependencies:**
  - Heavy coupling to xf86 subsystems (`xf86Crtc`, `xf86Modes`, input/pointer paths, VT semantics, mode probe/switch helpers).
  - RandR private APIs (`rrScrPriv`, `RRCrtc*`, `RROutput*`, `RRProvider*`, lease APIs).
  - Pixman transforms for coordinate math and transform-aware panning.
- **Integration role:** Acts as the glue layer where RandR requests are translated into driver ops (`set_mode`, `resize`, `gamma_set`, output/provider property handlers), and where hardware/runtime changes are mirrored back to RandR clients.
- **Risks/edge cases:**
  - Complex transform+panning math (`xf86ComputeCrtcPan`) is numerically sensitive; fallback branches may hide precision issues.
  - Many state transitions depend on `vtSema`; behavior differs in active vs inactive VT.
  - Hook wrapping/unwrapping (`EnterVT`, `ConstrainCursorHarder`) is fragile if not restored correctly on close/error.
  - Gamma compatibility path mixes legacy palette and per-CRTC gamma ramps; cloned-output interactions can be surprising.
  - Large surface area with conditional compilation increases regression risk across build variants.
- **Study notes:** Follow control flow in this order: init (`xf86RandR12Init12`) → object creation → info mirroring (`xf86RandR12SetInfo12`) → CRTC set path (`xf86RandR12CrtcSet`) → panning/gamma/provider hooks → VT re-entry (`xf86RandR12EnterVT`) → lease start/terminate handlers.

## `sources/graphics/xserver/hw/xfree86/modes/xf86RandR12.h`

- **Purpose:** Public xf86 RandR 1.2 interface header for modes code; declares lifecycle/configuration APIs used by other xf86 modules.
- **Important symbols/config:**
  - Exported APIs: init/close/resource creation, rotation and transform support setters, config setter/getter, original virtual size getter, change notification, palette and gamma init helpers.
  - Includes RandR/render types via `<randrstr.h>` and `<X11/extensions/render.h>`.
- **Dependencies:** Consumers need Xorg internal `ScreenPtr`, `ScrnInfoPtr`, `RRScreenSizePtr`, `Rotation`, `LOCO`, `VisualPtr` types.
- **Integration role:** Defines module boundary between RandR implementation (`xf86RandR12.c`) and callers in xf86 modes/DDX code.
- **Risks/notes:** Thin header, but API surface is broad; callers must respect runtime expectations (e.g., initialized RandR private state before calling setters).

## `sources/graphics/xserver/hw/xfree86/modes/xf86Rotate.c`

- **Purpose:** Software fallback/composition path for CRTC transforms/rotation using shadow buffers plus Render/Damage, and scheduling redisplay through block handler integration.
- **Important symbols/config:**
  - `xf86CrtcRotate` computes transforms (`RRTransformCompute`), allocates/destroys shadow backing, sets filter params, and updates per-CRTC bounds/transform fields.
  - Redisplay path: `xf86RotatePrepare` → `xf86RotateRedisplay` → `xf86RotateCrtcRedisplay`.
  - Damage integration via `xf86_config->rotation_damage`, `DamageRegister`, `DamageEmpty`; block hook via `xf86RotateBlockHandler`.
  - Cleanup: `xf86RotateDestroy`, `xf86RotateFreeShadow`, `xf86RotateCloseScreen`.
- **Dependencies:**
  - Render extension picture ops (`CreatePicture`, `SetPictureTransform`, `CompositePicture`).
  - Damage extension and screen block handler chain.
  - xf86 CRTC driver callbacks (`shadow_allocate/create/destroy`) and RandR transform structs.
- **Integration role:** Provides non-driver-transform path when output transform cannot be handled fully in hardware, keeping displayed output synchronized with framebuffer damage.
- **Risks/edge cases:**
  - Hooking `BlockHandler` and damage registration must remain balanced; leaks or stale hooks can destabilize frame updates.
  - Failure paths in shadow allocation/recreation are intricate; partial rollback can leave degraded state.
  - Performance risk under frequent damage with multiple transformed CRTCs.
- **Study notes:** Focus on state transitions for `rotatedData/rotatedPixmap`, `transform_in_use`, and when full-shadow clear vs region-based composite is chosen.

## `sources/graphics/xserver/hw/xfree86/modes/xf86gtf.c`

- **Purpose:** Implements GTF (Generalized Timing Formula) mode generation (`xf86GTFMode`) from resolution + refresh (+ interlace/margins) into an `DisplayModeRec`.
- **Important symbols/config:**
  - Constants encode GTF parameters (`CELL_GRAN`, `MIN_VSYNC_PLUS_BP`, `M/C/K/J`, `C_PRIME`, `M_PRIME`).
  - Single exported function: `xf86GTFMode(int h_pixels, int v_lines, float freq, int interlaced, int margins)`.
  - Sets timing fields (`HSyncStart/End`, `HTotal`, `VSyncStart/End`, `VTotal`, `Clock`) and flags (`V_NHSYNC | V_PVSYNC`, optional `V_INTERLACE`).
- **Dependencies:** `xf86Modes.h` mode structures/helpers (`xf86SetModeDefaultName`), math helpers (`rint` via libc), xf86 alloc helper `XNFcallocarray`.
- **Integration role:** Utility generator for modelines used by mode validation/probing paths elsewhere in xf86.
- **Risks/edge cases:**
  - Float rounding and cast-to-int behavior may produce off-by-one timing differences near boundaries.
  - Comments note untested/less-used paths (interlace and margins historically less exercised).
  - Uses requested `freq` as `mode->VRefresh`; effective refresh derived from timings may differ slightly.
- **Study notes:** The implementation maps directly to numbered GTF spreadsheet steps; easiest verification method is compare outputs against known GTF calculator results for representative modes.

