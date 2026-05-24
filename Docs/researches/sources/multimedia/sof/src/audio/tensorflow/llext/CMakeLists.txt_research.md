# Research: sources/multimedia/sof/src/audio/tensorflow/llext/CMakeLists.txt

Source group: `group-025820-924595c9e5d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/audio/tensorflow/llext/CMakeLists.txt`

**Purpose**
- Defines the SOF TensorFlow Lite Micro LLEXT build: compiles two static libs (`nn_hifi_lib`, `tflm_lib`) and packages the `tflm` loadable extension via `sof_llext_build(...)`.
- Aggregates Xtensa HiFi4 NN kernels plus selected TFLM runtime/kernel sources for on-DSP inference.

**Important symbols / configuration**
- Path vars:
  - `NN_HIFI_PATH`, `TFLM_PATH`, `FLATBUFFERS_PATH`, `GEMMLOWP_PATH`, `RUY_PATH` all point to sibling repos outside this tree.
- `nn_hifi_lib`:
  - Very large explicit source list from `xa_nnlib` (activations, conv/depthwise, matmul/matXvec, pool, norm, basic ops, NDSP tables/helpers).
  - Compile defs/options include `-DMODEL_INT16`, `-DNNLIB_V2`, `-Dhifi4`, `-DTFLITE_SINGLE_ROUNDING=1`, Xtensa-style flags (`-mcoproc`, `-mlongcalls`).
- `tflm_lib`:
  - Mix of core Lite + Micro allocator/interpreter infra + many Xtensa optimized kernels.
  - Many stock micro kernels are intentionally commented out.
  - Includes local model/app glue: `../micro_speech_quantized_model_data.cc`, `../speech.cc`.
  - C++ flags: `-std=c++17`, `-stdlib=libc++`, no RTTI/exceptions, static-memory-oriented macros (`-DTF_LITE_STATIC_MEMORY`, `-DKERNELS_OPTIMIZED_FOR_SPEED`, `-DXTENSA`, `-DHIFI4`).
- Final module build:
  - `sof_llext_build("tflm" ...)` with wrapper sources `../tflm-classify.c` and `../llext-wrap.c`.
  - Links `tflm_lib nn_hifi_lib c++ m c gcc hal`.

**Dependencies**
- Hard dependency on external checkouts/paths:
  - `../nnlib-hifi4/xa_nnlib`
  - `../tflite-micro`
  - `../flatbuffers`
  - `../gemmlowp`
  - `../ruy`
- Depends on SOF build macros/functions like `sof_llext_build` and `${sof_top_dir}`.

**Integration role**
- Acts as the bridge between SOF LLEXT packaging and TFLM+HiFi4 inference runtime.
- Provides the concrete symbol set and compiler ABI settings needed so `tflm` extension can run as a userspace C++ module in SOF DSP context.

**Risks**
- TODOs indicate incomplete arch capability handling (`mul16/mul32`, HiFi4/5 detection), so portability across Xtensa variants is fragile.
- Source list is intentionally over-inclusive; current build likely carries code-size/perf overhead until pruning.
- Relative sibling-repo paths are brittle for CI/workspace layout.
- Mixed/strict toolchain flags (`-m32`, Xtensa core flags, libc++ assumptions) can fail if toolchain differs from expected.

**Study notes**
- Trace `sof_llext_build` definition to confirm final artifact format, linker script behavior, and symbol export policy.
- Verify which of the included TFLM files are test/helper-only vs required at runtime.
- Confirm whether `--xtensa-core=ace10_LX7HiFi4_2022_10` is centralized elsewhere or duplicated in other modules.

---

### FILE: `sources/multimedia/sof/src/audio/tensorflow/llext/llext.toml.h`

**Purpose**
- C-preprocessed TOML header used to generate module metadata/config for this LLEXT package.

**Important symbols / configuration**
- Includes `<tools/rimage/config/platform.toml>` first.
- Defines `LOAD_TYPE "2"` before including `../tflmcly.toml`.
- Declares TOML module stanza:
  - `[module]`
  - `count = __COUNTER__`

**Dependencies**
- Depends on preprocessing support and external config include `platform.toml`.
- Depends on sibling template/config `../tflmcly.toml`.

**Integration role**
- Supplies load-time/module-count metadata consumed during rimage/module packaging for the TensorFlow LLEXT.

**Risks**
- Build correctness depends on include path resolution for both included TOML files.
- `count = __COUNTER__` ties output to preprocessor expansion order; unexpected include changes can alter generated count.
- `LOAD_TYPE` semantics are opaque here; wrong value could affect module loading behavior.

**Study notes**
- Inspect `tflmcly.toml` to understand how `LOAD_TYPE` is consumed.
- Check where generated TOML is validated/consumed in the rimage pipeline to confirm required `module.count` meaning.

