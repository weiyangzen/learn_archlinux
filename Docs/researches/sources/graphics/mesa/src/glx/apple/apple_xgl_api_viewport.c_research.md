# Research: sources/graphics/mesa/src/glx/apple/apple_xgl_api_viewport.c

Source group: `group-021415-21272cab19e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/glx/apple/RELEASE_NOTES`
- **Purpose:** Historical behavior contract for AppleSGLX GLX-on-OpenGL.framework implementation (targeting OpenGL 2.1 era).
- **Key points/config:** Claims GLX 1.3/1.4 support with caveats, readable-drawable handling for `glXMakeContextCurrent`, `glXGetProcAddress` improvements, added GLXPixmap/Pbuffer support, and nuanced shared-context compatibility constraints.
- **Integration role:** Serves as expected-runtime semantics for the code in this directory (especially read-drawable emulation, surface/pixmap/pbuffer handling, indirect behavior).
- **Risks/study notes:** Notes state indirect-context reporting that is not truly indirect rendering; shared-context restrictions tied to CGL differences; no pbuffer clobber events by design.

## FILE: `sources/graphics/mesa/src/glx/apple/TODO`
- **Purpose:** Outstanding verification and correctness backlog.
- **Key items:** Shared-context tests, `glxcmds.c` command coverage, XError behavior for GLXPixmap APIs, pixmap depth/invalid pixmap protocol stress, `glXCopyContext` validation, extension-list accuracy parity, multithreaded create/destroy race test.
- **Integration role:** Points directly to weak assurance areas in context/pixmap/protocol/threading paths.
- **Risks/study notes:** Confirms known uncertainty in thread safety and protocol edge cases; useful map for targeted regression tests.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_cgl.c`
- **Purpose:** Runtime loader/initializer for CGL entrypoints from Apple OpenGL framework.
- **Important symbols/config:** `apple_cgl` global function-table, `apple_cgl_init()`, `apple_cgl_get_dl_handle()`, env override `OPENGL_FRAMEWORK_PATH`.
- **Dependencies:** `dlopen/dlsym`, `util/os_misc.h` (`os_get_option`), logging via `apple_glx_diagnostic`.
- **Integration role:** Foundational bootstrap; all context/pixel-format/pbuffer operations depend on this table.
- **Risks/study notes:** Hard-aborts on missing symbols or `dlopen` failure; single global `initialized` without locking (init races possible if called concurrently).

## FILE: `sources/graphics/mesa/src/glx/apple/apple_cgl.h`
- **Purpose:** CGL ABI surface for the rest of Apple GLX code.
- **Important symbols/config:** `struct apple_cgl_api` with function pointers for context, drawable, pbuffer, copy, error-string ops; extern `apple_cgl`.
- **Dependencies:** Apple OpenGL headers (`CGL*`, `OpenGL.h`, `gl.h`).
- **Integration role:** Decouples higher-level GLX logic from direct CGL symbol linkage.
- **Risks/study notes:** Signature mismatches would be catastrophic at runtime; includes legacy compatibility note for Tiger types.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_glapi.c`
- **Purpose:** Builds a patched GL dispatch table layered over OpenGL.framework functions.
- **Important symbols/config:** `__ogl_framework_api`, `__applegl_api`, `_apple_glapi_create_table()`, patches for `ReadPixels`, `CopyPixels`, `DrawBuffers`/`DrawBuffer`, `Viewport`.
- **Dependencies:** Mesa `glapi`/`dispatch`, Apple wrappers in `apple_xgl_api_*`, CGL dl handle.
- **Integration role:** Central hook enabling GLX-semantics emulation without rewriting full GL stack.
- **Risks/study notes:** Uses `assert` for critical allocation/table-creation assumptions; patching correctness is high-impact.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_glx.c`
- **Purpose:** GLX-side process/display initialization, AppleDRI event hookup, swap/wait helpers.
- **Important symbols/config:** `apple_init_glx()`, `apple_glx_get_client_id()`, `surface_notify_handler`, `apple_glx_swap_buffers()`, `apple_glx_waitx()`, `dri_event_base`.
- **Dependencies:** AppleDRI extension calls, Xplugin (`xp_*`), pthread IDs, CGL flush.
- **Integration role:** Entry point wiring display extension state to context/surface lifecycle.
- **Risks/study notes:** Global init/event-base not per-display; error handling often `abort`; remote/indirect semantics depend on broader stack behavior.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_glx.h`
- **Purpose:** Public interface for Apple GLX core module.
- **Important symbols/config:** init/client-id/event-base, swap/wait, dispatch install, viewport/scissor helper.
- **Dependencies:** `GL/gl.h`, `Xlib`, `Xplugin`, logging header.
- **Integration role:** Connects GLX client core to Apple-specific implementation units.
- **Risks/study notes:** API assumes opaque context pointers and external lifetime discipline.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_glx_context.c`
- **Purpose:** Context lifecycle/current-binding logic and surface-change reconciliation.
- **Important symbols/config:** `apple_glx_create_context`, `destroy_context`, `make_current_context`, `copy_context`, `context_update`, `context_surface_changed`; global `context_list` + `context_lock`.
- **Dependencies:** CGL API, drawable manager, surface create/destroy paths, Xplugin update calls, GL flush.
- **Integration role:** Core state machine linking GLX contexts to drawable objects and X/Apple surface events.
- **Risks/study notes:** Complex ref/lifetime interactions; deadlock avoidance comments indicate fragile lock ordering; partial cross-thread update via `need_update` flag can hide races.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_glx_context.h`
- **Purpose:** Context struct and function contract.
- **Important symbols/config:** `struct apple_glx_context` fields (`context_obj`, drawable, threading flags, `last_surface_window`, linked-list links); API prototypes.
- **Dependencies:** CGL/OpenGL, GLX/Xlib, Xplugin, drawable header.
- **Integration role:** Shared type contract across context/drawable/surface/dispatch wrappers.
- **Risks/study notes:** Includes workaround macro renames for OS X header conflicts; `made_current`/`is_current` semantics are subtle and must stay consistent.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_glx_drawable.c`
- **Purpose:** Global drawable registry with refcounting, locking, lookup, and deferred destruction.
- **Important symbols/config:** `drawables_list`, recursive per-drawable mutex, `apple_glx_drawable_create/find/.../destroy_by_type`, `garbage_collect_drawables`.
- **Dependencies:** Xlib geometry/error handling, callbacks from surface/pixmap/pbuffer modules, pthreads.
- **Integration role:** Shared ownership backbone for all GLX drawable kinds.
- **Risks/study notes:** Manual lock/reference protocol is intricate; recursive-mutex and repeated unlock loop are brittle; GC depends on X errors (`BadWindow`) side effects.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_glx_drawable.h`
- **Purpose:** Drawable type system and cross-module API.
- **Important symbols/config:** enums for surface/pbuffer/pixmap and lookup flags; unions for type-specific payload; callback vtable; public create/query/destroy APIs.
- **Dependencies:** Context header first (explicit workaround), GLX/Xplugin, pthread.
- **Integration role:** Defines polymorphic drawable abstraction used by context switching and AppleDRI event handling.
- **Risks/study notes:** Tight coupling between struct layout and callback behavior; reference-count invariants are critical.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_glx_log.c`
- **Purpose:** Logging bridge to Apple ASL plus debug stream metadata.
- **Important symbols/config:** `apple_glx_log_init`, `_apple_glx_log`, `_apple_glx_vlog`, thread ID capture compatibility logic.
- **Dependencies:** `asl`, pthread APIs, Mesa `DebugMessageF`.
- **Integration role:** Unified diagnostics path used throughout Apple GLX code.
- **Risks/study notes:** Uses deprecated ASL ecosystem (historically valid but legacy); assumes `asl_open` availability.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_glx_log.h`
- **Purpose:** Logging API/macros.
- **Important symbols/config:** `apple_glx_log`, `apple_glx_vlog`, `apple_glx_diagnostic` aliasing debug-level logs.
- **Dependencies:** ASL headers, `__printflike` annotations.
- **Integration role:** Low-friction instrumentation wrapper across modules.
- **Risks/study notes:** Transitional macro (`apple_glx_diagnostic`) signals unfinished cleanup.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_glx_pbuffer.c`
- **Purpose:** GLXPbuffer creation, binding, query, and event-mask management via CGL pbuffers.
- **Important symbols/config:** callbacks (`pbuffer_make_current/destroy`), `apple_glx_pbuffer_create/destroy/query/set_event_mask/get_event_mask`, internal `get_max_size`.
- **Dependencies:** drawable registry, CGL pbuffer APIs, GLX config (`fbconfigID`), OpenGL `GL_MAX_VIEWPORT_DIMS`.
- **Integration role:** Implements offscreen drawable path conforming to GLX APIs over Apple primitives.
- **Risks/study notes:** Uses dummy 1x1 X pixmap as persistent XID; `get_max_size` may create transient context (error-heavy path); TODO/tests mention this area.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_glx_pixmap.c`
- **Purpose:** GLXPixmap support using AppleDRI pixmap shared memory + offscreen CGL context.
- **Important symbols/config:** callbacks (`pixmap_make_current/destroy`), `apple_glx_pixmap_create/destroy/query`.
- **Dependencies:** AppleDRI pixmap create/destroy RPC, POSIX shm/mmap, CGL offscreen rendering, visual-to-pixelformat conversion.
- **Integration role:** Mixed X11/OpenGL pixmap interop path.
- **Risks/study notes:** Heavy resource choreography (`shm_open`, `mmap`, fd, unlink); cleanup ordering/error paths are complex and leak-prone if invariants break.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_glx_surface.c`
- **Purpose:** Window/surface drawable implementation backed by Xplugin surfaces.
- **Important symbols/config:** `surface_make_current`, `surface_destroy`, `apple_glx_surface_create/destroy`, `pending_destroy`, viewport/scissor sync from `XGetGeometry`.
- **Dependencies:** AppleDRI create/destroy surface, Xplugin `xp_attach/import/destroy`, drawable registry.
- **Integration role:** Primary on-screen rendering attachment path for contexts.
- **Risks/study notes:** `pending_destroy` defers actual cleanup to context-update timing; asynchronous server notifications can race with local state.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_visual.c`
- **Purpose:** Translates `glx_config` into CGL pixel format attributes.
- **Important symbols/config:** `apple_visual_create_pfobj`, env/debug toggles `LIBGL_PROFILE_CORE`, `LIBGL_ALWAYS_SOFTWARE`, `LIBGL_ALLOW_SOFTWARE`, optional core-profile fallback logic.
- **Dependencies:** CGL pixel format APIs, Mesa debug option helpers, GLX config structure.
- **Integration role:** Determines renderer/profile/depth/stencil/MSAA/stereo choices for context creation paths.
- **Risks/study notes:** Aborts on selection failure/no match; attribute construction must stay aligned with GLX mode semantics.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_visual.h`
- **Purpose:** Header for pixel-format creation helper.
- **Important symbols/config:** `apple_visual_create_pfobj(...)` prototype.
- **Dependencies:** CGL types, `glxconfig.h`.
- **Integration role:** Shared by context and pixmap setup code.
- **Risks/study notes:** Single function has broad impact; wrong config mapping propagates everywhere.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_xgl_api.h`
- **Purpose:** Declares OpenGL wrapper entrypoints used to patch dispatch.
- **Important symbols/config:** wrappers for read/copy, draw buffer(s), viewport.
- **Dependencies:** GL types (`GLint`, `GLenum`, etc.).
- **Integration role:** Contract between `apple_glapi.c` patching and wrapper implementations.
- **Risks/study notes:** Include guard appears malformed (`#ifndef` without matching `#define`), though may still compile depending on inclusion patterns.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_xgl_api_read.c`
- **Purpose:** Emulates GLX readable-drawable semantics for `glReadPixels`/`glCopyPixels`.
- **Important symbols/config:** `SetRead`/`UnsetRead` swap current drawable to `currentReadable` via `apple_glx_make_current_context`.
- **Dependencies:** GLX current-context internals (`glxclient.h`), patched GL dispatch table (`__ogl_framework_api`).
- **Integration role:** Implements key GLX 1.3 behavior promised in release notes.
- **Risks/study notes:** Relies on context rebind for each call; failure paths try restore but can still leave unexpected state.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_xgl_api_stereo.c`
- **Purpose:** Stereo compatibility wrappers for draw-buffer APIs.
- **Important symbols/config:** `__applegl_glDrawBuffer`, `__applegl_glDrawBuffers`; remaps `GL_BACK/GL_FRONT` to left/right pairs when stereo context detected.
- **Dependencies:** GLX current context (`dummyContext`, `driContext`), `apple_glx_context_uses_stereo`, dispatch table.
- **Integration role:** Corrects platform-specific stereo behavior differences.
- **Risks/study notes:** Contains probable bug: `GL_FRONT` branch sets `have_back` instead of `have_front` in `glDrawBuffers` wrapper.

## FILE: `sources/graphics/mesa/src/glx/apple/apple_xgl_api_viewport.c`
- **Purpose:** Viewport wrapper that triggers context maintenance before actual GL call.
- **Important symbols/config:** `__applegl_glViewport` calls `apple_glx_context_update` then forwards.
- **Dependencies:** GLX current context/display retrieval, dispatch table.
- **Integration role:** Key hook for deferred surface-update/pending-destroy processing.
- **Risks/study notes:** Correctness depends on viewport being called often enough to flush deferred work.

## FILE: `sources/graphics/mesa/src/glx/apple/appledri.c`
- **Purpose:** Xlib client-side protocol implementation for Apple-DRI extension.
- **Important symbols/config:** query/auth/create/destroy/swap/pixmap APIs; extension hooks; `wire_to_event` dispatch to registered surface notify handler.
- **Dependencies:** Xlib internals (`Xlibint.h`, `Xext`), protocol structs in `appledristr.h`.
- **Integration role:** Transport layer between GLX client code and XQuartz/X server AppleDRI services.
- **Risks/study notes:** Manual protocol marshalling is fragile; returns include some permissive/error-ambiguous behaviors (e.g., pixmap path handling branch).

## FILE: `sources/graphics/mesa/src/glx/apple/appledri.h`
- **Purpose:** Public AppleDRI constants, event/error enums, and client API declarations.
- **Important symbols/config:** opcodes (`X_AppleDRI*`), event kinds (`Changed/Destroyed`), notify-event struct, function prototypes.
- **Dependencies:** Xlib/Xfuncproto.
- **Integration role:** Shared ABI boundary for AppleDRI RPC consumers in this directory.
- **Risks/study notes:** Numeric protocol constants must match server exactly; mismatch breaks runtime interop.

## FILE: `sources/graphics/mesa/src/glx/apple/appledristr.h`
- **Purpose:** Wire-level request/reply/event struct definitions for AppleDRI extension.
- **Important symbols/config:** `APPLEDRINAME`, version constants, packed X protocol structs (`xAppleDRI*Req/Reply/Event`).
- **Dependencies:** `appledri.h` and X11 protocol scalar types/macros.
- **Integration role:** Used by `appledri.c` to construct and decode extension messages.
- **Risks/study notes:** Struct layout/size macros are correctness-critical; typo-level mistakes can cause silent protocol corruption.

## FILE: `sources/graphics/mesa/src/glx/apple/glx_empty.c`
- **Purpose:** Stub implementations for unsupported GLX extension entrypoints.
- **Important symbols/config:** Swap-control/video-sync/OML/MESA/SGIX placeholders returning neutral values or `GLX_BAD_CONTEXT`.
- **Dependencies:** GLX client headers/extensions/types.
- **Integration role:** Provides symbols to satisfy ABI while signaling non-support.
- **Risks/study notes:** Callers may misinterpret success-like default returns (e.g., `0`), so behavior documentation is important.

## FILE: `sources/graphics/mesa/src/glx/apple/meson.build`
- **Purpose:** Build definition for static `glxapple` library.
- **Important symbols/config:** `files_libappleglx` source list; conditional `Xplugin` library lookup when `with_dri_platform == 'apple'`; hidden symbol visibility; `build_by_default: false`.
- **Dependencies:** Meson include dirs and deps (`dep_xext`, optional `dep_xplugin`, generated `main_dispatch_h`).
- **Integration role:** Wires this Apple backend into Mesa’s build graph as optional/static component.
- **Risks/study notes:** Disabled-by-default build can let regressions slip unless explicitly built/tested; source-list drift risk if new files are added but not listed.

