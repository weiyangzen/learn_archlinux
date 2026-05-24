# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/d3dshader/converter-hlsl/collect_hlsl_headers.py

Source group: `group-024391-df8fa16aa78a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `CSMain_converter.hlsl`
- **Purpose:** Compute-shader implementations for packed/unpacked pixel format conversion, mainly YUV packed formats (`YUY2/UYVY/VYUY/YVYU/v210/v308/IYU2`) and RGB packing/unpacking (`RGB/BGR/16/15/r210` ↔ `RGBA/BGRA`, plus `AYUV` interop).
- **Key symbols/config:** One `Execute(uint3 tid)` per format pair behind `#ifdef BUILDING_CSMain_*`; common entry is `ENTRY_POINT` with `[numthreads(8,8,1)]`. Resource bindings are fixed (`inTex:t0`, `outTex:u0`).
- **Dependencies:** Relies on build-time defines (`BUILDING_HLSL`, `ENTRY_POINT`, `BUILDING_CSMain_*`) from Meson/fxc invocation. Uses D3D11 HLSL texture load/store semantics (`Texture2D`, `RWTexture2D`).
- **Integration role:** Provides GPU-side format repacking paths used by converter runtime; each compiled entry point becomes a named bytecode blob selected by format conversion request.
- **Risks:** Index math assumes exact block widths (e.g., `*2`, `*3`, `*4`, `*6`) and correct dispatch dimensions; mismatch can read/write out of intended region. 10/12/packed handling is mostly channel shuffling, not deep colorimetry conversion.
- **Study notes:** File has dual form: real HLSL under `BUILDING_HLSL`, plus a C string (`str_CSMain_converter`) for embedding/source-based compilation fallback.

### `PSMain_converter.hlsl`
- **Purpose:** Main pixel-shader conversion pipeline: sample input format, optionally remap UV, convert color/range/gamma/primaries, then write to many output layouts (luma/chroma planar/packed, alpha/premul variants).
- **Key symbols/config:**  
  - Dynamic constants (`b1`): `alphaFactor`, `remapUV`, `hsvcFactor`, `bg_color`.  
  - Static conversion constants (`b2`): `preCoeff`, `postCoeff`, `primariesCoeff` (`PSColorSpace` matrices/range clamps).  
  - Textures/samplers: `shaderTexture_0..3`, `gammaDecLUT`, `gammaEncLUT`, `samplerRemap`; samplers `s0/s1`.  
  - Compile-time polymorphism via macros: `SAMPLER`, `CONVERTER`, `OUTPUT_BUILDER`, `OUTPUT_TYPE`, `ENTRY_POINT`.
- **Dependencies:** Requires Meson-generated macro combinations and gamma LUT textures; tightly coupled to shader variant generation in `meson.build`.
- **Integration role:** Central shader template that explodes into many precompiled PS variants keyed by input format + converter type + output builder + shader model.
- **Risks:** `DoAlphaUnpremul()` computes `unpremul_tex` but returns `sample` (likely a bug, affects all `*Premul` samplers). Large variant matrix increases compile time and maintenance burden. Bit-depth scaling helpers (`UnormTo10bit/12bit`) assume 16-bit-normalized domain.
- **Study notes:** Uses HLSL interfaces/classes as a strategy pattern inside shader code; runtime behavior is mostly selected at compile time through fxc defines.

### `PSMain_gamma_lut.hlsl`
- **Purpose:** Builds 1D gamma LUT values in shader for transfer functions (Gamma 1.8/2.0/2.2/2.8, BT.709/2020, SMPTE240M, sRGB, AdobeRGB, PQ, HLG, Log100/316), encode or decode direction.
- **Key symbols/config:** `LutBuilderCB` (`IsDecode`, `LutType`), `Decode()`, `Encode()`, and `ENTRY_POINT` returning value in red channel.
- **Dependencies:** Consumed by converter pipeline as `gammaDecLUT`/`gammaEncLUT` textures; variant compiled as `PSMain_Gamma_LUT_5_0`.
- **Integration role:** Provides transfer-function linearization/re-encoding stage used by `ConverterGamma`, `ConverterPrimary`, and color-balance converters.
- **Risks:** Domain-sensitive math (`pow/log/exp`) has minimal clamping; correctness depends on input range. Exact float comparisons (`val == 0.0`) in log branches can be fragile.
- **Study notes:** Like other shader files, includes both HLSL and embedded C-string source (`str_PSMain_gamma_lut`).

### `VSMain_converter.hlsl`
- **Purpose:** Minimal vertex shader for fullscreen/quad-style conversion passes.
- **Key symbols/config:** `VsConstBuffer` with `Transform` matrix (`b0`), `ENTRY_POINT` applying `mul(Transform, input.Position)` and passthrough UV.
- **Dependencies:** Paired with pixel shaders in the converter pipeline; compiled as one VS variant for shader model 5.0.
- **Integration role:** Supplies geometry transform and texture coordinates for all PS conversion variants.
- **Risks:** Very low; correctness depends on host-side `Transform` convention (row/column-major expectations).
- **Study notes:** Also ships embedded string fallback (`str_VSMain_converter`).

### `collect_hlsl_headers.py`
- **Purpose:** Collects many generated `*.h` shader bytecode headers into one aggregate header with includes + lookup map.
- **Key symbols/config:** CLI args `--input --output --prefix --name`; emits `MAKE_BYTECODE(name)` entries into `std::unordered_map<std::string, std::pair<const BYTE*, SIZE_T>>`.
- **Dependencies:** Assumes fxc `/Fh` outputs symbols named `g_<header_basename>` and that C++ compile unit has `G_STRINGIFY`, `BYTE`, `SIZE_T`, `<unordered_map>`.
- **Integration role:** Final packaging step so runtime can fetch shader blobs by string key from tables (`g_converter_ps_table`, etc.).
- **Risks:** `os.listdir()` order is not sorted, so generated include/map ordering may be nondeterministic between environments. Header comment says `collect_hlsl_header.py` (singular), but script file is plural.
- **Study notes:** Pure build helper; no shader logic.

### `hlsl.h`
- **Purpose:** Single umbrella include for converter shader source headers.
- **Key symbols/config:** Includes `CSMain_converter.hlsl`, `PSMain_converter.hlsl`, `VSMain_converter.hlsl`, `PSMain_gamma_lut.hlsl`.
- **Dependencies:** Used by C/C++ side to access embedded shader strings (or declarations) from one place.
- **Integration role:** Convenience aggregation point for d3dshader converter module.
- **Risks:** Minimal; mostly include-order and compile-time coupling.
- **Study notes:** This is source-level aggregation, distinct from generated bytecode-table headers.

### `meson.build`
- **Purpose:** Defines shader variant generation and aggregation pipeline using `fxc` + `collect_hlsl_headers.py`.
- **Key symbols/config:**  
  - Inputs: `hlsl_ps_source`, `hlsl_vs_source`, `hlsl_cs_source`, `hlsl_ps_gamma_lut_source`.  
  - Variant matrices: `hlsl_ps_input_formats` (38), `hlsl_ps_output_formats` (38), CS entry points (30), LUT entry points (1).  
  - `shader_model = '5_0'`.  
  - Generated tables: `converter_hlsl_ps.h`, `converter_hlsl_vs.h`, `converter_hlsl_cs.h`.
- **Dependencies:** Requires `fxc` and Python helper; relies on Meson `custom_target` and parent-scope `hlsl_precompiled` list.
- **Integration role:** Produces precompiled shader headers and indexed lookup maps consumed by the D3D converter runtime.
- **Risks:** PS combinatorics are large (`38 x 38 = 1444` variants + LUT), so build time/artifact volume are significant. Converter selection (`Identity` vs `Simple`) is inferred from boolean RGB/YUV classification; any misclassification here changes color-conversion path.
- **Study notes:** Macro-driven entry naming (`PSMain_<in>_<converter>_<out>_<sm>`) is the key contract between build output and runtime shader lookup.

