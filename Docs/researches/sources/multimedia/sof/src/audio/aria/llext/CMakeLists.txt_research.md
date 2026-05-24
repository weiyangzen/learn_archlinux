# Research: sources/multimedia/sof/src/audio/aria/llext/CMakeLists.txt

Source group: `group-025731-c33cd3d034e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/audio/aria/llext/CMakeLists.txt`

**Purpose**
- Defines an LLEXT build target named `aria` using `sof_llext_build(...)`.
- Collects ARIA implementation variants into one module build.

**Important symbols / configuration**
- `sof_llext_build("aria" ...)`: SOF-specific CMake macro driving module packaging/build behavior.
- `SOURCES`:
  - `../aria.c`
  - `../aria_hifi5.c`
  - `../aria_hifi3.c`
  - `../aria_generic.c`
- `LIB openmodules`: links against `openmodules` library.

**Dependencies**
- Build-time dependency on the macro/provider of `sof_llext_build` (from SOF build system).
- Source dependency on shared ARIA code and architecture-specific implementations (`hifi5`, `hifi3`, generic).
- Link dependency on `openmodules`.

**Integration role**
- Acts as the LLEXT entry for ARIA under SOF audio tree, wiring ARIA sources into a loadable extension artifact.
- Bridges core ARIA source files with the LLEXT packaging/link pipeline.

**Risks**
- Multiple architecture-specific sources are listed together; without conditional compilation in those files, symbol clashes or dead code inclusion are possible.
- Relative paths (`../...`) are fragile if directory layout changes.
- Implicit dependency on `openmodules` availability/configuration can break builds if that lib target changes.

**Study notes**
- Inspect `sof_llext_build` definition to confirm how it handles multi-arch sources and module metadata.
- Check ARIA source guards (`#if`/Kconfig/CMake conditions) to verify safe coexistence of `hifi5`, `hifi3`, and generic files.
- Verify whether `openmodules` provides runtime loader hooks or only utility symbols.

---

### `sources/multimedia/sof/src/audio/aria/llext/llext.toml.h`

**Purpose**
- Generates/assembles module metadata for ARIA LLEXT via C-preprocessed TOML fragments.

**Important symbols / configuration**
- `#include <tools/rimage/config/platform.toml>`: pulls platform-level TOML defaults/settings.
- `#define LOAD_TYPE "2"`: sets load type before including ARIA TOML; likely consumed by included config.
- `#include "../aria.toml"`: imports ARIA module-specific TOML template/content.
- TOML section:
  - `[module]`
  - `count = __COUNTER__`

**Dependencies**
- Depends on rimage config include path and `platform.toml`.
- Depends on `../aria.toml` content using `LOAD_TYPE` (or at least being compatible with that macro).
- Depends on C preprocessor behavior for `__COUNTER__`.

**Integration role**
- Serves as metadata composition layer for the ARIA loadable extension image/package.
- Connects platform defaults + ARIA-specific metadata + load semantics (`LOAD_TYPE`).

**Risks**
- `LOAD_TYPE "2"` is opaque here; wrong value could alter loader behavior with little local visibility.
- `__COUNTER__` usage is order-sensitive and can vary with include changes, affecting deterministic `module.count`.
- Tight coupling to include paths can break when build/include layout changes.

**Study notes**
- Trace where generated TOML is consumed in rimage/LLEXT pipeline to map exact meaning of `LOAD_TYPE=2`.
- Inspect `aria.toml` for macro expansions and required fields.
- Validate whether `count` is expected to be stable across builds or only unique within preprocessing context.

