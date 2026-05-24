# Research: sources/multimedia/sof/src/audio/google/llext_ctc/CMakeLists.txt

Source group: `group-025758-b36f3dde24c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/google/llext_ctc/CMakeLists.txt`

**Purpose**
- Defines how the Google CTC audio processing LLEXT module is built in this subdirectory.
- Currently only supports a mock-processing build path guarded by a config flag.

**Important symbols / configuration**
- `CONFIG_GOOGLE_CTC_AUDIO_PROCESSING_MOCK`: hard gate for the only supported build path.
- `sof_llext_build("google_ctc_audio_processing" ...)`: builds LLEXT library from:
  - `../google_ctc_audio_processing.c`
  - `../google_ctc_audio_processing_ipc4.c`
  - `../google_ctc_audio_processing_mock.c`
- `target_include_directories(google_ctc_audio_processing_llext_lib PRIVATE "${sof_top_dir}/third_party/include")`: injects third-party headers.
- `message(FATAL_ERROR "...")` in `else()`: explicit failure for non-mock configuration.

**Dependencies**
- SOF CMake macro/function `sof_llext_build`.
- Target name convention `google_ctc_audio_processing_llext_lib` must be produced by `sof_llext_build`.
- Global variable `sof_top_dir`.
- Source files from parent directory.
- Third-party include tree under `third_party/include`.

**Integration role**
- Acts as a strict integration boundary: this module is compile-time enabled only for mock mode.
- Prevents accidental linking/runtime use of a non-mock CTC path by failing configuration early.

**Risks**
- Non-mock builds are blocked unconditionally; this can break broader build configs if the flag is unset.
- Tight coupling to target naming convention; macro changes could silently break include-directory injection.
- Relative source paths (`../...`) are brittle if directory layout changes.

**Study notes**
- To enable real library linking, this file is the deliberate TODO point (currently FATAL_ERROR).
- Verify where `CONFIG_GOOGLE_CTC_AUDIO_PROCESSING_MOCK` is defined and how product configs select it.
- Confirm `sof_llext_build` target naming/output contract in SOF build macros.

---

## FILE: `sources/multimedia/sof/src/audio/google/llext_ctc/llext.toml.h`

**Purpose**
- Generates TOML module metadata via C preprocessor includes/macros for LLEXT packaging.

**Important symbols / configuration**
- `#include <tools/rimage/config/platform.toml>`: imports platform TOML baseline.
- `#define LOAD_TYPE "2"`: sets module load type before including module-specific TOML.
- `#include "../google_ctc_audio_processing.toml"`: pulls Google CTC module definition content.
- `[module]` with `count = __COUNTER__`: injects a module-count field using preprocessor counter.

**Dependencies**
- `tools/rimage/config/platform.toml` from rimage tooling/config path.
- `../google_ctc_audio_processing.toml` for module-specific metadata.
- C preprocessor behavior (`__COUNTER__`) during TOML header expansion.

**Integration role**
- Bridges build-time preprocessing with rimage/module metadata generation.
- Ensures platform defaults and module-specific TOML are combined into final LLEXT config input.

**Risks**
- `LOAD_TYPE "2"` is magic-value style; incorrect semantics could cause loader/runtime mismatch.
- `__COUNTER__` is order-sensitive; include-order changes may alter `module.count`.
- Missing include files or changed relative paths will break metadata generation.

**Study notes**
- Trace how this `.toml.h` is consumed (preprocess step and final `.toml` output path).
- Validate meaning of load type `2` against SOF/rimage loader documentation.
- Check whether `module.count` must be deterministic across builds; if so, review `__COUNTER__` usage stability.

