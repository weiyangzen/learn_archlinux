# Research: sources/multimedia/sof/src/audio/module_adapter/module/dolby/llext/CMakeLists.txt

Source group: `group-025777-5633593ce407`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/module_adapter/module/dolby/llext/CMakeLists.txt`

- **Purpose**: Defines how the Dolby DAX LLEXT module `dolby_dax_audio_processing` is built, with separate build paths for mock vs real processing.
- **Important symbols/config**:
  - `CONFIG_COMP_DOLBY_DAX_AUDIO_PROCESSING_MOCK`: switch controlling mock build mode.
  - `sof_llext_build(...)`: build macro used in both branches.
  - Module name is fixed as `"dolby_dax_audio_processing"`.
- **Build variants**:
  - Mock mode sources: `../dax.c`, `../dax_instance_manager.c`, `../dax_mock.c`.
  - Non-mock sources: `../dax.c`, `../dax_instance_manager.c`, `../llext-wrap.c`.
  - Both include `${sof_top_dir}/third_party/include`.
  - Non-mock links external libs from `${sof_top_dir}/third_party/lib/` with `LIBS dax m c gcc`.
- **Dependencies**:
  - Internal Dolby sources one level up (`../`).
  - SOF build macro/tooling (`sof_llext_build`).
  - Third-party headers in both modes.
  - Non-mock has explicit binary library dependency on `dax` plus runtime/system libs.
- **Integration role**: This is the packaging/entry build point for a loadable Dolby audio-processing extension; it selects either test/mock implementation or production-linked implementation.
- **Risks**:
  - Library search path and `dax` binary availability are mandatory in non-mock mode.
  - Link-order/ABI issues can surface due to explicit `m c gcc` linkage.
  - Mode switch changes source composition significantly, so behavior parity between mock and real may diverge.
- **Study notes**:
  - Compare `dax_mock.c` vs `llext-wrap.c` to understand test-vs-runtime boundary.
  - Trace where `CONFIG_COMP_DOLBY_DAX_AUDIO_PROCESSING_MOCK` is defined to map CI/test coverage vs production.

## FILE: `sources/multimedia/sof/src/audio/module_adapter/module/dolby/llext/llext.toml.h`

- **Purpose**: Preprocessor-driven TOML fragment for module packaging/metadata generation.
- **Important symbols/config**:
  - Includes `<tools/rimage/config/platform.toml>`.
  - Defines `LOAD_TYPE "2"` before including `../dax.toml`.
  - Sets `[module]` `count = __COUNTER__`.
- **Dependencies**:
  - `platform.toml` from rimage tooling path.
  - Shared Dolby module template/config in `../dax.toml`.
  - Compiler preprocessor support for `__COUNTER__`.
- **Integration role**: Supplies module metadata inputs used during image/config generation for the Dolby LLEXT build flow.
- **Risks**:
  - `__COUNTER__` is order-sensitive; include ordering can change emitted `count`.
  - `LOAD_TYPE` is a string literal with magic value `"2"`; misuse or mismatch with tooling expectations can break load behavior.
  - Tight coupling to relative include (`../dax.toml`) can break if directory structure changes.
- **Study notes**:
  - Confirm how `LOAD_TYPE="2"` is interpreted in the consuming rimage/module loader pipeline.
  - Inspect `dax.toml` to see which fields are overridden/parameterized by this wrapper.

