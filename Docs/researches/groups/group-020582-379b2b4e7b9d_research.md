## FILE: `sources/graphics/mesa/docs/_extra/relnotes/3.1`
- **Purpose:** Major transition release notes; documents legal, packaging, ABI naming, extension, and driver-interface shifts.
- **Important symbols/config:** `libGL.so`/`libGLU.so` replace `libMesaGL*`; versioned naming like `libGL.so.1.2.030100`; config file `/etc/mesa.conf`; extensions such as `GL_ARB_multitexture`, `GL_EXT_stencil_wrap`; `GL_EXT_multitexture` removed.
- **Dependencies:** Build/link behavior depends on linker search paths (`-L`, `LD_LIBRARY_PATH`), docs moved to `docs/`, scripts to `bin/`, and driver API updates in `src/dd.h`.
- **Integration role:** Establishes Mesa as drop-in `libGL` replacement and introduces new driver hooks plus transform-path optimization groundwork.
- **Risks / study notes:** High ABI/link confusion risk on systems with another `libGL`; top-level makefile compatibility concerns (`Makefile.X11`); review `CONFIG` and `dd.h` when studying this era.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/3.2`
- **Purpose:** Stabilization release of 3.1 with no new features.
- **Important symbols/config:** No new APIs; directs to `VERSIONS` for fixes.
- **Dependencies:** Depends on 3.1 architecture and extension set.
- **Integration role:** Consolidates 3.1 changes for broader stability.
- **Risks / study notes:** Must read `VERSIONS` to understand practical impact.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/3.2.1`
- **Purpose:** Bug-fix release, especially GLU tessellator rollback.
- **Important symbols/config:** Reverts GLU tessellator from 3.1/3.2 to 3.0-era implementation; Mesa GLU returns to GLU 1.1 behavior.
- **Dependencies:** References SGI OpenGL SI GLU 1.3 as preferred external alternative.
- **Integration role:** Prioritizes stability over newer GLU 1.3 tessellation features.
- **Risks / study notes:** Functional regression vs GLU 1.3 spec compliance; verify apps relying on newer tessellation semantics.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/3.3`
- **Purpose:** Development release with large internal redesign and extension growth.
- **Important symbols/config:** Header tokens switched from enums to `#define`; new dispatch system in `glapi*.[ch]`/`glapitemp.h`; thread rewrite `glthread.[ch]`; driver API changes (`SetBuffer` split to `SetReadBuffer`/`SetDrawBuffer`, depth/stencil hooks, new texture-image interface).
- **Dependencies:** Thread-safe XMesa requires `XInitThreads()`; extension docs tied to SGI registry.
- **Integration role:** Key pivot toward better dispatch, threading, imaging path speed, and future driver interoperability.
- **Risks / study notes:** Significant driver porting burden; old depth/stencil APIs removed; conformance still incomplete for AA lines.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/3.4`
- **Purpose:** Stable bug-fix release for 3.3.
- **Important symbols/config:** No feature additions; `VERSIONS` holds fixes.
- **Dependencies:** Builds directly on 3.3 internal changes.
- **Integration role:** Stability checkpoint after disruptive 3.3.
- **Risks / study notes:** Operational impact only visible via `VERSIONS`.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/3.4.1`
- **Purpose:** Maintenance release over 3.4.
- **Important symbols/config:** Bug fixes only.
- **Dependencies:** Same architecture/interface as 3.4.
- **Integration role:** Incremental stabilization.
- **Risks / study notes:** Minimal migration risk; check `VERSIONS` for exact fixes.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/3.4.2`
- **Purpose:** Maintenance release over 3.4.1.
- **Important symbols/config:** Bug fixes only.
- **Dependencies:** Continues 3.4 line.
- **Integration role:** Final polishing before 3.5 development jump.
- **Risks / study notes:** No new APIs; practical changes are in `VERSIONS`.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/3.5`
- **Purpose:** Major modularization release driven by DRI needs.
- **Important symbols/config:** Large driver-interface changes; namespace migration (`gl_*` → `_mesa_*` for many core funcs); SI GLU 1.3 import (needs C++ compiler); new `libOSMesa.so`; eight texture units default.
- **Dependencies:** Driver update status varies; SI alignment introduces `glcore.h`, `__GLimports/__GLexports`, `imports.c`.
- **Integration role:** Foundation for simplified DRI drivers and future hardware TCL.
- **Risks / study notes:** Porting cost is high; many drivers lagging; experimental 16-bit/channel path (`libOSMesa16.so`) has test risk.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/4.0`
- **Purpose:** Stable release of 3.5 work and OpenGL 1.3 adoption.
- **Important symbols/config:** Promotes multiple ARB extensions to core 1.3 APIs (e.g., `glActiveTexture`, `glClientActiveTexture`, compressed texture APIs, multitexcoord family); GLX 1.4 `glXGetProcAddress`.
- **Dependencies:** OpenGL version string depends on driver enabling full required extension set.
- **Integration role:** Marks Mesa/OpenGL version alignment (`Mesa 4.x == OpenGL 1.3`).
- **Risks / study notes:** Some features may be functional no-ops (multisample/texture compression in software); many drivers still volunteer-maintained.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/4.0.1`
- **Purpose:** Bug-fix release after 4.0.
- **Important symbols/config:** No new features; references `docs/VERSIONS`.
- **Dependencies:** Same OpenGL 1.3 baseline as 4.0.
- **Integration role:** Stabilizes first 4.x stable line.
- **Risks / study notes:** Evaluate by `VERSIONS`; no ABI headline changes noted.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/4.0.2`
- **Purpose:** Bug-fix release plus DOS driver addition/update.
- **Important symbols/config:** Driver matrix updated; DOS/DJGPP now implements OpenGL 1.3.
- **Dependencies:** Continues driver-capability-gated GL version reporting.
- **Integration role:** Expands platform coverage without core API shifts.
- **Risks / study notes:** Platform parity remains uneven across legacy drivers.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/4.0.3`
- **Purpose:** Bug-fix release after 4.0.2.
- **Important symbols/config:** GGI driver updated to OpenGL 1.3 status.
- **Dependencies:** Same architecture as 4.0.x.
- **Integration role:** Incremental driver maintenance.
- **Risks / study notes:** Still many stale drivers; check driver table before assuming feature support.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/4.1`
- **Purpose:** Development release adding many extensions and major driver-porting changes.
- **Important symbols/config:** New extensions include `GL_NV_vertex_program`, `GL_ARB_depth_texture`, `GL_ARB_shadow`, `GL_EXT_multi_draw_arrays`, `GL_EXT_stencil_two_side`, pbuffer/fbconfig GLX extensions; GLUT adds `GLUT_FPS` env handling and `glutGetProcAddress`.
- **Dependencies:** Deep porting updates across texture unit state fields, TNL token renames (`VERT_*` evolution), read/draw buffer API restructuring, `_mesa_create_context()` now takes `__GLimports`, stencil arrays, matrix stack type changes.
- **Integration role:** Transitional release preparing internal model for programmable pipeline-era features.
- **Risks / study notes:** High risk for out-of-tree drivers due to many struct/field/driver-hook mutations; porting section is required reading.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/5.0`
- **Purpose:** Stable release of 4.1 work and OpenGL 1.4 support.
- **Important symbols/config:** Promotes core 1.4 feature set (e.g., `GL_EXT_blend_*`, `GL_EXT_fog_coord`, `GL_ARB_shadow`, `GL_ARB_window_pos`); notes helper `_mesa_enable_1_4_extensions()`.
- **Dependencies:** Driver capability table defines per-platform GL level.
- **Integration role:** Establishes `Mesa 5.x == OpenGL 1.4`.
- **Risks / study notes:** Feature exposure may require driver hook call; non-updated drivers remain at 1.3.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/5.0.1`
- **Purpose:** Bug-fix release after 5.0.
- **Important symbols/config:** No feature additions; updated driver status table (DJGPP/BeOS at 1.4).
- **Dependencies:** Same 5.0 architecture.
- **Integration role:** Stabilization and platform status refresh.
- **Risks / study notes:** Legacy drivers still unsupported/lagging.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/5.0.2`
- **Purpose:** Bug-fix release after 5.0.1.
- **Important symbols/config:** No new API; driver table unchanged from 5.0.1 snapshot.
- **Dependencies:** Continues OpenGL 1.4 baseline.
- **Integration role:** Maintenance increment.
- **Risks / study notes:** Must consult `VERSIONS` for substantive details.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/5.1`
- **Purpose:** Development release toward OpenGL 1.5-era functionality.
- **Important symbols/config:** Adds `GL_ARB_vertex_program`, `GL_ARB_fragment_program`, `GL_NV_fragment_program`, `GL_ARB_vbo`, `GL_ARB_occlusion_query`, `GL_ARB_texture_non_power_of_two`, debug extension `GL_MESA_program_debug`; directory reorg under `src/` and `progs/`; automake/autoconf removed; many source file replacements.
- **Dependencies:** Build system shifts to old-style makefiles + unified `mklib`; programmable pipeline parser/executor files heavily reorganized.
- **Integration role:** Major architectural pivot for program objects, VBO, and codebase layout modernization.
- **Risks / study notes:** Known rough edges in NV fragment program; build tooling expectations changed; downstream patches may break due to file moves and removed hooks.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/6.0`
- **Purpose:** Stable release of 5.1 and OpenGL 1.5 implementation.
- **Important symbols/config:** Promotes extensions to core (`GL_ARB_occlusion_query`, `GL_ARB_texture_non_power_of_two`, `GL_ARB_vertex_buffer_object`, `GL_EXT_shadow_funcs`).
- **Dependencies:** GL version exposure remains driver-capability based.
- **Integration role:** Establishes `Mesa 6.x == OpenGL 1.5`.
- **Risks / study notes:** Driver parity still uneven; many legacy backends stuck at 1.3.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/6.0.1`
- **Purpose:** Bug-fix release after 6.0.
- **Important symbols/config:** Clarifies dynamic GL_VERSION reporting can be 1.2/1.3/1.4/1.5 per driver.
- **Dependencies:** Same 6.0 core plus fixes in `VERSIONS`.
- **Integration role:** Post-6.0 stabilization.
- **Risks / study notes:** Release date appears inconsistent with chronology (lists April 2, 2003 despite 6.0 being Jan 2004); treat as historical doc anomaly.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/6.1`
- **Purpose:** Development release with texture/image pipeline and driver init refactors.
- **Important symbols/config:** New `gl_texture_format::StoreImage` flow; removal of `texutil.[ch]`; new compression files (`texcompress_s3tc.c`, `texcompress_fxt1.c`); `_mesa_create_context()` / `_mesa_initialize_context()` now take `dd_function_table`; `_mesa_init_driver_functions()` introduced.
- **Dependencies:** Drivers must set `ctx->Driver.NewTextureObject` correctly during init.
- **Integration role:** Simplifies texture format handling and reduces duplicated driver init code.
- **Risks / study notes:** Driver breakage risk if new init contract not followed; half-float support exists internally but not exposed yet.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/6.2`
- **Purpose:** Stable bug-fix release for 6.1.
- **Important symbols/config:** Known issue: incomplete `GL_EXT_pixel_buffer_object` coverage for `glPolygonStipple`, convolution/color-table paths.
- **Dependencies:** Core PBO support works for `glRead/DrawPixels`, `glTex[Sub]Image`, `glBitmap`.
- **Integration role:** Stabilization with explicit limitations documented.
- **Risks / study notes:** Applications using less-common pixel paths with PBO may fail or fall back.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/6.2.1`
- **Purpose:** Bug-fix release after 6.2.
- **Important symbols/config:** Repeats PBO gap note and states fix targeted for 6.3.
- **Dependencies:** Same driver matrix as 6.2.
- **Integration role:** Transitional maintenance before 6.3 feature release.
- **Risks / study notes:** Do not assume full PBO conformance on 6.2.x.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/6.3`
- **Purpose:** Development release introducing significant render-target/buffer object capabilities.
- **Important symbols/config:** New extensions: `GL_ARB_draw_buffers`, `GL_ARB_pixel_buffer_object`, `GL_EXT_framebuffer_object`, `GL_OES_read_format`; PRINT instruction for NV program languages; object deletion semantics changed for textures/programs/buffers (IDs reusable immediately, objects deleted on final unbind).
- **Dependencies:** FBO work rewires pixel span I/O through renderbuffer methods; driver updates required; `main/get.c` generated by `get_gen.py`.
- **Integration role:** Major step toward modern offscreen/render-to-texture and multi-target output architecture.
- **Risks / study notes:** High regression risk in drivers not updated for renderbuffer method model; shared-context deletion semantics can expose app assumptions.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/6.3.1`
- **Purpose:** Development-branch bug-fix release adding bundled DRI drivers + GLX hardware-rendering code.
- **Important symbols/config:** DRI inclusion is the headline integration change.
- **Dependencies:** Driver table mostly unchanged besides DRI mention.
- **Integration role:** Moves hardware rendering stack into release packaging.
- **Risks / study notes:** Date placeholder (`July XX, 2005`) indicates draft-like metadata; verify exact tag history elsewhere.

## FILE: `sources/graphics/mesa/docs/_extra/relnotes/6.3.2`
- **Purpose:** Bug-fix release after 6.3.1.
- **Important symbols/config:** No new APIs; includes DRI status row (`varies with driver`).
- **Dependencies:** Continues 6.3 architecture and extension set.
- **Integration role:** Stabilizes early FBO/PBO/DRI-integrated 6.3 line.
- **Risks / study notes:** Capability is highly driver-specific; rely on per-driver testing, not global version claims.
