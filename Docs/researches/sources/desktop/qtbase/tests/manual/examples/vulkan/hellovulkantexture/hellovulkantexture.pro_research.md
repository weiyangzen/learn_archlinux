# Research: sources/desktop/qtbase/tests/manual/examples/vulkan/hellovulkantexture/hellovulkantexture.pro

Source group: `group-017106-81595de69dd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/examples/vulkan/hellovulkantexture/CMakeLists.txt`
- **Purpose:** CMake build/install definition for the `hellovulkantexture` Qt Vulkan manual example.
- **Important symbols/config:** `Qt6::Core`, `Qt6::Gui`; `qt_add_executable`; resources (`qt256.png`, `texture_frag.spv`, `texture_vert.spv`) embedded via `qt_add_resources`; install path under `examples/vulkan/hellovulkantexture`.
- **Dependencies:** CMake `>=3.16`, Qt 6 Core/Gui, runtime Vulkan support through Qt GUI stack.
- **Integration role:** Ensures shaders/image are packaged into Qt resource system (`:/...`) matching runtime loads in C++.
- **Risks/study notes:** Resource filenames are contract-critical; renames break `createShader(":/...")`/`createTexture(":/...")`.

## `sources/desktop/qtbase/tests/manual/examples/vulkan/hellovulkantexture/hellovulkantexture.cpp`
- **Purpose:** Full Vulkan renderer implementation using `QVulkanWindowRenderer` to draw a rotating textured quad.
- **Important symbols/config:** `aligned()`, `createShader()`, `createTexture()`, `createTextureImage()`, `writeLinearImage()`, `ensureTexture()`, `initResources()`, `startNextFrame()`; per-frame uniform offsets via `minUniformBufferOffsetAlignment`; descriptor bindings `0` (UBO) and `1` (combined sampler).
- **Dependencies:** Qt Vulkan wrappers (`QVulkanWindow`, `QVulkanFunctions`, `QMatrix4x4`, `QImage`, resource files), Vulkan API objects (buffers/images/descriptors/pipeline).
- **Integration role:** Core runtime path: loads SPIR-V + texture from `:/`, sets pipeline consistent with shader IO, updates MVP each frame, submits draw.
- **Risks/study notes:** 
  - Memory-type fallback picks last compatible type, not necessarily optimal.
  - No explicit host cache flush/invalidate calls; behavior relies on chosen memory properties.
  - Texture upload path split (`linear` direct vs staging) controlled by device capabilities and `QT_VK_FORCE_STAGE_TEX`.
  - `--srgb` must stay consistent between swapchain format and texture format selection.

## `sources/desktop/qtbase/tests/manual/examples/vulkan/hellovulkantexture/hellovulkantexture.h`
- **Purpose:** Declares renderer/window classes and Vulkan resource ownership.
- **Important symbols/config:** `VulkanRenderer : QVulkanWindowRenderer`, `VulkanWindow : QVulkanWindow`; lifecycle hooks (`initResources`, `initSwapChainResources`, `releaseResources`, `startNextFrame`); handles for buffer/descriptor/pipeline/texture objects.
- **Dependencies:** Qt Vulkan window abstraction, Vulkan types, `QImage`, `QMatrix4x4`.
- **Integration role:** Defines state shared across init/render/release phases; aligns with implementation and Qt renderer callbacks.
- **Risks/study notes:** Fixed-size arrays use `MAX_CONCURRENT_FRAME_COUNT`; correctness depends on current frame indexing and proper cleanup ordering.

## `sources/desktop/qtbase/tests/manual/examples/vulkan/hellovulkantexture/hellovulkantexture.pro`
- **Purpose:** qmake project file (legacy build path) for same example.
- **Important symbols/config:** `HEADERS`, `SOURCES`, `RESOURCES`; install target under `QT_INSTALL_EXAMPLES`.
- **Dependencies:** qmake + Qt resource compiler pipeline.
- **Integration role:** Parallel build definition to CMake; keeps example consumable in qmake-based setups.
- **Risks/study notes:** Needs file list parity with CMake to avoid drift between build systems.

## `sources/desktop/qtbase/tests/manual/examples/vulkan/hellovulkantexture/hellovulkantexture.qrc`
- **Purpose:** Qt resource collection for shaders and texture.
- **Important symbols/config:** `texture_vert.spv`, `texture_frag.spv`, `qt256.png` under root resource prefix.
- **Dependencies:** Qt RCC packaging.
- **Integration role:** Enables runtime access via `:/texture_vert.spv`, `:/texture_frag.spv`, `:/qt256.png`.
- **Risks/study notes:** Any prefix/path change requires synchronized updates in C++ loader calls.

## `sources/desktop/qtbase/tests/manual/examples/vulkan/hellovulkantexture/main.cpp`
- **Purpose:** App entrypoint; creates Vulkan instance/window and starts event loop.
- **Important symbols/config:** enables logging category `qt.vulkan`; requests validation layer `VK_LAYER_KHRONOS_validation`; optional `--srgb` sets preferred swapchain format `VK_FORMAT_B8G8R8A8_SRGB`.
- **Dependencies:** `QGuiApplication`, `QVulkanInstance`, `QVulkanWindow`, renderer header.
- **Integration role:** Wires renderer into Qt window lifecycle and provides runtime toggles consumed by renderer (`--srgb`).
- **Risks/study notes:** Validation layer availability is environment-dependent; if unavailable, instance creation can fail.

## `sources/desktop/qtbase/tests/manual/examples/vulkan/hellovulkantexture/qt256.png`
- **Purpose:** Texture asset sampled by fragment shader.
- **Important symbols/config:** PNG binary; IHDR indicates 256x256 RGBA-class image; includes embedded Adobe metadata.
- **Dependencies:** Loaded through `QImage(":/qt256.png")`, converted to `Format_RGBA8888_Premultiplied` before upload.
- **Integration role:** Demonstrates sampler/image descriptor path and blending behavior with premultiplied alpha assumption.
- **Risks/study notes:** Asset replacement should preserve compatible format/alpha expectations to avoid visual mismatches.

## `sources/desktop/qtbase/tests/manual/examples/vulkan/hellovulkantexture/texture.frag`
- **Purpose:** Fragment shader sampling 2D texture and outputting color.
- **Important symbols/config:** `layout(binding = 1) uniform sampler2D tex;`, input `v_texcoord` at location 0, output `fragColor`.
- **Dependencies:** Descriptor set layout in C++ must provide combined image sampler at binding 1.
- **Integration role:** Final color stage for textured quad.
- **Risks/study notes:** Binding/location mismatch with pipeline descriptors or vertex outputs would break rendering.

## `sources/desktop/qtbase/tests/manual/examples/vulkan/hellovulkantexture/texture.vert`
- **Purpose:** Vertex shader transforming positions by MVP and forwarding UVs.
- **Important symbols/config:** inputs `position` loc 0, `texcoord` loc 1; UBO `buf` at binding 0 with `mat4 mvp`; writes `gl_Position` and `v_texcoord`.
- **Dependencies:** Vertex input layout in C++ (stride/offset/format) and UBO descriptor binding 0.
- **Integration role:** Connects CPU-updated per-frame matrix to clip-space output for rotating quad.
- **Risks/study notes:** Any change in vertex struct or uniform layout requires synchronized C++ pipeline/descriptor updates.

## `sources/desktop/qtbase/tests/manual/examples/vulkan/hellovulkantexture/texture_frag.spv`
- **Purpose:** Compiled SPIR-V binary for fragment shader used at runtime.
- **Important symbols/config:** Encodes `main`, sampler binding/interface matching source GLSL expectations.
- **Dependencies:** Loaded by `createShader(":/texture_frag.spv")`; consumed in graphics pipeline creation.
- **Integration role:** Runtime shader artifact paired with `texture_vert.spv`.
- **Risks/study notes:** If GLSL source changes without regenerating SPIR-V, runtime behavior diverges from source.

## `sources/desktop/qtbase/tests/manual/examples/vulkan/hellovulkantexture/texture_vert.spv`
- **Purpose:** Compiled SPIR-V binary for vertex shader used at runtime.
- **Important symbols/config:** Encodes input locations and UBO binding contract used by pipeline setup.
- **Dependencies:** Loaded by `createShader(":/texture_vert.spv")`; must match descriptor/vertex declarations in C++.
- **Integration role:** Runtime executable shader stage for geometry transform and UV pass-through.
- **Risks/study notes:** Binary/source drift or interface mismatch (locations/bindings/layout) is a primary failure mode.

