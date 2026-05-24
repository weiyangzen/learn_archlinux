# Research: sources/multimedia/sof/src/audio/tdfb/llext/CMakeLists.txt

Source group: `group-025815-9032cabb316c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/tdfb/llext/CMakeLists.txt`

**Purpose**
- Defines the Linkable Extension (`llext`) build target for the TDFB audio component in SOF.

**Important symbols / configuration**
- `sof_llext_build("tdfb" ...)`: Build-system macro creating an extension module named `tdfb`.
- `SOURCES`:
  - `../tdfb.c`
  - `../tdfb_direction.c`
  - `../tdfb_generic.c`
  - `../tdfb_hifiep.c`
  - `../tdfb_hifi3.c`
  - `../tdfb_ipc4.c`
- `LIB openmodules`: links against `openmodules`.

**Dependencies**
- Relies on SOF CMake infrastructure providing `sof_llext_build`.
- Depends on the listed TDFB source files (core + platform/IPC variants).
- Depends on the `openmodules` library target.

**Integration role**
- Acts as the packaging point that turns TDFB implementation files into an LLEXT-loadable module, enabling modular deployment rather than monolithic linkage.

**Risks / gotchas**
- Relative `../` paths are layout-sensitive; source tree refactors can break this target.
- Multiple architecture/variant files are always listed here; incorrect conditional handling in source code could introduce dead/unused code or build-time incompatibilities.
- Build correctness depends on `openmodules` ABI compatibility.

**Study notes**
- Verify how `sof_llext_build` handles per-architecture selection and symbol export.
- Check whether `tdfb_hifiep.c` vs `tdfb_hifi3.c` are mutually exclusive at runtime or selected via compile-time guards.

---

## FILE: `sources/multimedia/sof/src/audio/tdfb/llext/llext.toml.h`

**Purpose**
- Preprocessor-assisted TOML composition for TDFB LLEXT module metadata/config.

**Important symbols / configuration**
- `#include <tools/rimage/config/platform.toml>`: imports platform-level TOML settings.
- `#define LOAD_TYPE "2"`: sets module load type before including TDFB-specific TOML.
- `#include "../tdfb.toml"`: pulls in shared TDFB module config.
- TOML fragment:
  - `[module]`
  - `count = __COUNTER__`

**Dependencies**
- Depends on rimage config include path and `platform.toml`.
- Depends on `../tdfb.toml` content and expected macro usage (`LOAD_TYPE`).
- Depends on preprocessor support for `__COUNTER__`.

**Integration role**
- Bridges C preprocessor and TOML generation so module metadata can be parameterized per build context and consumed by SOF/rimage tooling.

**Risks / gotchas**
- `__COUNTER__` value is include-order dependent; reproducibility can be affected if include graph changes.
- `LOAD_TYPE` is stringly-typed (`"2"`); meaning is external and easy to misuse without schema/docs.
- Tight coupling to tooling conventions (`platform.toml` + preprocessed TOML pipeline).

**Study notes**
- Locate definition/meaning of load type `2` in rimage/SOF docs.
- Confirm where and how this header is preprocessed into final TOML and whether `count` must be stable across builds.

