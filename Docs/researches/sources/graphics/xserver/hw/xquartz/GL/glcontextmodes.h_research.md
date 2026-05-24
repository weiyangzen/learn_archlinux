# Research: sources/graphics/xserver/hw/xquartz/GL/glcontextmodes.h

Source group: `group-022421-1502e0afe2bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xquartz/GL/capabilities.c`
- **Purpose:** Queries macOS CGL renderer capabilities and normalizes them into internal `glCapabilities` / `glCapabilitiesConfig` linked-list data used to build GLX fbconfigs.
- **Important symbols/config:**
  - `getGlCapabilities`, `freeGlCapabilities` are the public entry points.
  - `handleRendererDescriptions` maps `CGLDescribeRenderer` properties (buffer modes, depth/stencil/color/accum, multisample) into struct fields.
  - `handleColorAndAccumulation` decodes CGL bitfield enums into channel-bit tuples; `forAccum` enables additional >8-bit modes.
  - Uses fixed-size arrays with guards like `GLCAPS_*` and `assert(...)`.
- **Dependencies:** Apple CGL/OpenGL headers (`OpenGL/OpenGL.h`, `gl.h`, etc.), X server logging (`ErrorF`, `FatalError` from `os.h`), `capabilities.h`.
- **Integration role:** Hardware/driver capability discovery layer feeding `visualConfigs.c` combinatorial GLX config generation.
- **Risks:**  
  - `cap->total_configurations` is initialized but never incremented.  
  - `GLCAPS_INVALID_DEPTH_VALUE` is `1` (unusual sentinel; could collide with real depth bit value).  
  - Assertions are relied on for bounds safety; release builds may miss overflow detection.  
  - Commented FIXME notes unresolved behavior for >8-bit/floating-point formats.
- **Study notes:** Start from `getGlCapabilities` call graph and map each CGL property key to resulting `__GLXconfig` fields in `visualConfigs.c`.

### `sources/graphics/xserver/hw/xquartz/GL/capabilities.h`
- **Purpose:** Defines capability data model used between CGL probing and GLX visual/fbconfig creation.
- **Important symbols/config:**
  - Constants: `GLCAPS_COLOR_BUFFERS`, `GLCAPS_DEPTH_BUFFERS`, etc. (all `20`).
  - Structs: `glColorBufCapabilities`, `glCapabilitiesConfig` (single renderer config), `glCapabilities` (list head).
  - API: `getGlCapabilities`, `freeGlCapabilities`.
- **Dependencies:** `<stdbool.h>` only; consumed by `capabilities.c` and `visualConfigs.c`.
- **Integration role:** ABI contract for capability collection and downstream config synthesis.
- **Risks:** Type sizing choices (`char` for channel/stencil depth) assume small bit depths; sentinel values should be validated against all producers/consumers.
- **Study notes:** Compare constants with the maximum number of enumerated CGL mode bits in `capabilities.c` to confirm no truncation.

### `sources/graphics/xserver/hw/xquartz/GL/glcontextmodes.c`
- **Purpose:** Utility layer for creating, translating, querying, searching, and comparing Mesa-style `__GLcontextModes` lists for GLX.
- **Important symbols/config:**
  - Visual-type translation: `_gl_convert_from_x_visual_type`, `_gl_convert_to_x_visual_type`.
  - Data mapping: `_gl_copy_visual_to_context_mode` converts `__GLXvisualConfig` to `__GLcontextModes`.
  - Attribute query switch: `_gl_get_context_mode_data`.
  - Lifecycle/search helpers: `_gl_context_modes_create`, `_gl_context_modes_destroy`, `_gl_context_modes_find_visual`, `_gl_context_modes_find_fbconfig`.
  - Equivalence test: `_gl_context_modes_are_same` (with deliberate red/green/blue/alpha mask comparison disabled via `#if 0`).
- **Dependencies:** Conditional build paths for mini-GLX vs X server/libGL; uses GLX tokens/types and memory wrappers (`_mesa_malloc`, `_mesa_free`, `_mesa_memset`).
- **Integration role:** Shared compatibility glue between GLX visual/fbconfig representations and context-mode internals.
- **Risks:**  
  - Behavior varies by compile mode (`IN_MINI_GLX`, `XFree86Server`).  
  - Equality semantics are intentionally incomplete (mask checks disabled).  
  - `minimum_size` compatibility warning indicates fragile ABI assumptions.
- **Study notes:** Read together with `glcontextmodes.h` and whichever side (server/client) consumes mode comparison to understand matching failures.

### `sources/graphics/xserver/hw/xquartz/GL/glcontextmodes.h`
- **Purpose:** Declares context-mode utility API implemented in `glcontextmodes.c`.
- **Important symbols/config:** Prototypes for visual conversion, copy/query helpers, create/destroy/find utilities, and mode comparison.
- **Dependencies:** Requires GLX/Mesa types (`__GLcontextModes`, `__GLXvisualConfig`, `GLboolean`, `GLint`) from includers.
- **Integration role:** Interface boundary for consumers needing mode list manipulation without direct struct logic duplication.
- **Risks:** Compile-time API surface differs with `IN_MINI_GLX` (some functions unavailable).
- **Study notes:** Verify includer order so GLX type definitions are visible before this header.

### `sources/graphics/xserver/hw/xquartz/GL/indirect.c`
- **Purpose:** Core XQuartz GLX provider using Apple OpenGL/CGL for indirect rendering (and some direct-path support).
- **Important symbols/config:**
  - Provider: `__glXDRISWRastProvider` with screen probe `__glXAquaScreenProbe`.
  - Core object types: `__GLXAquaScreen`, `__GLXAquaContext`, `__GLXAquaDrawable`.
  - Context lifecycle: `__glXAquaScreenCreateContext`, `__glXAquaContextDestroy`, `__glXAquaContextMakeCurrent`, `__glXAquaContextLoseCurrent`, `__glXAquaContextCopy`.
  - Drawable/surface flow: `attach`, `surface_notify`, `__glXAquaDrawableSwapBuffers`, `__glXAquaScreenCreateDrawable`.
  - Pixel format synthesis: `makeFormat(__GLXconfig*)` -> `CGLChoosePixelFormat`.
  - GL dispatch hookup: `setup_dispatch_table` + `__glXsetGetProcAddress`, `OPENGL_FRAMEWORK_PATH` override via env.
- **Dependencies:** CGL/OpenGL framework, GLX server internals (`glxserver.h`, `glxutil.h`), Apple DRI bridge (`dri.h`, `xp_*`), hash/list utils (`x-hash.h`), XQuartz/darwin headers.
- **Integration role:** Runtime engine that binds GLX protocol objects to macOS contexts/surfaces and exposes function resolution.
- **Risks:**  
  - Global `surface_hash` lifecycle/thread-safety assumptions.  
  - Many “continue-on-error” patterns log but may leave partial state.  
  - `drawPriv == readPriv` restriction hard-fails split draw/read contexts.  
  - Environment-controlled framework path can alter symbol source unexpectedly.
- **Study notes:** Trace attach/detach and surface notifications first; this is where drawable lifetime and context binding correctness concentrate.

### `sources/graphics/xserver/hw/xquartz/GL/meson.build`
- **Purpose:** Builds static library `CGLCore` for XQuartz GL stack.
- **Important symbols/config:** `static_library('CGLCore', ['indirect.c', 'capabilities.c', 'visualConfigs.c'], include dirs + deps)`.
- **Dependencies:** `xproto_dep`, `pixman_dep`, include dirs `inc`, `glx_inc`, parent dirs.
- **Integration role:** Compilation unit boundary; notably does **not** include `glcontextmodes.c` in this target (likely built elsewhere).
- **Risks:** If APIs are expected from omitted sources, link-time ownership must be confirmed in other meson targets.
- **Study notes:** Follow top-level meson files to find where `glcontextmodes.c` is compiled/linked.

### `sources/graphics/xserver/hw/xquartz/GL/visualConfigs.c`
- **Purpose:** Converts discovered CGL capabilities into exhaustive GLX `__GLXconfig` fbconfig list for a screen.
- **Important symbols/config:**
  - Entry point: `__glXAquaCreateVisualConfigs(int *numConfigsPtr, int screenNumber)`.
  - Calls `getGlCapabilities`, computes Cartesian product across stereo/aux/buffering/stencil/color/accum/depth/multisample dimensions.
  - Fills GLX fields: color/alpha bits and masks (`AM_ARGB`, `RM_ARGB`, etc.), depth/stencil, multisample, drawable/render types, pbuffer limits, texture-from-pixmap flags.
  - Allocates singly linked configs one-by-one (comment references change in 1.20.0 destroy behavior).
- **Dependencies:** `capabilities.h`, GLX server headers/tokens, DRI/darwinfb macros, CGL/OpenGL headers.
- **Integration role:** Bridge between low-level renderer capability scan and GLX screen’s advertised fbconfigs consumed by context creation in `indirect.c`.
- **Risks:**  
  - Potential config explosion from multiplicative loops.  
  - `screenNumber` parameter appears unused in this function body.  
  - Hard-coded pbuffer maxima and several “no introspection” placeholders may misrepresent real hardware limits.  
  - Uses `assert(c->next)` and linked allocation strategy; OOM handling is minimal after loop starts.
- **Study notes:** Validate generated configs against `makeFormat` in `indirect.c`; mismatches here can cause context creation failures despite advertised fbconfigs.

### `sources/graphics/xserver/hw/xquartz/GL/visualConfigs.h`
- **Purpose:** Declares `__glXAquaCreateVisualConfigs`.
- **Important symbols/config:** Single factory prototype returning linked `__GLXconfig*`.
- **Dependencies:** GLX config type from includer context.
- **Integration role:** Public interface between GLX screen init (`indirect.c`) and config-generation implementation (`visualConfigs.c`).
- **Risks:** Minimal in header itself; correctness depends on caller freeing path managed by GLX screen teardown.
- **Study notes:** Pair with current GLX destroy path to ensure list ownership and per-node free semantics remain aligned.

