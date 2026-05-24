# Research: sources/multimedia/sof/src/math/fir_llext/CMakeLists.txt

Source group: `group-025915-6e6b81c2aac2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/multimedia/sof/src/math/fir_llext/CMakeLists.txt`

**Purpose**
Builds a loadable-extension (LLEXT) FIR auxiliary module target named `aux1_fir`.

**Important symbols / configuration**
- `sof_llext_build("aux1_fir" ...)`: SOF-specific CMake helper for LLEXT module build.
- `SOURCES`:
  - `fir_common.c` (local LLEXT manifest/buildinfo glue)
  - shared FIR implementations from parent dir: `fir_generic.c`, `fir_hifi2ep.c`, `fir_hifi3.c`, `fir_hifi5.c`
- `LIB openmodules`: links against `openmodules` support library.

**Dependencies**
- SOF build system macro `sof_llext_build`.
- FIR implementation sources in `src/math/fir_llext/../`.
- `openmodules` library availability/configuration.

**Integration role**
Packages existing FIR algorithm backends into an out-of-tree/runtime-loadable module artifact (`aux1_fir`) rather than only static firmware linkage.

**Risks**
- Architecture/backend mismatch if included FIR variants are not valid for target DSP.
- Hidden ABI coupling to `openmodules` and LLEXT loader expectations.
- Parent-directory source reuse can break if file layout changes.

**Study notes**
- Verify how `sof_llext_build` sets module metadata, output naming, and install path.
- Check whether all listed FIR backends are always compiled or conditionally selected at runtime.


## File: `sources/multimedia/sof/src/math/fir_llext/fir_common.c`

**Purpose**
Defines LLEXT module manifest and build-info symbols for the FIR module.

**Important symbols / configuration**
- `mod_manifest` in section `.module` with `__used`:
  - type: `struct sof_man_module_manifest`
  - value: `SOF_LLEXT_AUX_MANIFEST("FIR", NULL, SOF_REG_UUID(fir))`
- `SOF_LLEXT_BUILDINFO;`: emits build-info metadata expected by LLEXT tooling/loader.
- Attributes/macros:
  - `__section(".module")` for loader-discoverable placement
  - `SOF_REG_UUID(fir)` UUID registration link point

**Dependencies**
- SOF headers: compiler attrs, UUID, module API version/LLEXT framework.
- Manifest schema from `rimage/sof/user/manifest.h`.
- External UUID definition for `fir` (not shown in this file).

**Integration role**
Acts as the module identity/descriptor bridge so runtime can recognize and load FIR extension binary.

**Risks**
- Missing or mismatched `fir` UUID definition causes registration/build issues.
- Section placement/toolchain stripping errors would make module undiscoverable.
- Manifest macro contract changes can silently desync module metadata.

**Study notes**
- Trace where `fir` UUID is declared and how it maps to runtime module lookup.
- Confirm expected fields in `SOF_LLEXT_AUX_MANIFEST` for compatibility with current loader/API version.


## File: `sources/multimedia/sof/src/math/fir_llext/llext.toml.h`

**Purpose**
Preprocessor-backed TOML fragment defining module packaging/config context for this LLEXT unit.

**Important symbols / configuration**
- Includes:
  - `<tools/rimage/config/platform.toml>`
  - `"../fir.toml"`
- TOML snippet:
  - `[module]`
  - `count = __COUNTER__`

**Dependencies**
- Rimage config include path and preprocessing pipeline.
- Shared FIR TOML config in parent directory.
- C preprocessor support for `__COUNTER__` expansion in generated TOML.

**Integration role**
Composes platform-level + FIR-specific metadata into module config consumed by image/build tooling (likely rimage/LLEXT packaging path).

**Risks**
- `__COUNTER__` value depends on include/expansion order; non-determinism risk if file inclusion changes.
- Tight coupling to relative path `../fir.toml`.
- Preprocessed TOML can be fragile if tooling expects strict static TOML without macro side effects.

**Study notes**
- Inspect preprocessing stage to see final emitted TOML and stability across builds.
- Determine semantic meaning of `[module].count` in downstream tooling (indexing, uniqueness, or manifest count).

