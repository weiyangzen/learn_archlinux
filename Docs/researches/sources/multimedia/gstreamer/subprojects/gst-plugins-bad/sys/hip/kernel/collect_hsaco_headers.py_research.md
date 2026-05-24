# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/kernel/collect_hsaco_headers.py

Source group: `group-024569-3ec70d2a30d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/kernel/collect_hsaco_headers.py`

- **Purpose**: Converts precompiled AMD HIP kernel binaries (`.hsaco`) into per-file C headers (`g_<name>[]`) and emits one aggregate header that `#include`s them plus a lookup table.
- **Important symbols/config**:
  - `convert_hsaco_to_header(...)`: binary-to-hex-array emitter (12 bytes/line).
  - CLI args: `--input`, `--output`, `--prefix`, `--name`.
  - Aggregate map template: `std::unordered_map<std::string, const unsigned char *> <name>`.
- **Dependencies**:
  - Python stdlib only (`os`, `sys`, `argparse`).
  - Generated C/C++ expects `G_STRINGIFY` and STL headers to be available in includer.
- **Integration role**:
  - Build-time helper used by Meson custom targets to package many HSACO artifacts into one includable header table.
- **Risks / caveats**:
  - `os.listdir()` is unsorted: generated include/map order is non-deterministic across filesystems.
  - Map stores only pointers, not sizes; consumers must obtain binary size elsewhere.
  - Writes generated `.h` files into the input/build directory; requires writable build tree.
- **Study notes**:
  - Closely paired with `meson.build` HIP path and `g_precompiled_hsaco_table` naming.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/kernel/collect_ptx_headers.py`

- **Purpose**: Converts precompiled NVIDIA PTX text files into C headers (`static const char* g_<name> = R"(...)";`) and emits one aggregate header with a map.
- **Important symbols/config**:
  - `convert_ptx_to_header(...)`: wraps PTX source in C++ raw string literal.
  - CLI args: `--input`, `--output`, `--prefix`, `--name`.
  - Aggregate map type: `std::unordered_map<std::string, const char *>`.
- **Dependencies**:
  - Python stdlib only.
  - Generated header relies on `G_STRINGIFY`, STL types in includer context.
- **Integration role**:
  - Build-time packager for all NVCC-generated `.ptx` kernels into one include file/table (`g_precompiled_ptx_table` via Meson).
- **Risks / caveats**:
  - Same non-deterministic ordering issue (`os.listdir()` unsorted).
  - Raw string delimiter is fixed `R"( ... )"`; delimiter collision is unlikely but theoretically possible if PTX contains `)"`.
- **Study notes**:
  - Symmetric design with HSACO collector; backend-specific pointer type differs (`char*` vs byte array pointer).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/kernel/converter-unpack.cu`

- **Purpose**: GPU kernels for unpack-style format conversion:
  - `RGB -> RGBx`
  - `RGB10A2 -> ARGB64`
  - `BGR10A2 -> ARGB64`
- **Important symbols/config**:
  - Kernels: `GstHipConverterUnpack_RGB_RGBx`, `...RGB10A2_ARGB64`, `...BGR10A2_ARGB64`.
  - `#if defined(__NVCC__) || defined(__HIPCC__)`: compile normally on device toolchains.
  - `#else`: embeds kernel source as string `ConverterUnpack_str` for runtime compilation/JIT path.
- **Dependencies**:
  - CUDA/HIP kernel language; HIP runtime include under `__HIPCC__`.
- **Integration role**:
  - Companion to main converter kernel set; precompiled separately as one extra artifact per backend in Meson.
- **Risks / caveats**:
  - Source duplicated twice (real code + stringified fallback) increases drift risk.
  - Uses pointer reinterprets (`*(unsigned int*)`, `*(unsigned short*)`) that assume alignment/aliasing behavior accepted by toolchain.
- **Study notes**:
  - 10-bit to 16-bit expansion uses bit replication (`(v << 6) | (v >> 4)`) and 2-bit alpha expansion pattern.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/kernel/converter.cu`

- **Purpose**: Core templated GPU conversion kernel framework for many input/output pixel formats, including optional color conversion matrix, rotation/flip, border fill, and alpha blending.
- **Important symbols/config**:
  - Core structs: `ColorMatrix`, `ConstBuffer`.
  - Abstractions:
    - `ISampler` + many `Sample*` implementations (input format readers).
    - `IOutput` + many `Output*` implementations (output writers/blenders).
    - `ConvertSimple` for matrix conversion.
  - Main kernel: `GstHipConverterMain(...)` using compile-time macros `SAMPLER` and `OUTPUT`.
  - Rotation dispatcher: `do_rotate(direction 0..7)`.
  - Fallback string path: huge `ConverterMain_str` when not compiled with NVCC/HIPCC.
- **Dependencies**:
  - CUDA/HIP device intrinsics (`tex2D`, `__float2int_rz`, `__int2float_rz`, vector types).
  - Texture object type alias (`cudaTextureObject_t` / `hipTextureObject_t`).
  - Build system injects `-DSAMPLER=... -DOUTPUT=...`.
- **Integration role**:
  - Single source compiled many times with different macro pairs to pre-generate a large conversion kernel matrix for runtime dispatch.
- **Risks / caveats**:
  - **High maintenance risk**: full code duplicated in string literal fallback.
  - Potential logic defects visible in snippet:
    - `clamp3()` uses `max_val[2]` for `y` and `max_val[2]` for `z` with `min_val[1]` for both; looks like index typo.
    - `OutputBGR10A2::Write` sets alpha from `sample.x` (likely intended `sample.w`).
    - Several 10/12-bit subsampled output paths show inconsistent byte-offset math between `Write` and `Blend`; stride-unit assumptions need validation.
- **Study notes**:
  - Architecture is compile-time polymorphism via macros, not runtime branching, trading build complexity for runtime speed.
  - Any format fix likely needs mirrored change in both compiled code and embedded string body.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/hip/kernel/meson.build`

- **Purpose**: Generates all precompiled HIP (`.hsaco`) and CUDA (`.ptx`) converter kernels and packs them into aggregate headers.
- **Important symbols/config**:
  - Source inputs: `converter.cu`, `converter-unpack.cu`.
  - Format matrices:
    - `conv_input_formats` (19)
    - `conv_output_formats` (31)
  - Per backend compile loops define `SAMPLER` and `OUTPUT`.
  - Header collectors:
    - HIP: `collect_hsaco_headers.py` -> `converter_hsaco.h`, map name `g_precompiled_hsaco_table`.
    - NVCC: `collect_ptx_headers.py` -> `converter_ptx.h`, map name `g_precompiled_ptx_table`.
  - Optional arch flags:
    - `hip-hipcc-arch` -> `--offload-arch=...`
    - `hip-nvcc-arch` -> `-arch=...`
- **Dependencies**:
  - Meson custom targets, available compilers (`hipcc` and/or `nvcc`), Python scripts above.
  - External variables from parent scope: `have_hipcc`, `have_nvcc`, `hip_amd_precompiled`, `hip_nvidia_precompiled`.
- **Integration role**:
  - Build orchestration layer connecting kernel source, compiler invocations, and generated include tables consumed by plugin runtime.
- **Risks / caveats**:
  - Build explosion: `19 * 31 + 1 = 590` kernels per backend.
  - Long build times and larger artifacts are expected; arch flags materially affect performance/compatibility.
  - Any mismatch between format lists and available `Sample*`/`Output*` symbols breaks compilation.
- **Study notes**:
  - The precompilation strategy strongly favors runtime startup/dispatch speed at the cost of build cost and maintenance complexity.

