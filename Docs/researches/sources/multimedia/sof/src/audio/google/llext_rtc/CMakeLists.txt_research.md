# Research: sources/multimedia/sof/src/audio/google/llext_rtc/CMakeLists.txt

Source group: `group-025759-63f24f737c5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/audio/google/llext_rtc/CMakeLists.txt`

**Purpose**
Builds the RTC AEC Google module as an LLEXT artifact, but only in mock mode.

**Important symbols/config**
- `CONFIG_GOOGLE_RTC_AUDIO_PROCESSING_MOCK`: hard gate; only this path is supported.
- `sof_llext_build("google_rtc_audio_processing" ...)`: defines the LLEXT module build.
- Sources: `../google_rtc_audio_processing.c` + `../google_rtc_audio_processing_mock.c`.
- `target_include_directories(... "${sof_top_dir}/third_party/include")`: injects external headers.
- `message(FATAL_ERROR ...)` in `else()`: explicit build stop for non-mock mode.

**Dependencies**
- Depends on SOF LLEXT CMake infrastructure (`sof_llext_build` and generated `_llext_lib` target).
- Depends on third-party header tree under `third_party/include`.
- Parent integration comes from `src/audio/google/CMakeLists.txt` (`add_subdirectory(llext_rtc ...)` when `CONFIG_COMP_GOOGLE_RTC_AUDIO_PROCESSING == "m"` and `CONFIG_LLEXT`).

**Integration role**
Acts as the Zephyr modular (`"m"`) build path for Google RTC processing in test/mock scenarios; complements the non-LLEXT direct-link path in parent CMake.

**Risks**
- Non-mock LLEXT is unimplemented and intentionally fatal, so production-like LLEXT builds cannot proceed.
- Hardcoded include path ties layout to `${sof_top_dir}/third_party`.
- If parent config enables module mode without mock expectation alignment, this path can fail late at configure time.

**Study notes**
- Compare with sibling `llext_ctc/CMakeLists.txt` (same mock-only pattern).
- Inspect `sof_llext_build` macro definition to confirm naming/output artifacts and link behavior.
- Trace Kconfig defaults for `CONFIG_GOOGLE_RTC_AUDIO_PROCESSING_MOCK` to understand when this path is reachable in CI vs product builds.

---

### FILE: `sources/multimedia/sof/src/audio/google/llext_rtc/llext.toml.h`

**Purpose**
Preprocessor-driven TOML wrapper for the RTC AEC LLEXT manifest metadata consumed by `rimage` tooling.

**Important symbols/config**
- `#include <tools/rimage/config/platform.toml>`: imports platform TOML macros/basics.
- `#define LOAD_TYPE "2"`: overrides default load type before including module template.
- `#include "../google_rtc_audio_processing.toml"`: pulls RTC module entry (`name = "RTC_AEC"`, UUID, pins, mod_cfg, etc.).
- `[module] count = __COUNTER__`: emits module count token using preprocessor counter.

**Dependencies**
- Depends on C-preprocessed TOML flow used by SOF/rimage.
- Depends on `google_rtc_audio_processing.toml`, which defaults `LOAD_TYPE` to `"1"` if not predefined.
- Implicitly tied to runtime module conventions used by LLEXT packaging.

**Integration role**
Specializes the shared RTC TOML definition for LLEXT packaging by forcing `load_type = "2"` while reusing the same module descriptor content.

**Risks**
- Semantics of `"2"` are implicit here; correctness depends on external loader/rimage expectations.
- `__COUNTER__` value is include-order sensitive; future edits around this file can alter generated count behavior.
- Reordering/removing `#define LOAD_TYPE "2"` would silently revert to template default (`"1"`), changing load behavior.

**Study notes**
- Verify `load_type` enum meaning in SOF topology/rimage docs to confirm why LLEXT requires `"2"`.
- Validate generated preprocessed TOML output during build to ensure `RTC_AEC` entry and module count are as expected.
- Cross-check runtime loader path against `SOF_LLEXT_MODULE_MANIFEST("RTC_AEC", ...)` in `google_rtc_audio_processing.c` for naming/UUID consistency.

