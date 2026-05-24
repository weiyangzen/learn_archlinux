# Research: sources/gaming/mangohud/src/gl/gl_renderer.cpp

Source group: `group-017904-5f55a4416a3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/mangohud/src/gl/gl.h`
- **Purpose:** C ABI declarations for the GLX/EGL entry points MangoHud intercepts/forwards.
- **Important symbols/config:** Declares `glX*` swap/context/proc APIs, `egl*` display/swap/context APIs, and Mesa/OML-specific calls (`glXSwapBuffersMscOML`, `glXQueryDrawable` usage path).
- **Dependencies:** Relies on GLX/EGL ABI signatures and fixed-width integer types (`int64_t`, `intptr_t`) from included headers elsewhere.
- **Integration role:** Shared header between shim/injection code and wrappers to keep symbol signatures consistent.
- **Risks:** Uses `void*` for strongly-typed GL handles; easy to misuse if call signatures drift from platform headers.
- **Study notes:** Treat as boundary contract: if a hook crashes at call-site, verify this file’s prototypes first.

## `sources/gaming/mangohud/src/gl/gl_hud.cpp`
- **Purpose:** Owns OpenGL HUD lifecycle: config init, ImGui context creation, per-frame rendering, shutdown.
- **Important symbols/config:** `imgui_init/create/render/shutdown`, globals like `sw_stats`, `vendorID`, `params`, `imgui_contexts`, blacklist checks, notifier thread, font rebuild on `font_params_hash` change.
- **Dependencies:** ImGui/ImPlot, `glad`, MangoHud overlay/config/notify/blacklist/system-info subsystems, custom GL renderer backend (`ImGui_ImplOpenGL3_*`).
- **Integration role:** Core bridge between injected GL hook paths and overlay drawing logic; called from EGL/GLX swap hooks.
- **Risks:** Heavy global mutable state and one-time flags (`inited`, `cfg_inited`) can be fragile with multiple contexts/threads. Vendor detection is heuristic string-matching. Early return on `"zink"` avoids double-overlay but can skip expected behavior.
- **Study notes:** Follow call order from hook: `imgui_create` once/context, `imgui_render` each swap, `imgui_shutdown` on context destroy.

## `sources/gaming/mangohud/src/gl/gl_hud.h`
- **Purpose:** Public interface for GL HUD lifecycle and WSI type tagging.
- **Important symbols/config:** `enum gl_wsi { UNKNOWN, GLX, EGL }`, declarations for `imgui_*` functions.
- **Dependencies:** `overlay.h` and `gl_renderer.h` for params/context types.
- **Integration role:** Minimal API consumed by `inject_glx.cpp` and `inject_egl.cpp`.
- **Risks:** Small surface area; primary risk is enum/API drift vs implementation.
- **Study notes:** This is the stable hook-to-HUD contract.

## `sources/gaming/mangohud/src/gl/gl_renderer.cpp`
- **Purpose:** MangoHud-local ImGui OpenGL renderer backend (derived from `imgui_impl_opengl3`) with context-aware state management.
- **Important symbols/config:** `gl_context` object usage, `g_GlslVersionString`, `g_GlVersion`, `g_IsGLES`, shader source selection by GLSL version, font texture lifecycle, full GL state backup/restore in `RenderDrawData`.
- **Dependencies:** ImGui draw structures, `glad` function pointers, `overlay_params params` (notably `gl_bind_framebuffer`, `gl_dont_flip`), `spdlog`.
- **Integration role:** Called by HUD code each frame; encapsulates shader/buffer setup and draw submission independent of app renderer.
- **Risks:** Global backend state (`g_current_ctx`, version flags) can be sensitive with rapid context switching. Shader compile/link failures are logged but runtime fallback is limited.
- **Study notes:** Key behavior knobs are framebuffer binding and Y-flip handling (`gl_dont_flip`, clip origin).

## `sources/gaming/mangohud/src/gl/gl_renderer.h`
- **Purpose:** Declares GL renderer backend API and per-context resource struct.
- **Important symbols/config:** `struct gl_context` stores shader handles, buffer handles, font texture, attribute/uniform locations, `swap_interval_set`.
- **Dependencies:** `glad/glad.h`, ImGui backend API macros/types.
- **Integration role:** Shared type between injectors, HUD layer, and renderer implementation.
- **Risks:** POD-like struct is mutable from multiple code paths; no internal synchronization.
- **Study notes:** `gl_context` lifetime is managed externally in injector maps keyed by native GL context pointer.

## `sources/gaming/mangohud/src/gl/glad.c`
- **Purpose:** Generated OpenGL/GLES loader and extension resolver (GLAD 0.1.33) used to resolve runtime function pointers.
- **Important symbols/config:** `gladLoadGL`, `gladLoadGLES2Loader`, per-version loaders, global `GLVersion`, extension flags (`GLAD_GL_ARB_clip_control`, `GLAD_GL_EXT_clip_control`), platform-specific library open/close.
- **Dependencies:** `dlopen/dlsym` (Unix), `LoadLibrary/GetProcAddress` (Windows), GLX/WGL proc-address paths.
- **Integration role:** Enables MangoHud renderer to call modern GL/GLES functions safely across drivers.
- **Risks:** Auto-generated large surface; regeneration/version mismatch can silently change available symbols. Runtime load depends on presence of expected lib names (`libGL.so.1`, etc.).
- **Study notes:** Usually treat as generated artifact; investigate only when function resolution fails or extension gating misbehaves.

## `sources/gaming/mangohud/src/gl/inject_egl.cpp`
- **Purpose:** EGL hook layer that intercepts swap/context/display APIs, manages MangoHud GL contexts, and renders HUD during `eglSwapBuffers`.
- **Important symbols/config:** `get_egl_proc_address`, `eglSwapBuffers` hook, `eglDestroyContext`, `eglGetProcAddress` replacement, env `MANGOHUD_EGL_SIMPLE_LOAD`, function map via `mangohud_find_egl_ptr`.
- **Dependencies:** real dlsym helpers, elfhacks symbol lookup, blacklist, HUD API, optional Wayland hook (`HAVE_WAYLAND`), FPS limiter.
- **Integration role:** Primary entry for EGL applications; injects overlay and wraps proc-address requests so app-resolved function pointers still hit hooks.
- **Risks:** Global map + global mutex simplify correctness but may add contention. Wayland detection in `eglGetDisplay` uses pointer reinterpretation + broad `try/catch`, so type assumptions are fragile.
- **Study notes:** Hook correctness depends on both direct symbol interposition and `eglGetProcAddress` remapping.

## `sources/gaming/mangohud/src/gl/inject_glx.cpp`
- **Purpose:** GLX hook layer for swap/context/swap-interval APIs; triggers HUD rendering on GLX buffer swaps.
- **Important symbols/config:** `get_glx_proc_address`, `glXSwapBuffers`, `glXSwapBuffersMscOML`, `set_swap_interval`, `glx_mesa_queryInteger`, env/config-driven size query (`gl_size_query`) and vsync override (`gl_vsync`).
- **Dependencies:** GLX/X11 loader wrappers, `glad`, HUD API, blacklist, FPS limiter, overlay params.
- **Integration role:** GLX analog of EGL injector; also proxies `glXGetProcAddress*` so extension lookups resolve to MangoHud hooks.
- **Risks:** State and context map are global. `glXSwapBuffersMscOML` limiter post-call path uses `limit(true)` again (likely unintended asymmetry vs normal swap path). Swap-interval handling intentionally avoids `SwapIntervalEXT` due to Zink/BadValue issues.
- **Study notes:** Debugging frame pacing issues should inspect `set_swap_interval` and FPS limiter toggling first.

## `sources/gaming/mangohud/src/gl/shim.c`
- **Purpose:** Front shim library that forwards GLX/EGL symbols to `libMangoHud_opengl.so`, plus `dlsym`/`dlerror` interposition to preserve hook visibility.
- **Important symbols/config:** `loadMangoHud`, env `MANGOHUD_OPENGL_LIBS`, optional adjacent-lib resolver via `dladdr1`, forwarding macros (`CREATE_FWD*`), hook table for overridden symbols, dlsym fix envs `MANGOHUD_DLSYM_RTLD_DEFAULT_FIX` / `...RTLD_NEXT_BAD_FIX`.
- **Dependencies:** dynamic loader APIs (`dlopen`, `dlsym`, `dladdr1`), custom `real_dlsym`/`real_dlerror`, optional X11 hooks.
- **Integration role:** Early interception boundary used when process loads shim; ensures both direct calls and function-pointer lookups can route to MangoHud hooks.
- **Risks:** Uses `strtok` on `getenv` buffer (mutates environment string). `dlsym` override is complex and intentionally includes experimental paths with documented crash risk (notably NVIDIA/RTLD behaviors).
- **Study notes:** If app symbol resolution breaks, inspect shim `dlsym` path and disable experimental env fixes first.

