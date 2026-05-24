# Research: sources/multimedia/sof/tools/plugin/modules/ov_noise_suppression/noise_suppression_interface.cpp

Source group: `group-026154-b5913b012015`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/plugin/modules/ov_noise_suppression/CMakeLists.txt`

- **Purpose**: Builds and installs an OpenVINO-backed SOF noise suppression plugin only when `OpenVINO Runtime` is found.
- **Important symbols/configuration**:
  - `find_package(OpenVINO COMPONENTS Runtime)` gates the whole module.
  - Builds `sof_ns_interface` (STATIC, C++) from `noise_suppression_interface.cpp`.
  - Builds `sof_ns` (MODULE, C) from `noise_suppression.c` and links to `sof_ns_interface`.
  - Compile/link flags include `-fPIC`, `-DPIC`, `-DCONFIG_LIBRARY`, `-Werror`, `-O3`, `-g`, and repeated `-Wl,--export-dynamic`.
  - Installs both targets to `/usr/lib/x86_64-linux-gnu/alsa-lib`.
  - Sets `INSTALL_RPATH` for `sof_ns` to `${sof_install_directory}/alsa-lib`.
- **Dependencies**:
  - OpenVINO runtime target `openvino::runtime`.
  - SOF source/include trees (`src/include`, `posix/include`, platform/arch headers).
  - External include roots: `${sof_install_directory}/include`, `${parser_install_dir}/include`.
- **Integration role**: Produces a loadable ALSA-lib plugin module (`sof_ns`) plus a C++ inference bridge library, wired into SOF module-adapter style build macros.
- **Risks**:
  - Hardcoded install destination (`x86_64-linux-gnu`) may break on non-matching distro/arch layouts.
  - Repeated/export-dynamic link options and strict `-Werror` can cause portability/build-fragility.
  - Build silently skipped if OpenVINO missing; functionality absence may be non-obvious unless build logs are checked.
- **Study notes**:
  - Confirm how this module is discovered/loaded at runtime by ALSA/SOF tooling.
  - Verify whether `MODULE`+install path aligns with expected plugin loader search paths in this repo.

---

### `sources/multimedia/sof/tools/plugin/modules/ov_noise_suppression/noise_suppression.c`

- **Purpose**: SOF module-adapter wrapper exposing init/process/free callbacks and delegating DSP work to OpenVINO interface functions.
- **Important symbols/configuration**:
  - `ns_init` -> `ov_ns_init(&mod_data->private)`.
  - `ns_process` -> `ov_ns_process(...)`, then `module_update_buffer_position(...)`.
  - `ns_free` -> `ov_ns_free(handle)`.
  - `ns_interface` (`.init`, `.process_audio_stream`, `.free`).
  - Registration macros: `DECLARE_MODULE_ADAPTER(...)`, `SOF_MODULE_INIT(...)`, UUID/trace setup.
- **Dependencies**:
  - SOF module adapter framework, buffer/audio stream abstractions, logging/UUID infrastructure.
  - Interface contract from `noise_suppression_interface.h`.
- **Integration role**: Acts as the C-side plugin entry point that SOF runtime interacts with; bridges module lifecycle to C++ inference implementation.
- **Risks**:
  - Minimal validation of `num_input_buffers/num_output_buffers`; assumes index `0` is valid.
  - Error propagation is direct; no local recovery/backoff logic.
- **Study notes**:
  - Check expected semantics of `ret` from `ov_ns_process` versus frame/byte units in `module_update_buffer_position`.
  - Validate whether module-adapter framework guarantees single input/output buffer layout here.

---

### `sources/multimedia/sof/tools/plugin/modules/ov_noise_suppression/noise_suppression_interface.cpp`

- **Purpose**: Implements OpenVINO model lifecycle and per-frame noise suppression processing, wrapped in `extern "C"` for C caller compatibility.
- **Important symbols/configuration**:
  - `struct ns_data`: model, state name mappings, per-channel `InferRequest`, input shape, iteration counter.
  - `NS_MAX_SOURCE_CHANNELS 2`: hard cap to stereo processing; model itself treated as mono.
  - `ov_ns_init`:
    - Reads model path from env var `NOISE_SUPPRESSION_MODEL_NAME`.
    - Loads model via `ov::Core::read_model`.
    - Auto-discovers recurrent state tensors via `inp_state_*` / `out_state_*` naming.
    - Chooses device `NPU` if present, else `CPU`.
    - Creates one infer request per channel and caches input shape from `"input"` tensor.
  - `ov_ns_process`:
    - Assumes 16-bit PCM input/output.
    - Splits interleaved stereo channels into mono float vectors.
    - Maintains model state across calls using `iter` and previous output state tensors.
    - Runs inference per channel, clamps to `[-1,1]`, converts back to `int16`.
    - Handles ring-buffer wrap for SOF audio stream pointers.
- **Dependencies**:
  - OpenVINO C++ runtime (`ov::Core`, `Model`, `CompiledModel`, `InferRequest`, `Tensor`).
  - SOF stream buffer structs and pointer helpers from included headers.
  - C++ STL (`vector`, `string`, `accumulate`, `clamp`, etc.).
- **Integration role**: Core DSP/inference engine behind the module; C layer calls this for initialization, processing, and teardown.
- **Risks**:
  - `NOISE_SUPPRESSION_MODEL_NAME` is not null-checked before `read_model`; invalid/missing env may throw exceptions.
  - No `try/catch`; OpenVINO exceptions can escape C ABI functions, causing undefined behavior across C boundary.
  - Uses fixed 2-channel loop regardless of runtime channel count metadata; may mis-handle mono/non-stereo inputs.
  - `frame_count = input_buffers[0].size` may be bytes vs samples ambiguity; loop math assumes sample-count semantics.
  - `num_input_buffers/num_output_buffers` arguments are ignored.
  - Potential resource/state inconsistency if init fails mid-way (early returns after allocations/model operations).
- **Study notes**:
  - Verify `input_buffers[0].size` unit in this module API.
  - Confirm model tensor names (`input`, `output`, `inp_state_*`) are fixed contract or configurable.
  - Review whether channel count should come from stream format rather than constant `2`.

---

### `sources/multimedia/sof/tools/plugin/modules/ov_noise_suppression/noise_suppression_interface.h`

- **Purpose**: Declares the C ABI used by the C module wrapper to interact with the C++ OpenVINO implementation.
- **Important symbols/configuration**:
  - Opaque handle type: `typedef void *ns_handle`.
  - API: `ov_ns_init`, `ov_ns_free`, `ov_ns_process`.
  - `extern "C"` guards for C++ compatibility.
- **Dependencies**:
  - Relies on forward visibility of `input_stream_buffer`/`output_stream_buffer` types from includers.
- **Integration role**: ABI boundary contract between `noise_suppression.c` and `noise_suppression_interface.cpp`.
- **Risks**:
  - Header does not include explicit type declarations for stream buffer structs; correctness depends on include order in users.
  - Opaque `void *` handle gives flexibility but removes compile-time type safety.
- **Study notes**:
  - Consider adding forward `struct` declarations in header for clearer self-contained API surface.

