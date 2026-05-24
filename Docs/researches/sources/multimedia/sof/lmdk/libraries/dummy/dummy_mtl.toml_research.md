# Research: sources/multimedia/sof/lmdk/libraries/dummy/dummy_mtl.toml

Source group: `group-025696-de8a40152fda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/lmdk/libraries/dummy/CMakeLists.txt`

**Purpose**
- Defines a minimal SOF LMDK loadable-library build target named `dummy`.
- Wires this library into the shared LMDK build flow via `../../cmake/build.cmake`.

**Important symbols / configuration**
- `cmake_minimum_required(VERSION 3.20)`: requires modern CMake features.
- `CMAKE_TOOLCHAIN_FILE=.../xtensa-toolchain.cmake`: forces Xtensa cross-compilation toolchain.
- `project(dummy)`: project scope for this library.
- `MODULES_LIST dummy`: declares which module(s) are built into this loadable library.
- `TOML dummy_mtl.toml`: manifest/config input for `rimage` generation.

**Dependencies**
- Hard dependency on `../../cmake/xtensa-toolchain.cmake`.
- Hard dependency on `../../cmake/build.cmake` to actually implement build logic.
- Indirect dependency on `rimage` workflow consuming the TOML manifest.

**Integration role**
- Entry point that binds module source(s) + manifest to the common SOF firmware packaging pipeline.
- Acts as the per-library customization layer while shared logic lives in common CMake includes.

**Risks**
- Relative paths are fragile if directory layout changes.
- `MODULES_LIST`/`TOML` naming mismatches can silently break packaging or produce wrong artifacts.
- Toolchain file is set unconditionally; may conflict with higher-level multi-target builds.

**Study notes**
- To understand behavior, inspect `sources/multimedia/sof/lmdk/cmake/build.cmake` next; this file only declares variables.
- Verify how `MODULES_LIST` maps to actual source files and output module names.

---

## `sources/multimedia/sof/lmdk/libraries/dummy/dummy_mtl.toml`

**Purpose**
- Provides firmware/module manifest data used by `rimage` for Meteor Lake (`name = "mtl"`) ADSP packaging.
- Describes memory map, signed package entries, firmware header offsets, and one module descriptor (`DUMMY`).

**Important symbols / configuration**
- `version = [3, 0]`: manifest format version.
- `[adsp]`: platform-level image settings:
  - `image_size = 0x2C0000`, `alias_mask = 0xE0000000`.
  - Memory zones: `ROM`, `IMR`, `SRAM` with fixed base/size.
  - Memory aliases: `uncached` at `0x40000000`, `cached` at `0xA0000000`.
- `[cse]` + `[[cse.entry]]`: CSE partition layout (`ADSP.man`, `ADSP.met`, `ADSP`) with fixed offsets/lengths (except final ADSP length computed by rimage).
- `[signed_pkg]`: signed package `ADSP` includes module `ADSP.met`.
- `[adsp_file]` / `[[adsp_file.comp]]`: `base_offset = 0x2000`.
- `[fw_desc.header]`: `name = "ADSPFW"`, `load_offset = 0x40000`.
- `[module] count = 1` with `[[module.entry]]`:
  - `name = "DUMMY"`, fixed UUID.
  - Runtime/scheduling fields (`affinity_mask`, `instance_count=15`, `module_type=5`, `sched_caps`).
  - `pin` array encodes two pin descriptors (comments document field order).
  - `mod_cfg` holds multiple operating points/profiles (comment documents tuple schema).

**Dependencies**
- Consumed by `rimage` tooling referenced from CMake.
- Must align with platform firmware expectations (CSE partitioning, ADSP memory ranges, FW descriptor offsets).
- Module metadata must match binary/module implementation generated from `MODULES_LIST`.

**Integration role**
- Serves as the authoritative packaging and module capability descriptor for the dummy library on MTL.
- Bridges build output to boot/loader/signing expectations through CSE, signed package, and FW descriptor sections.

**Risks**
- Fixed addresses/offsets are high-risk: incorrect values can break load, signing validation, or runtime stability.
- Array-encoded fields (`pin`, `mod_cfg`) are dense and error-prone; one positional mistake can alter behavior subtly.
- `count = 1` must stay consistent with actual `module.entry` blocks.
- UUID/name drift from module implementation can cause discovery/binding failures.

**Study notes**
- Validate each numeric field against platform manifest specs (SOF/rimage docs) before editing.
- Decode `mod_cfg` rows into a tabular form during analysis to reduce positional mistakes.
- If behavior issues appear, first check CSE offsets and ADSP memory region compatibility with current platform revision.

