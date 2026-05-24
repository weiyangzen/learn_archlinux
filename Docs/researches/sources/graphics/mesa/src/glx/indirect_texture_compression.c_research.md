# Research: sources/graphics/mesa/src/glx/indirect_texture_compression.c

Source group: `group-021413-ba3d7b461e41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/glx/glxcmds.c`
- **Purpose:** Main client-side GLX API implementation: context lifecycle, drawable tracking, config/visual selection, swap control/sync extensions, and GLX proc lookup table.
- **Important symbols/configuration:** `CreateContext`, `glXCreateContext`, `glXCreateNewContext`, `glXDestroyContext`, `glXSwapBuffers`, `choose_fbconfig`, `fbconfigs_compatible`, `fbconfig_compare`, `GLX_functions[]`; heavy `#if` split for `GLX_DIRECT_RENDERING`, `GLX_USE_APPLEGL`, `GLX_USE_WINDOWSGL`.
- **Dependencies:** `glxclient.h` core structs (`glx_context`, `glx_screen`, `glx_display`), `glxconfig` helpers, hash tables (`__glxHash*`), Xlib/XCB GLX protocol, DRI hooks (`driScreen.*`, `dri_interop_*`).
- **Integration role:** Central dispatch layer connecting public `glX*` entry points to either direct DRI paths or indirect protocol paths; also owns per-display drawable hash bookkeeping (`glXDrawHash`, `drawHash` lookups).
- **Risks:** Complex compile-time matrix can hide platform-specific regressions; drawable/context lifetime depends on deferred destruction when current; FBConfig sorting notes acknowledge spec-approximation behavior; several extension paths silently no-op when drawable/context state is stale.
- **Study notes:** Start here for behavior, then trace into `glxext.c` (`__glXInitialize`) and `indirect_glx.c`/DRI screen vtables to understand which backend a call actually takes.

### FILE: `sources/graphics/mesa/src/glx/glxconfig.c`
- **Purpose:** Utility layer for `struct glx_config`: attribute query, list allocation/destruction, lookup by visual or FBConfig ID.
- **Important symbols/configuration:** `glx_config_get`, `glx_config_create_list`, `glx_config_destroy_list`, `glx_config_find_visual`, `glx_config_find_fbconfig`.
- **Dependencies:** GLX attribute enums from `<GL/glx.h>` and field layout from `glxconfig.h`.
- **Integration role:** Used broadly by `glxcmds.c` and `glxext.c` to interpret server visual/FBConfig data and serve API queries like `glXGetConfig` / `glXGetFBConfigAttrib`.
- **Risks:** Hardcoded pbuffer width/height values (`4096`) are policy assumptions; attribute switch must track new extensions or it returns `GLX_BAD_ATTRIBUTE`.
- **Study notes:** Good reference for exact attribute-to-field mapping semantics expected by legacy GLX apps.

### FILE: `sources/graphics/mesa/src/glx/glxconfig.h`
- **Purpose:** Canonical definition of `struct glx_config` and related helper prototypes.
- **Important symbols/configuration:** `struct glx_config` fields for buffer formats, visual identity, FBConfig capabilities, multisample, pbuffer, texture-from-pixmap, sRGB, float components.
- **Dependencies:** GL types (`GLint`, `GLuint`) and GLX enum contracts.
- **Integration role:** Shared data model across config parsing (`glxext.c`), selection (`glxcmds.c`), and query (`glxconfig.c`).
- **Risks:** Struct growth/field semantics are ABI-sensitive internally across GLX client sources; mismatched defaults can change visual selection outcomes.
- **Study notes:** Keep this open while reading config parsing/sorting code; it anchors field meaning.

### FILE: `sources/graphics/mesa/src/glx/glxcurrent.c`
- **Purpose:** Thread-local current-context management and `glXMake*Current` logic.
- **Important symbols/configuration:** `dummyContext`, `__glX_tls_Context`, `__glXSetCurrentContext`, `MakeContextCurrent`, global mutex `__glXmutex`.
- **Dependencies:** Context vtable callbacks (`bind`, `unbind`, `destroy`), GL API dispatch reset (`_mesa_glapi_set_dispatch/context`) in direct builds.
- **Integration role:** Enforces GLX currentness rules (including BadAccess for cross-thread current contexts), performs unbind/rebind transitions, and handles deferred destroy when xid already cleared.
- **Risks:** Ordering is subtle: old context is unbound before attempting new bind; bind failure leaves null context current; misuse around `xid == None` paths can leak or prematurely free.
- **Study notes:** Pair with `glXDestroyContext` in `glxcmds.c` to understand deferred deletion behavior.

### FILE: `sources/graphics/mesa/src/glx/glxext.c`
- **Purpose:** GLX extension bootstrap per display/screen: initialization, protocol event wiring, screen driver selection, cleanup, and low-level command transport helpers.
- **Important symbols/configuration:** `__glXInitialize`, `AllocAndFetchScreenConfigs`, `bind_extensions`, `__glXSetupForCommand`, `__glXFlushRenderBuffer`, `__glXSendLargeCommand`.
- **Dependencies:** Xlib extension plumbing (`XInitExtension`, `XESet*`), XCB GLX requests, DRI3/DRI SW/indirect/apple screen constructors, loader options (`LIBGL_ALWAYS_*`, `MESA_LOADER_DRIVER_OVERRIDE`, kopper flags).
- **Integration role:** Single gateway that populates `glx_display` and `glx_screen` objects consumed by nearly all other GLX client code; decides direct vs indirect backend availability.
- **Risks:** Driver-selection fallback logic is complex and env-sensitive; partial init failure paths must tear down hashes/sets correctly; event conversion depends on drawable hash state.
- **Study notes:** This is the lifecycle spine of client GLX. Read alongside `glxextensions.c` for extension enablement and `glxcmds.c` for API use.

### FILE: `sources/graphics/mesa/src/glx/glxextensions.c`
- **Purpose:** Extension capability model: parse server/client strings, track bitsets, apply direct-rendering constraints and overrides, generate effective extension strings.
- **Important symbols/configuration:** `known_glx_extensions[]`, `known_gl_extensions[]`, `__glXCalculateUsableExtensions`, `__glXCalculateUsableGLExtensions`, `__glXParseExtensionOverride`.
- **Dependencies:** Bit enums from `glxextensions.h`, per-screen fields (`direct_support`, force enable/disable masks), driver config overrides (driconf).
- **Integration role:** Produces `psc->effectiveGLXexts` and context GL extension bits that gate many runtime paths (swap control tear, indirect feature exposure, etc.).
- **Risks:** Name-table drift causes silent extension mismatch; override parsing is permissive and can expose unsupported paths; direct-only/client-only semantics require careful maintenance.
- **Study notes:** Best place to verify why a GLX/GL extension appears or not in exposed strings.

### FILE: `sources/graphics/mesa/src/glx/glxextensions.h`
- **Purpose:** Shared enum/bit definitions for GLX and GL extension tracking plus public helper prototypes.
- **Important symbols/configuration:** `*_bit` enums, `__GLX_EXT_BYTES`, `__GL_EXT_BYTES`, alias bit definitions, `GLX_ALIAS` macros.
- **Dependencies:** Consumers across GLX client sources.
- **Integration role:** Defines the stable bit positions used by extension tables and runtime checks.
- **Risks:** Reordering bits is high-impact; alias correctness is critical to avoid duplicate/incorrect extension behavior.
- **Study notes:** Treat as a contract file; verify any new extension support updates both this header and `known_*_extensions` tables.

### FILE: `sources/graphics/mesa/src/glx/glxglvnd.c`
- **Purpose:** Mesa GLX vendor entrypoint for libglvnd ABI integration.
- **Important symbols/configuration:** `__glx_Main`, `FindGLXFunction`, `__glXGLVNDGetDispatchAddress`, `__glXGLVNDSetDispatchIndex`.
- **Dependencies:** `glvnd/libglxabi.h`, generated dispatch symbol arrays (`__glXDispatch*`), `glXGetProcAddressARB`.
- **Integration role:** Registers vendor callbacks so libglvnd can route GLX calls to Mesa and patch dispatch indices.
- **Risks:** `bsearch` assumes sorted `__glXDispatchTableStrings`; unsupported-function path returns `DI_FUNCTION_COUNT` sentinel and must stay consistent.
- **Study notes:** Minimal logic but critical ABI boundary; changes here affect system-wide multi-vendor GLX dispatch.

### FILE: `sources/graphics/mesa/src/glx/glxglvnd.h`
- **Purpose:** Declarations shared by GLVND integration sources.
- **Important symbols/configuration:** externs for `__glXGLVNDAPIExports`, dispatch counts/tables/indices.
- **Dependencies:** Types from libglvnd ABI headers.
- **Integration role:** Connects generated dispatch tables with runtime GLVND hooks.
- **Risks:** Type/signature mismatches break vendor handoff at link/runtime.
- **Study notes:** Mostly glue; inspect generated dispatch source when debugging function-index mismatches.

### FILE: `sources/graphics/mesa/src/glx/glxglvnddispatchfuncs.h`
- **Purpose:** Inline helper wrappers for libglvnd vendor mapping operations.
- **Important symbols/configuration:** `AddFBConfigMapping`, `AddDrawableMapping`, `AddContextMapping`, `GetDispatchFrom*`.
- **Dependencies:** `__glXGLVNDAPIExports` function table from libglvnd.
- **Integration role:** Centralizes vendor map add/remove/query calls used by GLX dispatch wrappers.
- **Risks:** Partial mapping failures require rollback (`AddFBConfigsMapping` handles this); incorrect mapping leads to wrong-vendor dispatch.
- **Study notes:** Helpful for tracing “which vendor handles this object” bugs.

### FILE: `sources/graphics/mesa/src/glx/glxhash.c`
- **Purpose:** Small fixed-size hash table utility for key→pointer mapping used in GLX object tracking.
- **Important symbols/configuration:** `HASH_SIZE 512`, `HashHash`, `HashFind` (move-to-front), public `__glxHash*` API.
- **Dependencies:** Standard libc; used by GLX display draw/context maps.
- **Integration role:** Backing store for drawable/context lookup tables (`drawHash`, `glXDrawHash`, etc.).
- **Risks:** Not internally thread-safe; fixed size can degrade under high load; uses magic checks but no locking semantics.
- **Study notes:** Move-to-front optimization explains lookup/hit behavior under repeated access patterns.

### FILE: `sources/graphics/mesa/src/glx/glxhash.h`
- **Purpose:** Public interface for the GLX hash helper.
- **Important symbols/configuration:** `__glxHashTable` opaque type and CRUD/iteration API.
- **Dependencies:** Included where GLX maps are managed.
- **Integration role:** Abstracts hash internals from GLX command/bootstrap code.
- **Risks:** API does not encode ownership of stored values; callers must free payloads correctly.
- **Study notes:** Iteration via `__glxHashFirst`/`__glxHashNext` uses internal cursor state (not reentrant).

### FILE: `sources/graphics/mesa/src/glx/indirect_glx.c`
- **Purpose:** Indirect-rendering backend implementation for GLX contexts/screens.
- **Important symbols/configuration:** `indirect_create_context_attribs`, `SendMakeCurrentRequest`, `indirect_bind_context`, `indirect_context_vtable`, global `IndirectAPI`.
- **Dependencies:** GLX protocol requests, indirect GL API table creation (`__glXNewIndirectAPI`), vertex-array client state init.
- **Integration role:** Provides fallback/context path when direct DRI is unavailable or disabled; plugs into `glx_screen` vtable from `glxext.c`.
- **Risks:** Indirect contexts intentionally limited (compat profile, GL 1.x constraints); sharing with direct contexts disallowed; bind-time lazy init of array state is order-sensitive.
- **Study notes:** Key file for legacy X11 remote GLX behavior and protocol-based rendering semantics.

### FILE: `sources/graphics/mesa/src/glx/indirect_init.h`
- **Purpose:** Declaration header for constructing indirect GL API dispatch table.
- **Important symbols/configuration:** `__glXNewIndirectAPI`.
- **Dependencies:** `glxclient.h`.
- **Integration role:** Small interface point between generated/indirect API init code and `indirect_glx.c`.
- **Risks:** Low; signature drift would break indirect dispatch setup.
- **Study notes:** Minimal, but useful to locate indirect API table origin.

### FILE: `sources/graphics/mesa/src/glx/indirect_texture_compression.c`
- **Purpose:** GLX protocol marshalling for texture-compression commands in indirect mode.
- **Important symbols/configuration:** `__indirect_glCompressedTex*`, `__indirect_glGetCompressedTexImage`, shared helpers `CompressedTexImage1D2D`, `CompressedTexSubImage1D2D`.
- **Dependencies:** GLX packing macros (`packrender.h`, `packsingle.h`), large-command transport (`__glXSendLargeCommand`).
- **Integration role:** Implements extension functionality over wire protocol where direct driver calls are unavailable.
- **Risks:** Command-size/path split (small vs large) must stay exact; proxy-target special cases set payload size zero and are easy to regress.
- **Study notes:** Good exemplar of GLX Render vs RenderLarge packing patterns.

### FILE: `sources/graphics/mesa/src/glx/indirect_transpose_matrix.c`
- **Purpose:** Client-side implementation of transpose-matrix entry points for indirect contexts by transposing then calling existing matrix ops.
- **Important symbols/configuration:** `TransposeMatrixf/d`, `__indirect_glLoadTransposeMatrix*`, `__indirect_glMultTransposeMatrix*`.
- **Dependencies:** Indirect matrix functions (`__indirect_glLoadMatrix*`, `__indirect_glMultMatrix*`).
- **Integration role:** Compatibility helper for extensions/core APIs without dedicated server opcode reliance.
- **Risks:** Very low; straightforward data transform.
- **Study notes:** Confirms some GL entry points are emulated client-side in indirect mode.

### FILE: `sources/graphics/mesa/src/glx/indirect_vertex_array.c`
- **Purpose:** Indirect-mode vertex array state tracking and DrawArrays/DrawElements protocol emission (fallback immediate mode vs old array protocol).
- **Important symbols/configuration:** `__glXInitVertexArrayState`, `fill_array_info_cache`, `emit_DrawArrays_none/old`, `emit_DrawElements_none/old`, pointer setters (`__indirect_gl*Pointer`), array enable/stack APIs.
- **Dependencies:** Context client-state (`__GLXattribute`), extension bits (`__glExtensionBitIsEnabled`), protocol opcodes/macros, server capability queries (`glGetIntegerv`, `glGetProgramivARB`).
- **Integration role:** Core of indirect rendering correctness/performance for vertex submission; dynamically chooses best protocol the server/context can support.
- **Risks:** High complexity and many validation paths; cache invalidation correctness is critical; protocol packing and stride/type conversions are easy regression points; relies on legacy opcode tables and extension gating.
- **Study notes:** Most intricate indirect file. Read with `indirect_vertex_array_priv.h` and state structs to follow enabled-array ordering, header encoding, and push/pop behavior.

