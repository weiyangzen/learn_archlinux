# Research: sources/multimedia/sof/src/audio/volume/llext/CMakeLists.txt

Source group: `group-025825-93493775682c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/volume/llext/CMakeLists.txt`

- **Purpose:** Defines build inputs for a loadable extension (`llext`) named `volume` in SOF, bundling multiple architecture/feature-specific volume implementations into one module target.
- **Important symbols/configuration:** Uses `sof_llext_build("volume" ...)` with:
  - `SOURCES` list covering generic + HiFi3/4/5 variants, with and without peak-volume support, plus core glue files (`volume.c`, `volume_ipc4.c`).
  - `LIB openmodules`, indicating linkage against an extension-oriented library set.
- **Dependencies:** Relies on CMake function/macros provided by SOF build system (`sof_llext_build`) and source files in the parent `../` volume directory.
- **Integration role:** This is the build manifest that decides exactly which volume DSP code paths are packaged into the `volume` loadable module; it is a key bridge between source variants and deployable artifact.
- **Risks/maintenance concerns:**
  - Manual source list can drift from actual feature matrix (new arch variant added but not listed here).
  - Mixing many variants in one module may increase code size and make dead-code elimination behavior important.
  - Relative paths (`../...`) are fragile if directory layout changes.
- **Study notes:**
  - Compare listed files with runtime dispatch logic in `volume.c`/`volume_ipc4.c` to understand how variant selection happens.
  - Check whether all listed variants are enabled for all target platforms or filtered later by compile flags.

## `sources/multimedia/sof/src/audio/volume/llext/llext.toml.h`

- **Purpose:** Preprocessor-driven TOML composition header for the volume loadable extension metadata/config.
- **Important symbols/configuration:**
  - Includes `<tools/rimage/config/platform.toml>` first, then sets `#define LOAD_TYPE "2"`, then includes `../volume.toml`.
  - Defines `[module]` and sets `count = __COUNTER__`.
- **Dependencies:** Depends on rimage platform TOML fragments and `volume.toml` from the parent directory; also depends on C preprocessor expansion behavior.
- **Integration role:** Likely participates in generating final module manifest used by SOF/rimage packaging flow, injecting platform config and module-specific parameters.
- **Risks/maintenance concerns:**
  - `LOAD_TYPE` value `"2"` is magic-number style here; meaning must stay aligned with loader/tooling expectations.
  - `__COUNTER__` is context-sensitive to macro expansion order; changes in includes can affect resulting value.
  - Tight coupling to relative include path (`../volume.toml`) and external config location.
- **Study notes:**
  - Verify what `LOAD_TYPE="2"` maps to in rimage/SOF docs or parser code.
  - Trace preprocessing output to see the exact emitted TOML and confirm deterministic module count behavior in this build path.

