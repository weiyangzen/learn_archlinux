# Research: sources/multimedia/sof/src/audio/mux/llext/CMakeLists.txt

Source group: `group-025785-b32d0aa123ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/audio/mux/llext/CMakeLists.txt`

**Purpose**
- Defines the LLEXT build target for the `mux` audio module.

**Important symbols/configuration**
- `sof_llext_build("mux" ...)`: Build-system macro for a loadable extension named `mux`.
- `SOURCES`:
  - `../mux.c`
  - `../mux_generic.c`
  - `../mux_ipc4.c`
- `LIB openmodules`: Links against `openmodules`.

**Dependencies**
- Build-time dependency on the `sof_llext_build` CMake macro definition (elsewhere in SOF build system).
- Source-level dependency on the three parent-directory mux source files.
- Link dependency on `openmodules`.

**Integration role**
- Bridges core mux implementation files into an LLEXT artifact instead of duplicating code in `llext/`.
- Includes both generic and IPC4-specific logic, indicating this extension participates in IPC4-capable pipelines.

**Risks**
- Relative paths (`../...`) are fragile if directory layout changes.
- If `openmodules` ABI or exported symbols drift, LLEXT link/load failures are likely.
- Mixing generic and IPC4 sources in one extension may increase coupling across runtime modes.

**Study notes**
- Trace `sof_llext_build` to confirm output type, section/linker behavior, and install/package path.
- Check how `mux_ipc4.c` symbols are gated at runtime to avoid dead/invalid paths on non-IPC4 firmware builds.


### FILE: `sources/multimedia/sof/src/audio/mux/llext/llext.toml.h`

**Purpose**
- Composes module metadata/config for the mux LLEXT image by layering platform config and mux-specific TOML content.

**Important symbols/configuration**
- `#include <tools/rimage/config/platform.toml>`: Pulls platform defaults for image/config generation.
- `#define LOAD_TYPE "2"`: Sets load type before including mux TOML; affects resulting module metadata.
- `#include "../mux.toml"`: Reuses shared mux module TOML definition.
- `[module] count = __COUNTER__`: Emits module count using preprocessor counter.

**Dependencies**
- Depends on rimage config header path and preprocessing pipeline that accepts TOML-as-header composition.
- Depends on parent `mux.toml` and any macros/fields it expects.
- Depends on `__COUNTER__` behavior from the C preprocessor.

**Integration role**
- Acts as LLEXT-specific TOML wrapper around common mux metadata, likely for packaging/signing via rimage tooling.
- `LOAD_TYPE` override suggests this LLEXT variant differs from built-in/static module load semantics.

**Risks**
- `__COUNTER__` is order-sensitive; adding includes/macros can silently change `count`.
- `LOAD_TYPE` as a string literal is implicit/opaque here; wrong value may break loader expectations.
- Relative include (`../mux.toml`) has same layout fragility as the CMake file.

**Study notes**
- Verify what `LOAD_TYPE "2"` maps to in loader/rimage docs.
- Check generated final TOML output to confirm `[module].count` and any inherited fields from `platform.toml`/`mux.toml`.
- Confirm whether multiple module entries are expected; `__COUNTER__` usage hints at potential multi-module preprocessing patterns.

