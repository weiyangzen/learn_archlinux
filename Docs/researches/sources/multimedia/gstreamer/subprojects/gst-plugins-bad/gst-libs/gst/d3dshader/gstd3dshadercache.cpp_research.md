# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/gstd3dshadercache.cpp

Source group: `group-024390-7661d70e30e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `d3dshader-prelude.h`
- **Purpose**: Central export/import prelude for the `gst-d3dshader` library symbols.
- **Important symbols/config**:
  - `GST_D3D_SHADER_API` switches between `GST_API_EXPORT` and `GST_API_IMPORT`.
  - Controlled by `BUILDING_GST_D3D_SHADER` (producer vs consumer build).
- **Dependencies**: `<gst/gst.h>` for GStreamer API visibility macros.
- **Integration role**: Included by public headers so ABI visibility is consistent across shared-library boundaries.
- **Risks**:
  - Wrong `BUILDING_GST_D3D_SHADER` definition can break symbol visibility (missing exports/import mismatch).
- **Study notes**:
  - This is a standard GStreamer/GObject-style DLL visibility shim; check all public APIs use `GST_D3D_SHADER_API`.

---

### `gstd3dcompile.cpp`
- **Purpose**: Runtime loader/wrapper around Direct3D HLSL compiler (`D3DCompile`).
- **Important symbols/config**:
  - `gst_d3d_compile_init()`: one-time module load using `std::call_once`.
  - `gst_d3d_compile(...)`: thin wrapper delegating to loaded `D3DCompile`.
  - Tries DLLs in descending order: `d3dcompiler_47` → `_43`.
  - Debug category via `ensure_debug_category()` when debug is enabled.
- **Dependencies**:
  - GStreamer logging (`GST_INFO/WARNING/ERROR`), GLib module loader (`g_module_open`, `g_module_symbol`), Windows D3D compiler types (`pD3DCompile`, `ID3DBlob`, `HRESULT`).
- **Integration role**:
  - Provides a stable internal entry point for all shader compile calls in shader cache code.
  - Avoids hard link to specific d3dcompiler DLL; runtime discovery improves compatibility.
- **Risks**:
  - If no compiler DLL is present, all dynamic compile paths fail (`E_FAIL`).
  - No fallback to precompiled-only path here; caller must handle failure.
- **Study notes**:
  - One-time init is thread-safe.
  - Module handle/symbol are process-lifetime globals; no unload path shown.

---

### `gstd3dcompile.h`
- **Purpose**: Public API declaration for D3D compile helpers.
- **Important symbols/config**:
  - `gst_d3d_compile_init()`.
  - `gst_d3d_compile(...)` with full D3DCompile-compatible signature.
  - Wrapped with `GST_D3D_SHADER_API` and `G_BEGIN_DECLS`/`G_END_DECLS`.
- **Dependencies**:
  - `d3dshader-prelude.h` (visibility), `<d3dcompiler.h>`, GStreamer base headers.
- **Integration role**:
  - Contract used by shader cache and external consumers of `gst-d3dshader`.
- **Risks**:
  - Publicly exposes Windows D3D types, so callers must include compatible SDK/toolchain.
- **Study notes**:
  - API mirrors native D3D compile call, minimizing translation overhead.

---

### `gstd3dshader.h`
- **Purpose**: Umbrella public include for this library.
- **Important symbols/config**:
  - Emits compile-time warning unless `GST_USE_UNSTABLE_API` is defined.
  - Re-exports compile API and shader cache API headers.
- **Dependencies**: GStreamer core plus local `gstd3dcompile.h` and `gstd3dshadercache.h`.
- **Integration role**:
  - Primary include point for clients; communicates API instability explicitly.
- **Risks**:
  - Consumers ignoring instability warning may face breakage across versions.
- **Study notes**:
  - This is a policy/entry header; real behavior lives in compile/cache modules.

---

### `gstd3dshadercache.cpp`
- **Purpose**: Shader bytecode cache and on-demand compilation for plugin/converter D3D shaders (VS/PS/CS), with shader-model and format-specific variants.
- **Important symbols/config**:
  - Global caches:
    - `g_plugin_{vs,ps,cs}_table`, `g_converter_{vs,ps,cs}_table` (string key → bytecode ptr/len).
    - `g_compiled_blobs` holds owning `ID3DBlob*` to keep cached pointers valid.
  - Locking:
    - Per-function static `cache_lock`, plus global `g_blob_lock` and `g_ps_cache_lock`.
  - Static shader maps:
    - `g_ps_map`, `g_vs_map`, `g_cs_map` map enum types to embedded source symbols.
    - `g_sm_map` maps internal shader-model enums to `"4_0"`, `"5_0"`, `"5_1"`.
  - Major APIs:
    - `gst_d3d_plugin_shader_get_{vs,ps,cs}_blob`
    - `gst_d3d_converter_shader_get_{vs,cs,ps}_blob`
    - `gst_d3d12_shader_cache_get_gamma_lut_blob`
  - Build switch:
    - `HLSL_PRECOMPILED` changes whether precompiled headers are included vs runtime-populated caches.
- **Dependencies**:
  - `gstd3dcompile` runtime compiler wrapper.
  - Embedded HLSL headers from `converter-hlsl/` and `plugin-hlsl/`.
  - GStreamer video format enums (`GstVideoFormat`), DXGI formats, WRL `ComPtr`, STL containers/mutexes.
- **Integration role**:
  - Central runtime bridge from GStreamer format/conversion selections to executable D3D shader bytecode + metadata (`num_rtv`, `srv/uav format`, dispatch unit sizes).
  - Used by D3D/D3D12 rendering and conversion paths requiring specific shader variants.
- **Risks**:
  - Cache key explosion due to many format/premul/converter/shader-model combinations.
  - Lifetime management relies on `g_compiled_blobs`; no cleanup path shown in snippet (possible leak-by-design until process exit).
  - Error log in `gst_d3d_plugin_shader_get_vs_blob` prints `g_ps_map[type].source` on VS compile failure (likely wrong source reference).
  - Format switch defaults often `g_assert_not_reached()`; unsupported/new formats can hard-fail in debug builds.
- **Study notes**:
  - Converter PS path is macro-driven codegen (`ENTRY_POINT`, `SAMPLER`, `CONVERTER`, `OUTPUT_TYPE`, `OUTPUT_BUILDER`) against shared source.
  - CS converter computes both shader variant and execution metadata (`x_unit`, `y_unit`, DXGI formats), so callers likely depend on both compile output and launch parameters.

---

### `gstd3dshadercache.h`
- **Purpose**: Public type/enumeration/API surface for shader cache retrieval.
- **Important symbols/config**:
  - Enums for plugin shader IDs (`GstD3DPluginPS/VS/CS`), shader models (`GstD3DShaderModel`), converter type (`GstD3DConverterType`).
  - Bytecode structs:
    - `GstD3DShaderByteCode`
    - `GstD3DConverterCSByteCode` (adds units + DXGI formats)
    - `GstD3DConverterPSByteCode` (adds RTV count)
  - Retrieval APIs for plugin/converter shaders and gamma LUT shaders.
- **Dependencies**:
  - GStreamer core/video headers, DXGI, export prelude.
- **Integration role**:
  - Defines the ABI contract consumed by D3D pipeline setup code.
- **Risks**:
  - Enum ordering/indexing is tightly coupled to source maps in `.cpp`; mismatches would compile wrong shader.
  - Fixed `byte_code[4]` output array in PS converter API requires caller discipline.
- **Study notes**:
  - Header exposes enough metadata to configure SRV/UAV/RTV pipeline objects without parsing shader internals.

---

### `meson.build`
- **Purpose**: Build definition for `gstd3dshader` shared library, including optional HLSL precompile path.
- **Important symbols/config**:
  - Windows-only gate: `if host_system != 'windows' subdir_done()`.
  - Required SDK headers check (`wrl.h`, `d3dcompiler.h`, `dxgi.h`) with early exit.
  - Compile defs: `GST_USE_UNSTABLE_API`, `BUILDING_GST_D3D_SHADER`, `G_LOG_DOMAIN`.
  - Optional precompile:
    - `d3d-hlsl-precompile` option.
    - Requires MSVC + `fxc` found.
    - Adds `-DHLSL_PRECOMPILED` and pulls `converter-hlsl`/`plugin-hlsl` subdirs.
  - Library target: `gstd3dshader-${api_version}` with deps `[gstvideo_dep, gmodule_dep]`.
  - Exposes dependency via `meson.override_dependency(pkg_name, gstd3dshader_dep)`.
- **Dependencies**:
  - GStreamer bad plugin common args/incs, GStreamer video, GLib module loader, Windows D3D SDK, optional `fxc`.
- **Integration role**:
  - Determines whether runtime compilation uses embedded precompiled blobs vs dynamic compile-only behavior.
  - Registers package name for downstream Meson consumers.
- **Risks**:
  - Non-Windows builds silently skip this subdir (feature unavailable).
  - Precompile path depends on MSVC + `fxc`; environments without them rely on runtime compiler DLL availability.
- **Study notes**:
  - Warning suppression (`-Wno-redundant-decls`) is a targeted MinGW/non-MSVC workaround for `ComPtr`-related noise.

