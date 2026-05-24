# Research: sources/graphics/mesa/src/glx/indirect_vertex_array_priv.h

Source group: `group-021414-5ef0eb139aa3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/glx/indirect_vertex_array.h`
- **Purpose:** Public interface for indirect GLX client-side vertex array state helpers.
- **Important symbols/config:** `__glXTypeSize_table`, `__glXTypeSize(e)` macro, array query/set APIs (`__glXSetArrayEnable`, `__glXGetArray*`), stack ops (`__glXPushArrayState` / `__glXPopArrayState`), active texture query.
- **Dependencies:** Relies on `__GLXattribute`, GL enums/types, and internal state layout defined elsewhere.
- **Integration role:** Used by indirect dispatch paths (`glEnableClientState`, `glGet*`, vertex attrib handling) to keep client array state coherent with protocol behavior.
- **Risks:** `__glXTypeSize` only accepts enum range `0x1400..0x140f`; unexpected types collapse to 0, so callers must validate.
- **Study notes:** Map each getter to its GL pname usage in `single2.c` / `indirect_vertex_program.c` to understand local-vs-server query overrides.

### FILE: `sources/graphics/mesa/src/glx/indirect_vertex_array_priv.h`
- **Purpose:** Private data model for indirect client vertex arrays and related caching/dispatch strategy.
- **Important symbols/config:** `struct array_state`, `array_stack_state`, `array_state_vector`; cache fields (`array_info_cache_*`, `array_info_cache_valid`), protocol capability flags (`old_DrawArrays_possible`, `new_DrawArrays_possible`), dynamic draw function pointers.
- **Dependencies:** `glxclient.h`, `indirect.h`, `GL/glxproto.h`, client attrib stack depth constant.
- **Integration role:** Central backing store for client-side vertex array emulation, push/pop client attrib behavior, and optimized draw command selection.
- **Risks:** Cache invalidation bugs can desync emitted ARRAY_INFO vs true state; several TODO placeholders suggest incomplete/legacy paths.
- **Study notes:** Trace where `fill_array_info_cache` and `DrawArrays`/`DrawElements` pointers are assigned to understand fast-path transitions.

### FILE: `sources/graphics/mesa/src/glx/indirect_vertex_program.c`
- **Purpose:** Indirect implementations for ARB vertex program / vertex attrib query and enable APIs.
- **Important symbols/config:** `do_vertex_attrib_enable`, `get_parameter` (vendor-private replies opcodes 1296/1297/1305/1306), `get_attrib_array_data`, `get_vertex_attrib` (opcodes 1301/1302/1303).
- **Dependencies:** Current GLX context, Xlib reply/read helpers, client array state APIs from `indirect_vertex_array.h`.
- **Integration role:** Merges server query replies with local client-side array metadata for pnames that are tracked client-side.
- **Risks:** Uses raw opcode numbers and reply-size assumptions; protocol mismatch or wrong size handling can return incorrect data.
- **Study notes:** Compare with extension specs to verify opcode mapping and which `glGetVertexAttrib*` pnames must be locally overridden.

### FILE: `sources/graphics/mesa/src/glx/indirect_window_pos.c`
- **Purpose:** Type-conversion wrappers for `glWindowPos*` entrypoints.
- **Important symbols/config:** All variants forward to `__indirect_glWindowPos3f`, with 2D forms forcing `z=0`.
- **Dependencies:** `indirect.h` for canonical implementation symbol.
- **Integration role:** Avoids duplicating protocol emission logic across scalar/vector and integer/float/double/short variants.
- **Risks:** Precision narrowing into float is intentional but lossy for large double/int inputs.
- **Study notes:** Canonical behavior lives in `__indirect_glWindowPos3f`; this file is adapter-only.

### FILE: `sources/graphics/mesa/src/glx/libgl-symbols.txt`
- **Purpose:** ABI symbol allowlist for exported `libGL`/`libGLX` functions.
- **Important symbols/config:** Massive list of GL core + extension aliases + GLX APIs + Mesa interop symbols.
- **Dependencies:** Referenced by `meson.build` symbol-check test when `with_symbols_check` is enabled.
- **Integration role:** Guards exported ABI surface and prevents accidental symbol regressions.
- **Risks:** Missing symbol breaks compatibility; extra symbol may expose unintended ABI.
- **Study notes:** Diff this file across versions to track ABI changes and extension churn.

### FILE: `sources/graphics/mesa/src/glx/meson.build`
- **Purpose:** Build graph for GLX client library pieces and final `libGL` shared object.
- **Important symbols/config:** `files_libglx`, platform conditionals (`drm`, `apple`, `windows`), GLVND switch (`with_glvnd`), symbol-check test selection.
- **Dependencies:** Links loaders, X11/XCB, DRM, Gallium, optional platform libs.
- **Integration role:** Decides source inclusion, output library naming/versioning, and ABI validation wiring.
- **Risks:** Misconfigured feature flags can silently drop source files or export wrong symbol set.
- **Study notes:** Key split is `with_glvnd` vs non-GLVND paths; inspect both for packaging/runtime differences.

### FILE: `sources/graphics/mesa/src/glx/packrender.h`
- **Purpose:** Low-level macros for packing GLX render commands into client buffer.
- **Important symbols/config:** `__GLX_BEGIN*` / `__GLX_END`, render-large and pixel-header variants, typed put macros via `memcpy`, `__GLX_PAD`.
- **Dependencies:** `glx_context` buffer fields (`pc`, `bufEnd`, `limit`), flush helpers, protocol header sizes/constants.
- **Integration role:** Core serialization layer used by many autogenerated/manual indirect render entrypoints.
- **Risks:** Macro-heavy code is fragile; wrong `cmdlen` or offset corrupts protocol stream.
- **Study notes:** Understand buffer lifecycle (`pc`/flush/limit) before touching any indirect render packing code.

### FILE: `sources/graphics/mesa/src/glx/packsingle.h`
- **Purpose:** Macro layer for GLX “single” request/reply commands (state queries, non-render ops).
- **Important symbols/config:** `__GLX_SINGLE_BEGIN/END`, request setup with `GetReqExtra`, typed stores, reply extraction helpers, array read helpers with 4-byte slop handling.
- **Dependencies:** Xlib internals (`_XReply`, `_XRead`, `_XEatData`), `packrender.h`.
- **Integration role:** Shared plumbing for `single2.c` and similar files that do synchronous request/reply operations.
- **Risks:** Direct pointer casts may rely on platform alignment/endianness expectations; macro misuse easily causes wire-format bugs.
- **Study notes:** Compare with `packrender.h`: this path flushes and locks display per request, unlike batched render commands.

### FILE: `sources/graphics/mesa/src/glx/pixel.c`
- **Purpose:** Pixel data transform engine between user memory and GLX wire-friendly packed layout.
- **Important symbols/config:** Bit-reversal/mask tables, `FillBitmap`, `EmptyBitmap`, `__glFillImage`, `__glEmptyImage`, pixel-store mode application.
- **Dependencies:** Client pixel store state in `__GLXattribute`, helpers `__glElementsPerGroup`, `__glBytesPerElement`, default pixel-store template.
- **Integration role:** Used before sending image data and after receiving pixel data to honor `GL_(UN)PACK_*` semantics client-side.
- **Risks:** Many size/stride calculations in `GLint`; overflow or malformed dimensions can miscompute copy sizes.
- **Study notes:** Bitmap path is separate and intricate; verify bit-order logic when debugging `GL_BITMAP` anomalies.

### FILE: `sources/graphics/mesa/src/glx/pixelstore.c`
- **Purpose:** Implements `glPixelStoref/i` in indirect mode with local state tracking and selective server forwarding.
- **Important symbols/config:** `send_PixelStore`, validation for non-negative sizes and legal alignment `{1,2,4,8}`, special server-forwarded case `GL_PACK_INVERT_MESA`.
- **Dependencies:** `glx_context`, `__GLXattribute` storePack/storeUnpack, rounding helper `_mesa_lroundevenf`.
- **Integration role:** Ensures pixel transfer functions use correct local state while only forwarding server-relevant, size-safe modes.
- **Risks:** Divergence between local and server state if forwarding set is incomplete for future modes.
- **Study notes:** Design intent explicitly avoids forwarding modes that change transfer sizes to keep client packing logic authoritative.

### FILE: `sources/graphics/mesa/src/glx/query_renderer.c`
- **Purpose:** GLX_MESA_query_renderer API wrappers.
- **Important symbols/config:** `__glXQueryRendererInteger`, `__glXQueryRendererString`, public `glXQuery*Renderer*` entrypoints, supported-attribute switch determining value count.
- **Dependencies:** `glx_screen` vtable callbacks, current-context access, `GetGLXScreenConfigs`.
- **Integration role:** Bridges app-facing query APIs to backend driver/screen hooks with basic argument validation.
- **Risks:** Attribute whitelist is strict; unsupported attrs return failure even if backend could theoretically answer.
- **Study notes:** Current model assumes `renderer == 0` only; multi-renderer selection is not implemented.

### FILE: `sources/graphics/mesa/src/glx/render2.c`
- **Purpose:** Indirect render command implementations for non-pixel variable-size operations and `glEnable/glDisable`.
- **Important symbols/config:** `__indirect_glMap1*` / `Map2*` with small-vs-large command split, stride/order validation, temporary repacking buffers, client-array capability remap in `glEnable/Disable`.
- **Dependencies:** `packrender.h`, `indirect_size.h`, map packing helpers (`__glFillMap*`), large-command send helper.
- **Integration role:** Encodes evaluator/map commands and routes client-array caps to local client-state APIs instead of server `Enable/Disable`.
- **Risks:** Buffer allocation/repacking branches are error-prone; wrong size math or stride assumptions can corrupt transmitted data.
- **Study notes:** Compare opcode packing order differences (`Map1d` vs `Map1f`, `Map2d` vs `Map2f`) when troubleshooting protocol captures.

### FILE: `sources/graphics/mesa/src/glx/renderpix.c`
- **Purpose:** Helper for sending large pixel/image payloads in indirect mode.
- **Important symbols/config:** `__glXSendLargeImage` allocates temp buffer, applies `__glFillImage`, copies default modes when source is NULL, sends via `__glXSendLargeCommand`.
- **Dependencies:** `pixel.c` transform logic, default pixel-store template, GLX large-command transport.
- **Integration role:** Shared utility for image-related commands that exceed small render buffer constraints.
- **Risks:** Always allocates `compsize` buffer even when src is NULL (explicit TODO), increasing memory pressure.
- **Study notes:** If optimizing memory behavior, this function is the first candidate.

### FILE: `sources/graphics/mesa/src/glx/single2.c`
- **Purpose:** Large set of indirect single-request APIs: queries, mode switches, flush/finish, string retrieval, pointer queries, texture residency.
- **Important symbols/config:** transpose helpers, `RemapTransposeEnum`, `get_client_data` local overrides, `__indirect_glGet*v`, `__indirect_glGetString` cache/version munging, `__indirect_glIsEnabled`, `__indirect_glAreTexturesResident` via XCB.
- **Dependencies:** `packsingle.h`, array-state APIs, Xlib/XCB, extension filtering (`__glXCalculateUsableGLExtensions`), dispatch macros.
- **Integration role:** Central “query path” that reconciles server legality checks with local client-maintained state values.
- **Risks:** Complex mixed local/remote semantics can drift; reply-size assumptions and type casts (`GLintptr` conversions) are subtle.
- **Study notes:** This file is key for correctness of `glGet*` and should be paired with client-state mutation sites during audits.

### FILE: `sources/graphics/mesa/src/glx/vertarr.c`
- **Purpose:** Vertex-array compatibility glue and `glInterleavedArrays` implementation.
- **Important symbols/config:** EXT bridge functions ignoring legacy `count`, interleaved format descriptor table (`modes[14][4]`), stride/offset computation, state reset via `__glXArrayDisableAll`.
- **Dependencies:** array enable/pointer functions from indirect path and client state object.
- **Integration role:** Normalizes legacy and interleaved APIs into canonical per-array state updates used by draw paths.
- **Risks:** Format table/offset errors would misinterpret user vertex data; disabling all arrays may have surprising side effects if assumptions change.
- **Study notes:** Validate each GL interleaved enum mapping against spec when modifying table entries.

### FILE: `sources/graphics/mesa/src/glx/xfont.c`
- **Purpose:** Client-side `glXUseXFont` implementation for direct-rendering builds.
- **Important symbols/config:** `fill_bitmap`, `isvalid`, `DRI_glXUseXFont`; saves/restores unpack pixel store modes, generates display lists with `glBitmap`.
- **Dependencies:** X11 font/pixmap/image APIs, GL dispatch table macros, direct-rendering context.
- **Integration role:** Converts X font glyphs into OpenGL bitmap display lists without server-side GLX font helper.
- **Risks:** Heavy per-glyph X roundtrips and temporary objects; relies on careful pixel-store state restoration to avoid global GL side effects.
- **Study notes:** Good example of explicit state save/restore discipline around legacy fixed-function APIs.

