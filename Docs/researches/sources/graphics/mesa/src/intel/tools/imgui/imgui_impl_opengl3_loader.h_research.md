# Research: sources/graphics/mesa/src/intel/tools/imgui/imgui_impl_opengl3_loader.h

Source group: `group-021550-0504cfaae367`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/tools/imgui/imgui_impl_glfw.cpp`
- **Purpose:** Dear ImGui platform backend for GLFW: window/input/clipboard/cursor/gamepad/DPI glue, plus platform-specific behavior (Win32, X11/Wayland, Emscripten).
- **Important symbols/configuration:** `ImGui_ImplGlfw_Data`, `ImGui_ImplGlfw_Init*`, `ImGui_ImplGlfw_NewFrame`, callback entrypoints (`...MouseButtonCallback`, `...KeyCallback`, etc.), `ImGui_ImplGlfw_GetContentScaleForWindow/Monitor`, context map (`g_ContextMap`) for multi-context routing, compile-time gates like `GLFW_HAS_*`, `IMGUI_IMPL_GLFW_DISABLE_X11/WAYLAND`.
- **Dependencies:** `imgui.h`, `GLFW/glfw3.h`, native GLFW headers (`glfw3native.h`) by OS, Win32 APIs on `_WIN32`, Emscripten APIs under `__EMSCRIPTEN__`.
- **Integration role:** Supplies `io.BackendPlatform*` and `ImGuiPlatformIO` handlers, manages callback installation/chaining, feeds ImGui input queue every frame.
- **Risks:** Multi-context support is explicitly marked “not well tested”; callback chaining can misbehave if app callbacks assume single window; Win32 WndProc hook can conflict with host app; touch-source discrimination is Windows-only; Wayland/X11 scale workarounds are heuristic.
- **Study notes:** Main flow is `Init -> (optional callback install) -> per-frame NewFrame (time + mouse + cursor + gamepad) -> Shutdown (restore callbacks/hooks, clear handlers)`.

## `sources/graphics/mesa/src/intel/tools/imgui/imgui_impl_glfw.h`
- **Purpose:** Public API for the GLFW platform backend.
- **Important symbols/configuration:** `ImGui_ImplGlfw_InitForOpenGL/Vulkan/Other`, `Shutdown`, `NewFrame`, callback install/restore APIs, per-callback forwarding APIs, Emscripten callback installer.
- **Dependencies:** Forward-declared `GLFWwindow`/`GLFWmonitor`; includes `imgui.h`.
- **Integration role:** Contract used by app/tooling code to wire GLFW events and frame lifecycle into ImGui.
- **Risks:** Misusing `install_callbacks=false` without forwarding callbacks breaks input/focus behavior.
- **Study notes:** Header mirrors implementation entrypoints with minimal policy; behavior details are in `.cpp`.

## `sources/graphics/mesa/src/intel/tools/imgui/imgui_impl_opengl3.cpp`
- **Purpose:** Dear ImGui renderer backend for modern OpenGL/ES/WebGL; turns `ImDrawData` into GL draw calls and handles backend texture lifecycle.
- **Important symbols/configuration:** `ImGui_ImplOpenGL3_Data`, `ImGui_ImplOpenGL3_Init/NewFrame/RenderDrawData/Shutdown`, `CreateDeviceObjects`, `UpdateTexture`, embedded loader init/shutdown, draw callbacks (`ResetRenderState`, sampler callbacks via `ImGuiPlatformIO`).
- **Dependencies:** `imgui.h`, GL headers or embedded loader (`imgui_impl_opengl3_loader.h`), platform compile flags (`IMGUI_IMPL_OPENGL_ES2/ES3`, `IMGUI_IMPL_OPENGL_LOADER_CUSTOM`).
- **Integration role:** Sets `io.BackendRenderer*`, backend flags (`RendererHasVtxOffset`, `RendererHasTextures`), renderer handlers in `ImGuiPlatformIO`, and executes full GL state backup/setup/restore around ImGui rendering.
- **Risks:** GL loader/runtime mismatches can fail init; heavy state backup/restore adds overhead; sampler emulation mutates texture params when no `glBindSampler`; context/profile variability (desktop vs ES) is complex and fragile.
- **Study notes:** Rendering path is robust-by-isolation: backup state, setup ImGui state, process draw lists + callbacks + clip rects + texture updates, then restore everything.

## `sources/graphics/mesa/src/intel/tools/imgui/imgui_impl_opengl3.h`
- **Purpose:** Public API for the OpenGL3 renderer backend.
- **Important symbols/configuration:** `ImGui_ImplOpenGL3_Init`, `RenderDrawData`, optional `Create/DestroyDeviceObjects`, `UpdateTexture`; auto ES2/ES3 detection macros for iOS/Android/Emscripten.
- **Dependencies:** `imgui.h`; compile-time macro configuration in build or `imconfig.h`.
- **Integration role:** App-facing renderer contract paired with a platform backend (GLFW here).
- **Risks:** Wrong GLSL version string or inconsistent ES/Desktop macro settings cause shader/runtime failures.
- **Study notes:** Header includes practical configuration guidance; implementation contains platform/version branching details.

## `sources/graphics/mesa/src/intel/tools/imgui/imgui_impl_opengl3_loader.h`
- **Purpose:** Generated, stripped OpenGL function loader used only by `imgui_impl_opengl3.cpp` when custom loader is not supplied.
- **Important symbols/configuration:** `imgl3wInit/imgl3wShutdown`, `ImGL3WProcs`, macro remapping of GL calls to `imgl3wProcs.gl.*`, platform-specific dynamic library loading paths (Win/macOS/Linux/EGL/GLX).
- **Dependencies:** System dynamic loader APIs (`LoadLibrary`/`dlopen`/`dlsym`), OpenGL libs (`opengl32.dll`, `libOpenGL.so.0`, `libEGL.so.1`, `libGL*.so`).
- **Integration role:** Provides backend-local GL symbol resolution without requiring app-wide loader coupling.
- **Risks:** Unity/jumbo builds can collide with other GL loaders; runtime library/proc resolution can fail on unusual platforms; global macro remaps can surprise if included outside intended TU.
- **Study notes:** File is auto-generated and should be regenerated from `gl3w_gen.py` when backend GL symbol usage changes.

## `sources/graphics/mesa/src/intel/tools/imgui/intel_imgui.cpp`
- **Purpose:** Intel wrapper utility that creates a GLFW+OpenGL window, initializes ImGui backends, runs UI loop via user callback, and shuts down cleanly.
- **Important symbols/configuration:** `intel_imgui_ui(const char*, intel_imgui_draw_cb)`, GLFW error callback, fixed GL hints (`3.0`, GLSL `#version 130`), DPI scale via `ImGui_ImplGlfw_GetContentScaleForMonitor`, dark style and scaled style sizes.
- **Dependencies:** GLFW, Dear ImGui core, GLFW and OpenGL3 ImGui backends, OpenGL calls (`glViewport`, `glClearColor`, `glClear`).
- **Integration role:** Thin entrypoint for Intel tooling code to provide just a draw callback and window title.
- **Risks:** Early-return paths after `glfwInit()` (e.g., window creation failure) skip `glfwTerminate()`; no null-check for `callback`; hardcoded GL/GLSL targets may be incompatible on some platforms/configs.
- **Study notes:** Frame loop is standard ImGui pattern: poll events, begin new frame, invoke callback, render draw data, swap buffers.

## `sources/graphics/mesa/src/intel/tools/imgui/intel_imgui.h`
- **Purpose:** C-compatible public interface for the Intel ImGui wrapper.
- **Important symbols/configuration:** `intel_imgui_draw_cb` and `intel_imgui_ui`.
- **Dependencies:** None beyond C/C++ linkage guards.
- **Integration role:** Lets C/C++ callers invoke the wrapper without exposing backend internals.
- **Risks:** API is intentionally minimal; lifecycle and error handling behavior are fixed by `.cpp`.
- **Study notes:** Good seam for future extension (options struct, return status) if callers need control.

## `sources/graphics/mesa/src/intel/tools/imgui/meson.build`
- **Purpose:** Build wiring for static `intel_imgui` library and dependency export.
- **Important symbols/configuration:** `libintel_imgui_deps` (`epoxy`, `glfw3`, `gl`), `static_library('intel_imgui', ...)`, `cpp_args : ['-w']`, `declare_dependency(...)`.
- **Dependencies:** links ImGui core dep (`libimgui_core_dep`) plus GL/GLFW stack.
- **Integration role:** Encapsulates backend sources + wrapper into a reusable Meson dependency for Intel tools.
- **Risks:** `-w` suppresses all compiler warnings for these sources; may hide portability/regression signals.
- **Study notes:** Build target includes only `.cpp` backends/wrapper; headers are consumed via include dirs and declared dependency.

