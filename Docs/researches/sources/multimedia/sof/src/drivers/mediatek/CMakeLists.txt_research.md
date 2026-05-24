# Research: sources/multimedia/sof/src/drivers/mediatek/CMakeLists.txt

Source group: `group-025842-48afde9701ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/drivers/mediatek/CMakeLists.txt`

**Purpose**
- Build-time entrypoint for MediaTek driver subtrees in SOF.
- Always includes `afe` (audio front-end/common layer), and conditionally includes SoC-specific directories by Kconfig/CMake config flags.

**Important symbols/configuration**
- Unconditional: `add_subdirectory(afe)`
- Conditional SoC gates:
  - `CONFIG_MT8195` → `mt8195`
  - `CONFIG_MT8186 OR CONFIG_MT8188` → `mt818x` (shared implementation family)
  - `CONFIG_MT8196` → `mt8196`
  - `CONFIG_MT8365` → `mt8365`

**Dependencies**
- Depends on config symbols (`CONFIG_MT*`) being defined upstream in the build system.
- Assumes each referenced subdirectory has its own valid CMake content.

**Integration role**
- Dispatch layer that selects which MediaTek platform code is compiled into the firmware image.
- Encodes platform-family reuse (`mt818x` serving both MT8186/MT8188).

**Risks**
- Mis-set config flags can silently omit required platform code.
- Adding a new SoC requires updating this file; omission causes integration gaps.
- Potential drift if Kconfig platform symbols and CMake conditions diverge.

**Study notes**
- Trace where `CONFIG_MT*` symbols are declared and selected to verify end-to-end build enablement.
- Compare `mt818x` shared logic against per-SoC directories to understand reuse boundaries.

---

### FILE: `sources/multimedia/sof/src/drivers/mediatek/Kconfig`

**Purpose**
- Defines MediaTek-related build options for testing and firmware memory placement behavior.

**Important symbols/configuration**
- `TEST_SGEN` (`bool`, default `n`)
  - Test-only sine generator enablement.
  - Routes generated tone data to audio memif.
- `MEDIATEK_DRAM_IMAGE` (`bool "Change image location to DRAM"`, default `n`)
  - Moves all sections except vector from DSP SRAM to DRAM when enabled.
  - Intended for cases where image does not fit SRAM.

**Dependencies**
- Kconfig subsystem; symbols are consumed by build/link logic elsewhere.
- `MEDIATEK_DRAM_IMAGE` implies downstream linker/script support for SRAM/DRAM section relocation.

**Integration role**
- `TEST_SGEN` supports validation/debug audio pipeline checks.
- `MEDIATEK_DRAM_IMAGE` controls memory layout strategy critical to boot/runtime fit on MediaTek DSP targets.

**Risks**
- Enabling `TEST_SGEN` in non-test builds may introduce unintended audio output/path behavior.
- Enabling DRAM image placement can impact latency/performance/power and may increase sensitivity to DRAM availability/initialization timing.
- Incorrect section placement policy can cause boot/runtime failures if vector/critical sections are misplaced.

**Study notes**
- Locate where these symbols are referenced in linker scripts and platform init code.
- Validate whether DRAM-image mode has platform-specific constraints (boot ROM expectations, cache/MMU setup, early init order).

