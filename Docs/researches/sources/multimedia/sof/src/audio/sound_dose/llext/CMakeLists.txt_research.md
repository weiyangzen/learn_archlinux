# Research: sources/multimedia/sof/src/audio/sound_dose/llext/CMakeLists.txt

Source group: `group-025800-1b0e4fce27c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/audio/sound_dose/llext/CMakeLists.txt`

**Purpose**
- Defines LLEXT module build for `sound_dose` via `sof_llext_build("sound_dose", ...)`.
- Packages Sound Dose as a loadable module when `CONFIG_COMP_SOUND_DOSE="m"` (as wired by parent `sound_dose/CMakeLists.txt`).

**Important symbols/configuration**
- `sof_llext_build("sound_dose" ...)`: LLEXT build entrypoint.
- `SOURCES`:
  - `../sound_dose.c`
  - `../sound_dose-generic.c`
  - `../sound_dose-ipc4.c`
- `LIB openmodules`: links against the `openmodules` library set.

**Dependencies**
- Relies on shared Sound Dose implementation files in parent directory.
- Coupled to parent build selection logic (`CONFIG_COMP_SOUND_DOSE STREQUAL "m"`).
- Implicitly depends on the SOF LLEXT CMake functions/macros being available.

**Integration role**
- Provides the module artifact named `sound_dose` and ties it into `app` dependency chain through parent CMake (`add_dependencies(app sound_dose)`).
- Ensures IPC4 wrapper (`sound_dose-ipc4.c`) is included in the external module variant.

**Risks**
- Source list duplication with non-LLEXT path can drift if files are added/removed in one place only.
- Relative paths (`../...`) are simple but brittle if directory layout changes.

**Study notes**
- Compare with `sound_dose/CMakeLists.txt` to understand static-vs-module compile path.
- Confirm any future Sound Dose source additions are mirrored in both local and LLEXT build branches.

---

### FILE: `sources/multimedia/sof/src/audio/sound_dose/llext/llext.toml.h`

**Purpose**
- Preprocessor-driven TOML composition for the Sound Dose module manifest used by rimage/module packaging.
- Specializes module load behavior for the LLEXT variant.

**Important symbols/configuration**
- `#include <tools/rimage/config/platform.toml>`: imports platform-level TOML macros/settings.
- `#define LOAD_TYPE "2"`: overrides default load type before including component TOML.
- `#include "../sound_dose.toml"`: injects base Sound Dose module entry (which consumes `LOAD_TYPE`).
- Trailing TOML:
  - `[module]`
  - `count = __COUNTER__`

**Dependencies**
- Depends on `sound_dose.toml` contract:
  - it has `#ifndef LOAD_TYPE` default (`"0"`) and `[[module.entry]]` fields.
  - includes `index = __COUNTER__`.
- Depends on rimage preprocessing pipeline handling C preprocessor + TOML fragments.

**Integration role**
- Converts generic Sound Dose TOML into an LLEXT-specific manifest by setting `load_type` to `"2"` (instead of default `"0"`).
- Supplies module-count metadata section after entries are expanded.

**Risks**
- `__COUNTER__` usage in both included TOML (`index`) and local `[module].count` is order-sensitive; changes in include structure can alter numbering.
- String-encoded numeric values (e.g., `"2"`) require consistency with tooling expectations.
- Tight coupling to `sound_dose.toml` field names and macro behavior.

**Study notes**
- Trace how `LOAD_TYPE` values map to runtime loader semantics in SOF/rimage docs or parser code.
- Verify generated manifest output to ensure `[[module.entry]]` index and `[module].count` remain aligned after edits.

