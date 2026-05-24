# Research: sources/multimedia/sof/src/audio/tensorflow/micro_speech_quantized_model_data.cc

Source group: `group-025819-b0a4f5c56032`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/tensorflow/CMakeLists.txt`

- **Purpose**: Builds SOF’s TensorFlow Lite Micro integration, including:
  - `nn_hifi_lib` (Xtensa HiFi4 NN kernels from external `nnlib-hifi4`)
  - `tflm_lib` (selected TFLM core + Xtensa kernels + local glue/model files)
- **Important symbols/config**:
  - `CONFIG_COMP_TENSORFLOW == "m"` + `CONFIG_LLEXT` path switches to `llext` subdir build and returns early.
  - Paths: `NN_HIFI_PATH`, `TFLM_PATH`, `FLATBUFFERS_PATH`, `GEMMLOWP_PATH`, `RUY_PATH`.
  - Compile flags force Xtensa/HiFi4 assumptions (`-DHIFI4`, `-DXTENSA`, `--xtensa-core=ace10_LX7HiFi4_2022_10`).
- **Dependencies**: External sibling repos are mandatory (`tflite-micro`, `nnlib-hifi4`, `flatbuffers`, `gemmlowp`, `ruy`).
- **Integration role**: Connects local SOF sources (`tflm-classify.c`, `llext-wrap.c`) with TFLM/NN libs and links `c++` after NN/TFLM.
- **Risks**:
  - Very large static source set increases binary size and maintenance burden.
  - Hardcoded HiFi4/Xtensa core and many TODOs imply weak portability.
  - Inclusion of test/helper files from TFLM may be unnecessary in production.
- **Study notes**: This file is the definitive map of what operators/kernels are actually compiled into firmware.

---

## FILE: `sources/multimedia/sof/src/audio/tensorflow/Kconfig`

- **Purpose**: Defines `COMP_TENSORFLOW` feature gate for the module.
- **Important symbols/config**: `tristate`, depends on `SOF_STAGING`, `CPP`, `STD_CPP17`.
- **Dependencies**: Requires C++ and C++17-capable build path.
- **Integration role**: Enables/disables the entire TensorFlow component and supports modular (`m`) build mode.
- **Risks**: No fine-grained operator/model options; all-or-nothing toggle.
- **Study notes**: Check this first when feature seems “missing” from build artifacts.

---

## FILE: `sources/multimedia/sof/src/audio/tensorflow/README.md`

- **Purpose**: High-level architecture and intent for TFLM-in-SOF.
- **Important symbols/config**: Mentions `COMP_TENSORFLOW`, `tflmcly.toml`, `UUIDREG_STR_TFLMCLY`.
- **Dependencies**: Documents reliance on CMake/Kconfig/topology setup.
- **Integration role**: Conceptual bridge between feature extraction input and inference outputs.
- **Risks**: Descriptive doc may drift from code reality (e.g., current model-loading limitations).
- **Study notes**: Good orientation; validate details against `speech.cc` and `tflm-classify.c`.

---

## FILE: `sources/multimedia/sof/src/audio/tensorflow/llext-wrap.c`

- **Purpose**: Provides reentrant libc syscall stubs required for userspace-ported code in SOF/llext context.
- **Important symbols/config**: `_read_r`, `_write_r`, `_sbrk_r`, `_lseek_r`, etc.; `_exit` only when `CONFIG_COMP_TENSORFLOW == m`.
- **Dependencies**: Uses errno, assert, RTOS symbol infrastructure.
- **Integration role**: Link-time compatibility shim for code expecting newlib-style syscalls.
- **Risks**:
  - Stub functions intentionally fail; any runtime dependency on them breaks behavior.
  - `size_t` functions returning `-ENOTSUP` can wrap to large positive values.
- **Study notes**: Treat as “fail-fast compatibility layer,” not functional I/O/memory backend.

---

## FILE: `sources/multimedia/sof/src/audio/tensorflow/micro_speech_quantized_model_data.cc`

- **Purpose**: Embeds a quantized TFLite FlatBuffer model blob as a static byte array.
- **Important symbols/config**: `alignas(16) const unsigned char g_micro_speech_quantized_model_data[]`.
- **Dependencies**: Paired with header declaring size/symbol.
- **Integration role**: Default built-in model consumed by `TF_SetModel()` in `speech.cc`.
- **Risks**:
  - Large static blob increases firmware footprint.
  - Model update requires source regeneration/rebuild.
- **Study notes**: Contains serialized model metadata/ops/weights; not meant for manual editing.

---

## FILE: `sources/multimedia/sof/src/audio/tensorflow/micro_speech_quantized_model_data.h`

- **Purpose**: Declares model blob symbol and compile-time size.
- **Important symbols/config**: `g_micro_speech_quantized_model_data_size = 18800`.
- **Dependencies**: Included by inference code.
- **Integration role**: Single source of truth for static model size/signature.
- **Risks**: Size constant must match `.cc` content if regenerated.
- **Study notes**: Minimal but critical linker contract.

---

## FILE: `sources/multimedia/sof/src/audio/tensorflow/speech.cc`

- **Purpose**: C++ TFLM runtime wrapper: op registration, interpreter setup, inference, dequantized outputs.
- **Important symbols/config**:
  - Feature constants from `speech.h`.
  - Static arena `kArenaSize=28584`, global `interpreter/input/output/model/op_resolver`.
  - Registered ops: `Reshape`, `FullyConnected`, `DepthwiseConv2D`, `Softmax`.
- **Dependencies**: TFLM core/micro headers and embedded model blob.
- **Integration role**: Backend engine called by C module (`tflm-classify.c`) through C ABI (`extern "C"` in header).
- **Risks**:
  - **Logic bug**: `TF_ProcessClassify()` returns immediately on successful `Init_Interpreter` (`if (!ret) return ret;`), so inference path is skipped.
  - Ignores runtime model argument and always uses hardcoded embedded model.
  - Global heap objects (`new`) are not visibly released during module teardown.
  - Shared globals can create instance/thread-safety issues.
- **Study notes**: Main place to fix runtime correctness and model-pluggability first.

---

## FILE: `sources/multimedia/sof/src/audio/tensorflow/speech.h`

- **Purpose**: Public interface and constants for TFLM classifier integration.
- **Important symbols/config**:
  - Audio/feature geometry macros (`TFLM_FEATURE_SIZE=40`, `COUNT=49`).
  - Category config (`TFLM_CATEGORY_COUNT=4`, labels silence/unknown/yes/no).
  - `struct tf_classify` and C API prototypes.
- **Dependencies**: TFLite common C types.
- **Integration role**: ABI contract between SOF C module and C++ inference implementation.
- **Risks**:
  - Fixed category count/labels tightly couple code to one model.
  - Macro-based dimensions must match model input tensor exactly.
- **Study notes**: Central contract file; any model switch requires synchronized constant review.

---

## FILE: `sources/multimedia/sof/src/audio/tensorflow/tflm-classify.c`

- **Purpose**: SOF processing module adapter wrapping TFLM inference in pipeline processing loop.
- **Important symbols/config**:
  - `struct tflm_comp_data` holds blob handler + `tf_classify`.
  - Module lifecycle hooks: `tflm_init`, `tflm_process`, `tflm_set_config`, `tflm_free`.
  - Prediction labels from `TFLM_CATEGORY_DATA`.
- **Dependencies**: SOF module framework, IPC/config/blob infra, `speech.h` APIs.
- **Integration role**: Runtime bridge from incoming feature stream buffers to `TF_ProcessClassify()` predictions.
- **Risks**:
  - **Repeated inverted return checks** (`if (!ret)` treated as failure) in `tflm_init` and `tflm_process`; likely flips success/error handling.
  - Model blob config path is stubbed (`TODO: load model from blob`), so dynamic model updates are not active.
  - Output buffer is not filled with transformed audio; this behaves as side-effect classifier component.
- **Study notes**: Review lifecycle error handling first; current return semantics appear inconsistent with SOF/TFLM conventions.

---

## FILE: `sources/multimedia/sof/src/audio/tensorflow/tflmcly.toml`

- **Purpose**: Topology/module manifest entry for TFLM classifier module instance(s).
- **Important symbols/config**:
  - Module name `TFLMCLY`, UUID `UUIDREG_STR_TFLMCLY`, `instance_count = "40"`.
  - `mod_cfg` includes `IS_BYTES = 4096` style configuration payload sizing.
- **Dependencies**: SOF topology tooling and UUID registry.
- **Integration role**: Declares load/scheduling/pin metadata so module can be instantiated in pipelines.
- **Risks**:
  - Hardcoded capacity/sizing values may not match runtime model memory needs.
  - Uses preprocessor-like directives in `.toml` flow; relies on topology generation pipeline behavior.
- **Study notes**: Validate `mod_cfg`/pin formats against current IPC4 topology generator expectations.

