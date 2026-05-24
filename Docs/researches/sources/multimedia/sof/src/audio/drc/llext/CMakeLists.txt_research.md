# Research: sources/multimedia/sof/src/audio/drc/llext/CMakeLists.txt

Source group: `group-025750-471f24b0fc2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/audio/drc/llext/CMakeLists.txt`

**Purpose**
- Defines an LLEXT build target named `drc` for the SOF audio DRC module.
- Collects common and architecture-optimized DRC sources into one loadable extension artifact.

**Important Symbols / Configuration**
- `sof_llext_build("drc" ...)`: SOF-specific CMake macro configuring a loadable extension module.
- `SOURCES`:
  - Core/generic: `drc.c`, `drc_generic.c`, `drc_math_generic.c`
  - Optimized paths: `drc_hifi3.c`, `drc_hifi4.c`, `drc_math_hifi3.c`
- `LIB openmodules`: links against an `openmodules` library target.

**Dependencies**
- Build-system dependency on SOF’s CMake infrastructure (macro definition for `sof_llext_build`).
- Source-level dependency on parent DRC implementation files (`../` paths).
- Link dependency on `openmodules`.

**Integration Role**
- Acts as the build entry for packaging DRC processing code as an LLEXT module.
- Bridges generic and DSP-specific implementations so runtime/platform selection can occur in the module.

**Risks**
- Relative paths (`../...`) are fragile to directory refactors.
- Mixed generic + optimized sources may increase risk of symbol/behavior divergence across DSP variants.
- Implicit assumptions about `openmodules` availability and ABI compatibility.

**Study Notes**
- Next useful check: inspect `sof_llext_build` macro definition to understand output format, install path, and metadata coupling.
- Verify how HiFi3/HiFi4 codepaths are selected at runtime/compile time in surrounding DRC code.

---

### FILE: `sources/multimedia/sof/src/audio/drc/llext/llext.toml.h`

**Purpose**
- Generates module metadata/config content (via preprocessor-expanded TOML includes) for the DRC LLEXT module.

**Important Symbols / Configuration**
- `#include <tools/rimage/config/platform.toml>`: imports platform-level TOML defaults/settings.
- `#define LOAD_TYPE "2"`: sets module load type before including module TOML; likely consumed by included config.
- `#include "../drc.toml"`: imports DRC module-specific TOML descriptor.
- `[module]` with `count = __COUNTER__`: emits module count using preprocessor counter value at expansion time.

**Dependencies**
- Depends on rimage config include path and availability of `platform.toml`.
- Depends on sibling DRC metadata file `../drc.toml`.
- Relies on C preprocessor semantics (`__COUNTER__`) during build-time generation.

**Integration Role**
- Serves as the LLEXT metadata composition layer, combining platform config + DRC config + module stanza.
- Likely consumed by SOF image/signing tooling (rimage flow) to package/load the extension correctly.

**Risks**
- `LOAD_TYPE "2"` is a magic value without inline explanation; misinterpretation can break load behavior.
- `__COUNTER__` can be context-sensitive if include order or macro expansion changes.
- Tight coupling to external config paths may break in tooling/layout changes.

**Study Notes**
- Confirm semantic meaning of `LOAD_TYPE=2` in rimage/SOF docs or parser code.
- Check where this generated TOML is consumed to validate expected `[module].count` behavior and uniqueness guarantees.

