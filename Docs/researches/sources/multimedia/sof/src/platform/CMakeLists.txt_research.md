# Research: sources/multimedia/sof/src/platform/CMakeLists.txt

Source group: `group-025919-e6027aff2f10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/CMakeLists.txt`

### Purpose
Top-level platform build router for SOF `src/platform`. It selects exactly one platform subdirectory (or `library`) based on config flags.

### Important Symbols / Configuration
- `CONFIG_LIBRARY`: short-circuits to `add_subdirectory(library)` and `return()`.
- Platform selectors:
  - `CONFIG_TIGERLAKE` → `tigerlake`
  - `CONFIG_IMX8 || CONFIG_IMX8X` → `imx8`
  - `CONFIG_IMX8M` → `imx8m`
  - `CONFIG_IMX8M_CM7` → `imx8m_cm7`
  - `CONFIG_IMX8ULP` → `imx8ulp`
  - `CONFIG_AMD` → `amd`
  - `CONFIG_MT8186` / `MT8188` / `MT8195` / `MT8196` / `MT8365` → matching MTK dirs
  - `PLATFORM STREQUAL "qemu_xtensa"` → `qemu_xtensa`

### Dependencies
- Depends on Kconfig/CMake config symbols being exported as `CONFIG_*`.
- Depends on presence of corresponding subdirectories and their own CMake logic.
- `CONFIG_AMD` is a family-level selector (multiple AMD SoCs converge to one directory).

### Integration Role
Bridges Kconfig platform choice to concrete source inclusion; effectively defines which platform implementation is compiled into firmware/library artifacts.

### Risks
- No fallback/`else`: if no condition matches, platform sources are not added.
- Ordering matters (`elseif` chain): broad flags (e.g., family-level) can mask more specific options if introduced incorrectly.
- New Kconfig platforms require synchronized updates here, or they build with missing platform code.

### Study Notes
- Track one-to-one (or many-to-one) mapping between `CONFIG_*` and platform dirs.
- Verify new platform enablement in both Kconfig and this router during bring-up.

---

## FILE: `sources/multimedia/sof/src/platform/Kconfig`

### Purpose
Defines platform selection and platform-related capability matrix for SOF builds (Intel/ACE/cAVS, NXP i.MX, AMD ACP, MediaTek, host/library/Zephyr-posix paths), plus shared platform runtime knobs.

### Important Symbols / Configuration
- **Primary platform choice** (`choice "Platform"`, optional):
  - Intel: `TIGERLAKE`, `METEORLAKE`, `LUNARLAKE`, `PANTHERLAKE`, `WILDCATLAKE`, `NOVALAKE`
  - Host/library: `LIBRARY`, `LIBRARY_STATIC`, `ZEPHYR_POSIX`
  - NXP: `IMX8`, `IMX8X`, `IMX8M`, `IMX8M_CM7`, `IMX8ULP`, `IMX93_A55`, `IMX95`
  - AMD: `RENOIR`, `REMBRANDT`, `VANGOGH`, `ACP_6_3`, `ACP_7_0`
  - MediaTek: `MT8186`, `MT8188`, `MT8195`, `MT8365`, `MT8196`, plus Zephyr `MTK`
- **Family/capability selectors**:
  - `INTEL`, `IMX`, `MEDIATEK`, `AMD`, `CAVS`, `ACE`, `CAVS_VERSION_*`, `ACE_VERSION_*`
- **Core topology**:
  - `MP_MAX_NUM_CPUS` (non-Zephyr module path), `MAX_CORE_COUNT`, `CORE_COUNT`, `MULTICORE`
- **Memory/power knobs**:
  - `HP_MEMORY_BANKS`, `LP_MEMORY_BANKS`, `LP_SRAM`, `L1_DRAM*`, `L3_HEAP`, `CAVS_USE_LPRO_IN_WAITI`
- **Signing/output and timing**:
  - `RIMAGE_SIGNING_SCHEMA` default mapping by platform
  - `SYSTICK_PERIOD`, `HAVE_AGENT`, `AGENT_PANIC_ON_DELAY`, `SECONDARY_CORE_DISABLING_TIMEOUT`
- **Feature toggles**:
  - `KCPS_DYNAMIC_CLOCK_CONTROL`, `AMS`, `INCOHERENT`, `LL_WATCHDOG`, `FORCE_DMA_COPY_WHOLE_BLOCK`

### Dependencies
- Extensive `select`-based dependency propagation (interrupt levels, DMA style, platform traits, Zephyr logging, output format).
- Conditional blocks:
  - Fuzzing settings only under `ZEPHYR_POSIX && ARCH_POSIX_LIBFUZZER`
  - `MP_MAX_NUM_CPUS` only when `!ZEPHYR_SOF_MODULE`
  - `INCOHERENT` options scoped to `XTENSA`
- Toolchain/build integration via symbols like `BUILD_OUTPUT_BIN`, `HOST_PTABLE`, `SOF_ZEPHYR_NO_SOF_CLOCK`.

### Integration Role
This is the authoritative platform feature contract: it drives compile-time feature inclusion, platform family behavior, firmware signing schema selection, and indirectly CMake platform directory selection via generated `CONFIG_*` symbols.

### Risks
- `choice ... optional` can leave no platform selected; downstream must tolerate empty selection.
- `select` chains can force symbols without validating their own dependencies (classic Kconfig risk).
- Drift risk between this file and CMake router (`src/platform/CMakeLists.txt`) for newly added platforms (e.g., symbols present here but not routed there).
- Shared schema mapping (`RIMAGE_SIGNING_SCHEMA`) is manual and can go stale.
- Some defaults are platform-specific (`FORCE_DMA_COPY_WHOLE_BLOCK`, memory banks); wrong defaults can cause performance/behavior regressions.

### Study Notes
- Build mental model in layers: platform choice → family selector (`INTEL/IMX/...`) → capability selects → runtime knobs.
- Audit platform addition workflow: add `config`, add signing schema default, ensure CMake routing, validate toolchain/output selects.
- For debugging odd enablement, inspect `select` provenance first (who forces a symbol), then conditional scopes.

