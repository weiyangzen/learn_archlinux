# Research: sources/graphics/mesa/src/gallium/targets/teflon/tflite-schema-v2.15.0.fbs

Source group: `group-021230-9809bf980cf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/targets/teflon/meson.build`
- **Purpose:** Builds the `teflon` Gallium target shared library and (when `with_tests`) builds `test_teflon` plus a generated FlatBuffers C++ schema header.
- **Important symbols/config:** `libteflon` links `libteflon_st` wholesale, hides symbols (`gnu_symbol_visibility: 'hidden'`), and installs the shared object. Test-only path creates `tensorflow-lite` from `tflite-stub.c`, generates `tflite-schema-v2.15.0_generated.h` via `flatc`, and compiles `test_teflon`.
- **Dependencies:** Gallium/winsys libs (`libgallium`, `libpipe_loader_static`, `libws_*`, `libswdri`, `libswkmsdri`), driver deps (`driver_etnaviv`, `driver_rocket`, `driver_ethosu`), and internal deps (`idep_nir`, `idep_mesautil`, `idep_gtest` for tests).
- **Integration role:** Entry point for teflon target + test harness build wiring; schema generation is a hard prerequisite for C++ model mutation code.
- **Risks:** Test binary links a stubbed `tensorflow-lite` lib; runtime behavior is non-functional unless real TFLite symbols are provided elsewhere.
- **Study notes:** Build graph implies teflon target is integrated as a Gallium loadable target, while tests are intentionally optional (`with_tests`).

### `sources/graphics/mesa/src/gallium/targets/teflon/teflon_target.c`
- **Purpose:** Minimal target translation unit to pull in target-helper registration code.
- **Important symbols/config:** Only includes `drm_helper.h` and `sw_helper.h`; no explicit functions.
- **Dependencies:** Mesa target-helper headers likely emit registration/static setup via macros.
- **Integration role:** Anchor TU so teflon target participates in Gallium target helper machinery.
- **Risks:** Behavior is implicit; if helper macro contracts change, this file silently stops providing expected registrations.
- **Study notes:** This pattern is common in Gallium target stubs: “include-driven” registration rather than hand-written init code.

### `sources/graphics/mesa/src/gallium/targets/teflon/test_executor.cpp`
- **Purpose:** Core test utility layer for generating/mutating TFLite models and executing them on CPU vs delegate (“NPU”) paths.
- **Important symbols/config:**  
  - Model generation: `conv2d_generate_model`, `add_generate_model`, `fully_connected_generate_model`.  
  - Patch helpers: `patch_conv2d`, `patch_quant_for_add`, `patch_fully_connected`.  
  - Runtime execution: `run_model(...)`.  
  - Delegate loading via `TEFLON_TEST_DELEGATE` and `dlopen`/`dlsym`.  
  - Cache control via `TEFLON_ENABLE_CACHE`, cache files under caller-provided dirs.
- **Dependencies:** TFLite C API, generated FlatBuffers schema types (`ModelT`, options tables), GTest assertions, Mesa `os_get_option`.
- **Integration role:** Shared engine used by `test_teflon.cpp` to create synthetic models, feed randomized/cached inputs, invoke CPU and delegate interpreters, and collect typed outputs.
- **Risks:**  
  - Heavy `assert` usage on env vars/files/delegate symbols causes hard aborts.  
  - Randomness uses `rand()`; determinism depends on caller’s `srand`.  
  - Memory lifecycle is manual (`malloc/free`) and mixed with FlatBuffers ownership; fragile if paths expand.  
  - `template rand()` shadows `rand()` name and contains redundant local vectors, increasing confusion.
- **Study notes:** Design favors flexible fuzz-like parameter sweeps and reproducibility via cache files; delegate API boundary is pure dynamic loading with expected plugin symbol names.

### `sources/graphics/mesa/src/gallium/targets/teflon/test_executor.h`
- **Purpose:** Public interface for model-generation and execution helpers used by tests.
- **Important symbols/config:** `enum executor { EXECUTOR_CPU, EXECUTOR_NPU }`, generation APIs, `run_model`, `cache_is_enabled`, `read_buf`.
- **Dependencies:** Forward declares `TfLiteModel`; `run_model` signature uses `TfLiteType` and `std::string`.
- **Integration role:** Connects `test_teflon.cpp` to implementation in `test_executor.cpp`.
- **Risks:** Header does not include declarations for `TfLiteType`/`std::string`; compile success relies on include order/transitive includes.
- **Study notes:** API is intentionally low-level (`void***`, separate output type/size arrays), optimized for generic typed tensor comparisons in test code.

### `sources/graphics/mesa/src/gallium/targets/teflon/test_model_generation.py`
- **Purpose:** Python-side oracle test generator comparing Mesa-generated TFLite conv models against TensorFlow-converted models after normalization.
- **Important symbols/config:**  
  - `create_model_keras(...)` builds/quantizes Keras conv/depthwise models and writes `conv2d.tflite`.  
  - `create_model(...)` shells out to `test_teflon generate_model`.  
  - `tflite_to_json(...)` uses `flatc --json` with a schema path.  
  - `zero_irrelevant_values(...)` strips nondeterministic fields before `diff`.
- **Dependencies:** TensorFlow/Keras, NumPy, pytest, `flatc`, and built `test_teflon` binary.
- **Integration role:** Cross-validates C++ model patching logic against TF conversion output.
- **Risks:**  
  - Uses deprecated TF v1 converter API (`from_keras_model_file`).  
  - Calls `os.system` without robust error capture beyond return code asserts.  
  - Executes `test_conv2d(...)` at module bottom outside pytest collection, creating side effects on import.
- **Study notes:** Normalization intentionally zeroes names/quant fields/weight buffers to isolate structural equivalence rather than literal byte identity.

### `sources/graphics/mesa/src/gallium/targets/teflon/test_teflon.cpp`
- **Purpose:** Main GTest harness running CPU vs delegate parity tests across generated ops and model-file corpus.
- **Important symbols/config:**  
  - Test gates: `TEST_CONV2D`, `TEST_DEPTHWISE`, `TEST_ADD`, `TEST_FULLY_CONNECTED`, `TEST_MODELS`.  
  - Global parameter grids (sizes/channels/stride/padding).  
  - `TOLERANCE`-based typed comparisons for output tensors.  
  - CLI subcommands: `generate_model` and `run_model`.
- **Dependencies:** GTest, TFLite C API, `test_executor` helpers, filesystem/mmap/syscalls, Mesa env option API.
- **Integration role:** End-to-end validation layer for teflon delegate correctness and regression coverage, including real `.tflite` model directories (`TEFLON_TEST_DATA/models`).
- **Risks:**  
  - Very broad combinatorial matrices can be slow.  
  - Uses `/var/cache/teflon_tests` for caches; permission/environment sensitive.  
  - Numerous `assert` paths abort process on missing env/data.  
  - Potential type bug in `kTfLiteUInt32` branch uses `uint16_t*`.
- **Study notes:** CPU outputs serve as golden baseline; NPU delegate path is injected dynamically and compared elementwise with type-specific formatting for debug dumps.

### `sources/graphics/mesa/src/gallium/targets/teflon/tflite-schema-v2.15.0.fbs`
- **Purpose:** Vendored TFLite FlatBuffers schema (v2.15.0) used to generate C++ object API for model mutation.
- **Important symbols/config:** `file_identifier "TFL3"`, `root_type Model`, large enums (`TensorType`, `BuiltinOperator`), operator option unions (`BuiltinOptions`, `BuiltinOptions2`), and tables (`Model`, `SubGraph`, `Tensor`, `Operator`, `Buffer`).
- **Dependencies:** Consumed by `flatc` during build to emit `tflite-schema-v2.15.0_generated.h`.
- **Integration role:** Structural contract enabling C++ tests to unpack/patch/repack `.tflite` binaries without TensorFlow Python at runtime.
- **Risks:** Schema/version drift versus runtime TFLite can break compatibility; generated code is tightly coupled to this specific schema revision.
- **Study notes:** Test code relies on object API mutation (`ModelT` and `*OptionsT`) and re-packing with `"TFL3"` identifier.

### `sources/graphics/mesa/src/gallium/targets/teflon/tflite-stub.c`
- **Purpose:** Stub implementation of TFLite C API symbols for test-build linkage.
- **Important symbols/config:** Defines no-op or null-return versions of interpreter/model/options APIs and delegate setup functions.
- **Dependencies:** TFLite headers for type declarations only.
- **Integration role:** Provides a local `tensorflow-lite` shared library target in Meson test builds when real runtime linkage is not used.
- **Risks:** Functionality is intentionally non-operational; any execution path using these stubs will return null/zero and fail quickly (asserts, invalid interpreter state).
- **Study notes:** Useful for compile/link validation; not a substitute runtime. Presence explains why Meson can build tests without shipping full TFLite runtime library here.

