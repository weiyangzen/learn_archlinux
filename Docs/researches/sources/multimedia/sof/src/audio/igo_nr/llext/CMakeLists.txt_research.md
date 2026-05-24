# Research: sources/multimedia/sof/src/audio/igo_nr/llext/CMakeLists.txt

Source group: `group-025761-d5990f0f717d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/audio/igo_nr/llext/CMakeLists.txt`

**Purpose**
- Defines build behavior for the `igo_nr` LLEXT module variant, but only when `CONFIG_DTS_CODEC_STUB` is enabled.
- Forces build failure otherwise, signaling missing non-stub linking support.

**Important symbols / configuration**
- `CONFIG_DTS_CODEC_STUB`: gate controlling whether this extension is buildable.
- `sof_llext_build("igo_nr" SOURCES ../igo_nr.c ../igo_nr_stub.c)`: registers the loadable extension target and its sources.
- `target_include_directories(igo_nr_llext_lib PRIVATE "../../../../third_party/include")`: injects private third-party headers into this target.
- `message(FATAL_ERROR "...")`: hard-stop path for unsupported configuration.

**Dependencies**
- Source files: `../igo_nr.c`, `../igo_nr_stub.c`.
- Build-system macro/function: `sof_llext_build(...)` (defined elsewhere in SOF CMake tooling).
- Third-party headers under `src/third_party/include` (relative traversal suggests central shared include tree).

**Integration role**
- Acts as the LLEXT-specific build entry for `igo_nr`, tying module sources into SOF’s loadable-extension pipeline.
- Current implementation appears stub-oriented (paired with `igo_nr_stub.c` and config gate).

**Risks / caveats**
- Non-stub builds are intentionally broken by `FATAL_ERROR`, so config drift can break CI/builds immediately.
- Relative include path (`../../../../third_party/include`) is brittle to directory refactors.
- Error text references `src/audio/codec/...` while file is under `src/audio/igo_nr/...`; potential stale/incorrect diagnostic path.

**Study notes**
- Verify where `CONFIG_DTS_CODEC_STUB` is set and whether production paths should bypass stub-only logic.
- Locate `sof_llext_build` definition to confirm output target naming contract (`igo_nr_llext_lib`).
- Check whether a non-stub `CMakeLists.txt` path exists elsewhere and should be mirrored here.

---

### FILE: `sources/multimedia/sof/src/audio/igo_nr/llext/llext.toml.h`

**Purpose**
- Generates module TOML content via preprocessor composition for the `igo_nr` LLEXT artifact.

**Important symbols / configuration**
- `#include <tools/rimage/config/platform.toml>`: pulls platform-level TOML defaults/fragments.
- `#define LOAD_TYPE "2"`: sets load type before including module-specific TOML.
- `#include "../igo_nr.toml"`: imports base `igo_nr` module metadata/config.
- `[module] count = __COUNTER__`: emits a module section count using preprocessor counter value.

**Dependencies**
- `tools/rimage/config/platform.toml` from rimage tooling/config tree.
- `../igo_nr.toml` in neighboring module directory.
- C preprocessor semantics (`__COUNTER__`) during TOML header generation.

**Integration role**
- Bridges C-preprocessor-driven config assembly with rimage/module packaging flow.
- Ensures `LOAD_TYPE` is injected before `igo_nr.toml` is parsed/expanded.

**Risks / caveats**
- Meaning of `LOAD_TYPE "2"` is opaque here; incorrect value could affect loader behavior.
- `__COUNTER__` depends on include/expansion order, so reuse or reordering could change emitted `count`.
- Coupling to external TOML fragments means upstream changes in `platform.toml` or `igo_nr.toml` can silently alter final manifest.

**Study notes**
- Inspect generated preprocessed TOML output to validate final `[module]` fields and `count`.
- Confirm semantic mapping of load type `2` in SOF/rimage docs or loader code.
- Check if other LLEXT modules use the same `__COUNTER__` pattern and whether deterministic output is expected.

