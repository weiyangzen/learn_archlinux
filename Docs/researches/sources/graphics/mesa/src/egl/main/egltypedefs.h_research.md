# Research: sources/graphics/mesa/src/egl/main/egltypedefs.h

Source group: `group-020895-0e114aae23bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/egl/main/eglglobals.h`
- **Purpose:** Declares process-wide EGL global state (`_eglGlobal`) used by core library code.
- **Important symbols/config:**
  - Debug bitmask constants (`_EGL_DEBUG_BIT_*`) and `DebugBitFromType(EGLenum)` mapper for `EGL_DEBUG_MSG_*_KHR`.
  - `_egl_global` fields: global mutex pointer, display/device linked lists, client/platform extension strings (split under `USE_LIBGLVND`), debug callback and enabled debug types.
  - Exit-hook API: `_eglRegisterAtExit`, `_eglAddAtExitCall`.
  - `_eglPointerIsDereferenceable(void *)` validity helper.
- **Dependencies:** `util/simple_mtx.h`, `egltypedefs.h`, EGL debug enums/macros from EGL headers.
- **Integration role:** Central rendezvous header for shared singleton data consumed by multiple EGL subsystems (dispatch, extension reporting, debug output).
- **Risks:** Global mutable state requires strict locking discipline; `DebugBitFromType` relies on enum contiguity/assert; dual extension-string model can diverge between GLVND/non-GLVND builds.
- **Study notes:** Trace initialization/teardown sites of `_eglGlobal` and all writers of `debugTypesEnabled`/extension-string fields.

### `sources/graphics/mesa/src/egl/main/eglglvnd.c`
- **Purpose:** Implements Mesa EGL vendor entrypoint wiring for libglvnd.
- **Important symbols/config:**
  - `__egl_Main(...)`: ABI major-version gate, dispatch stub init, import function table setup.
  - `__eglGLVNDQueryString`: intercepts `eglQueryString(EGL_NO_DISPLAY, EGL_EXTENSIONS)` to return non-platform extension string.
  - `__eglGLVNDGetVendorString`: returns platform extensions for `__EGL_VENDOR_STRING_PLATFORM_EXTENSIONS`.
  - `__eglGLVNDGetPlatformDisplay`: maps legacy `EGL_NONE` path to `eglGetDisplay`, otherwise `eglGetPlatformDisplay`.
  - `__eglGLVNDGetProcAddress`: special-cases `eglQueryString`.
- **Dependencies:** `glvnd/libeglabi.h`, EGL core entrypoints, dispatch helpers (`egldispatchstubs.h`), `_eglGlobal` extension strings.
- **Integration role:** Bridge layer between libglvnd loader and Mesa vendor implementation.
- **Risks:** ABI mismatch hard-fails; incorrect extension-string split causes client-visible extension inconsistencies; function-pointer interposition mistakes can break loader behavior.
- **Study notes:** Verify how `ClientOnlyExtensionString`/`PlatformExtensionString` are built in main init path.

### `sources/graphics/mesa/src/egl/main/eglimage.c`
- **Purpose:** Parses `eglCreateImage*` attribute lists into `_EGLImageAttribs`.
- **Important symbols/config:**
  - Parsers per extension family:
    - `_eglParseKHRImageAttribs`
    - `_eglParseWLBindWaylandDisplayAttribs` (`#ifdef HAVE_BIND_WL_DISPLAY`)
    - `_eglParseEXTImageDmaBufImportAttribs`
    - `_eglParseEXTImageDmaBufImportModifiersAttribs`
  - `_eglParseImageAttribList`: zero-inits attrs, iterates key/value list until `EGL_NONE`, applies parsers in sequence.
  - Explicit `EGL_BAD_ATTRIBUTE` validation for dma-buf hint enum values (colorspace/range/chroma siting).
- **Dependencies:** `_EGLDisplay->Extensions` feature bits, `_eglError`, attribute storage from `eglimage.h`.
- **Integration role:** Front-door validation and normalization before driver image creation.
- **Risks:** Parser order affects final error code; unknown attrs return `EGL_BAD_PARAMETER` (except specific invalid hint values -> `EGL_BAD_ATTRIBUTE`); multi-plane field presence tracking must match downstream driver expectations.
- **Study notes:** Cross-check with image creation call sites for required-vs-optional dma-buf fields and plane-count logic.

### `sources/graphics/mesa/src/egl/main/eglimage.h`
- **Purpose:** Defines EGL image base structs and inline lifecycle/handle helpers.
- **Important symbols/config:**
  - `_egl_image_attrib_int { Value, IsPresent }` and `DMA_BUF_MAX_PLANES=4`.
  - `_egl_image_attribs`: unified parsed-attribute container for KHR image, Wayland plane, dma-buf(+modifiers), protected content.
  - `_egl_image` base resource wrapper.
  - Inline resource APIs: `_eglInitImage`, `_eglGetImage`, `_eglPutImage`, `_eglLinkImage`, `_eglUnlinkImage`, `_eglLookupImage`, `_eglGetImageHandle`.
- **Dependencies:** `_EGLResource` APIs via included display/types headers.
- **Integration role:** Shared contract between attribute parser and driver/backend image objects.
- **Risks:** Handle is raw pointer-cast (`EGLImage`), so correctness depends on resource-link checks; misusing `IsPresent` may treat unset values as defaults accidentally.
- **Study notes:** Follow `_eglCheckResource` and resource type tags to understand safety against stale handles.

### `sources/graphics/mesa/src/egl/main/egllog.c`
- **Purpose:** Implements EGL internal logging facility with env-controlled verbosity.
- **Important symbols/config:**
  - Levels: `_EGL_FATAL.._EGL_DEBUG`; default fallback `_EGL_WARNING`.
  - Global `logging` state: mutex, one-time init flag, chosen level.
  - `_eglInitLogger`: parses `EGL_LOG_LEVEL` (`fatal|warning|info|debug`), warns on invalid values.
  - `_eglLog`: format + serialize via mutex, routes to `mesa_log`, exits on fatal.
- **Dependencies:** Mesa util logging (`util/log.h`), OS env helper (`os_get_option`), threading/mutex utils.
- **Integration role:** Common diagnostics path across EGL core modules.
- **Risks:** One-time init has intentional benign race; fatal logging unconditionally `exit(1)`; truncation replaces full message with sentinel text.
- **Study notes:** Check call frequency/paths for fatal usage and whether process-exit semantics are acceptable in embedding contexts.

### `sources/graphics/mesa/src/egl/main/egllog.h`
- **Purpose:** Public internal interface for EGL logging.
- **Important symbols/config:** Level macros (`_EGL_FATAL`, `_EGL_WARNING`, `_EGL_INFO`, `_EGL_DEBUG`), `_eglGetLogLevel`, `_eglLog`.
- **Dependencies:** `egltypedefs.h`.
- **Integration role:** Lightweight include used broadly for warnings/errors/debug traces.
- **Risks:** Macro numeric ordering is coupled to filtering logic (`level > logging.level`).
- **Study notes:** Keep level ordering stable if extending levels.

### `sources/graphics/mesa/src/egl/main/eglsurface.c`
- **Purpose:** Core surface initialization, attribute parsing/query/mutation, and texture-binding validation.
- **Important symbols/config:**
  - `_eglParseSurfaceAttribList`: validates per-surface-type attrs, extension-gated HDR/protected/present-opaque/compression attrs, mutable render buffer behavior, pbuffer texture target/format match rule.
  - `_eglInitSurface`: assigns defaults, checks config compatibility, parses attrs, clamps largest pbuffer dimensions.
  - `_eglQuerySurface`: returns attribute values; includes buffer-age path requiring current context draw-surface match and driver `QueryBufferAge`.
  - `_eglSurfaceAttrib`: default mutable attrs path (`MIPMAP_LEVEL`, `MULTISAMPLE_RESOLVE`, `RENDER_BUFFER`, `SWAP_BEHAVIOR`, HDR metadata).
  - `_eglBindTexImage` / `_eglReleaseTexImage`: baseline checks; driver does actual binding work.
  - Helpers: `_eglSurfaceHasMutableRenderBuffer`, `_eglSurfaceInSharedBufferMode`.
- **Dependencies:** Display extensions/options, config bits, current context API, driver hooks, logging/error helpers.
- **Integration role:** Central policy layer enforcing EGL spec semantics before delegating to backend drivers.
- **Risks:** Attribute validation complexity is high; subtle distinction between `RequestedRenderBuffer` and `ActiveRenderBuffer` can cause state bugs; extension gating must stay aligned with spec revisions; buffer-age query depends on runtime context binding invariants.
- **Study notes:** Map each attribute to spec clauses/tests; inspect where/when `ActiveRenderBuffer` is synchronized from requested value (likely swap path).

### `sources/graphics/mesa/src/egl/main/eglsurface.h`
- **Purpose:** Defines `_EGLSurface` data model and inline resource-handle lifecycle helpers.
- **Important symbols/config:**
  - `_egl_surface` fields for dimensions, texture attrs, render buffer dual-state, swap/multisample/resolution state, partial update tracking, protected/opaque/compression/HDR metadata, native handle.
  - Rich comments document mutable-render-buffer semantics and query/context differences.
  - APIs: `_eglInitSurface`, `_eglQuerySurface`, `_eglSurfaceAttrib`, bind/release texture, mutable/shared-buffer predicates.
  - Inline link/lookup/refcount helpers mirroring other resource types.
- **Dependencies:** `_EGLResource`, display/types, context/config structs.
- **Integration role:** Shared ABI-internal contract across EGL core and drivers for surface objects.
- **Risks:** Large state surface invites partial initialization bugs if bypassing `_eglInitSurface`; raw-handle pointer model depends on robust resource checks.
- **Study notes:** Use comments here as authoritative intent when reconciling behavior in `eglsurface.c` and driver implementations.

### `sources/graphics/mesa/src/egl/main/eglsync.c`
- **Purpose:** Sync object attribute parsing, initialization, and attribute query support.
- **Important symbols/config:**
  - `_eglParseSyncAttribList`: validates type-specific attrs (`EGL_CL_EVENT_HANDLE_KHR`, `EGL_SYNC_NATIVE_FENCE_FD_ANDROID`).
  - `_eglInitSync`: base init/defaults, sets `SyncCondition` by sync type and fence-fd presence, enforces required CL event attr.
  - `_eglGetSyncAttrib`: returns type/status/condition; lazily refreshes status via driver `ClientWaitSyncKHR(..., timeout=0)`.
- **Dependencies:** current EGL state/driver interface, logging/error utilities.
- **Integration role:** Generic sync front-end logic used before and during driver sync operations.
- **Risks:** Native fence FD ownership transfer is implicit (no `dup`); status query has side-effect call into driver; unsupported attribute/type combinations return strict errors.
- **Study notes:** Audit FD lifetime/close paths in driver destroy sync routines to avoid leaks.

### `sources/graphics/mesa/src/egl/main/eglsync.h`
- **Purpose:** Declares `_EGLSync` structure and handle/refcount helpers.
- **Important symbols/config:**
  - `_egl_sync` fields: resource, `Type`, `SyncStatus`, `SyncCondition`, `CLEvent`, `SyncFd`.
  - APIs: `_eglInitSync`, `_eglGetSyncAttrib`.
  - Inline lifecycle and handle mapping helpers (`_eglLinkSync`, `_eglLookupSync`, etc.).
- **Dependencies:** display/types/resource infrastructure.
- **Integration role:** Base sync object contract shared by EGL core and drivers.
- **Risks:** Handle model again pointer-based; stale handle safety relies on `_eglCheckResource`.
- **Study notes:** Compare with image/surface helper patterns to understand uniform resource framework.

### `sources/graphics/mesa/src/egl/main/egltypedefs.h`
- **Purpose:** Central forward-declaration and type-include hub for EGL internal structs.
- **Important symbols/config:**
  - Includes public EGL headers (`egl.h`, `eglext.h`, `eglext_angle.h`, `eglmesaext.h`).
  - Forward declarations for all major internal opaque types (`_EGLDisplay`, `_EGLSurface`, `_EGLSync`, etc.).
- **Dependencies:** System EGL headers and Mesa EGL extension header availability.
- **Integration role:** Reduces include coupling and circular dependencies across EGL main module headers.
- **Risks:** Any missing/incorrect forward declaration can cascade compile failures; external header ordering matters for platform typedef visibility.
- **Study notes:** Useful first stop when untangling cross-header dependencies in `src/egl/main`.

