# Research: sources/multimedia/sof/lmdk/cmake/xtensa-toolchain.cmake

Source group: `group-025693-d466289e1869`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/lmdk/cmake/build.cmake`

- **Purpose:** Top-level LMDK build orchestration. Validates `MODULES_LIST`, builds shared SOF module support (`sof` static lib), builds each module executable, generates per-module linker scripts, then packages `.mod` artifacts into a signed SOF image via `rimage`.
- **Important symbols/config:**
  - `MODULES_LIST` (required): module subdirs/targets to build.
  - `HPSRAM_ADDR` (required per module target property): base virtual address input for linker script generation.
  - `SIGNING_KEY`, `TOML`, `RIMAGE_INSTALL_DIR`: inputs to final packaging/signing.
  - Outputs: `${PROJECT_NAME}_noextmft`, `${PROJECT_NAME}.bin`, per-module `${MOD_NAME}.mod`, map files.
- **Dependencies:**
  - Includes `config.cmake`.
  - Uses SOF headers and `src/module` APIs from `SOF_BASE`.
  - Uses Xtensa binutils via `CMAKE_OBJCOPY`.
  - Requires external `rimage` binary (`find_program` with install/hint paths).
- **Integration role:** Core pipeline glue between module compilation, linker layout generation (`ldscripts.cmake` pre-link), `.module` section flag rewriting, and final firmware-style module bundle creation.
- **Risks:**
  - Hard fail if required vars/properties missing (`MODULES_LIST`, `HPSRAM_ADDR`, `SIGNING_KEY`).
  - `--no-undefined` + strict unresolved-symbol flags can break builds on minor ABI drift.
  - Final image correctness depends on `TOML` and section-flag mutation (`.module=noload,readonly`) being aligned with rimage expectations.
  - Address collisions are possible if module `HPSRAM_ADDR` values are poorly managed.
- **Study notes:**
  - This file assumes module CMakeLists set target properties (especially `HPSRAM_ADDR`) before pre-link step.
  - `add_executable(${MODULE})` implies module outputs are ELF-like loadable units, later transformed into `.mod`.

## `sources/multimedia/sof/lmdk/cmake/config.cmake`

- **Purpose:** Shared configuration/bootstrap for LMDK CMake scripts; enforces signing key presence and normalizes key root paths.
- **Important symbols/config:**
  - `SIGNING_KEY` must be defined before include.
  - `LMDK_BASE`, `SOF_BASE`, `RIMAGE_INCLUDE_DIR` are derived via `cmake_path(... ABSOLUTE_PATH ... NORMALIZE)`.
  - `add_local_sources(target ...)` helper resolves relative paths to `CMAKE_CURRENT_SOURCE_DIR`.
  - `is_zephyr(ret)` always returns `FALSE`.
- **Dependencies:**
  - Relies only on CMake built-ins; path conventions tie this kit to adjacent SOF repo layout.
- **Integration role:** Common include consumed by build scripts to guarantee consistent path roots and helper behavior across module CMakeLists.
- **Risks:**
  - Hardcoded relative topology (`LMDK_BASE/..` for `SOF_BASE`) can break if repo layout changes.
  - `is_zephyr` stub may hide incompatibilities if reused in mixed build contexts.
- **Study notes:**
  - `add_local_sources` is compatibility-oriented (older `target_sources` path handling), so module CMake files can stay concise.

## `sources/multimedia/sof/lmdk/cmake/ldscripts.cmake`

- **Purpose:** Generates per-module linker script (`elf32xtensa.x`) from template/includes, parameterized by module name and `HPSRAM_ADDR`.
- **Important symbols/config:**
  - Required CLI defs: `MODULE`, `HPSRAM_ADDR`.
  - Computes `HPSRAM = HPSRAM_ADDR + 9*4096` (manifest/header reservation logic).
  - Writes `${MODULE}_ldscripts/elf32xtensa.x` and includes multiple fragment scripts (`text`, `data`, `bss`, `xt`, `guard`, etc.).
  - Uses `configure_file` for `memory_header_linker_script.txt.in`.
- **Dependencies:**
  - Invoked by `build.cmake` as a `PRE_LINK` custom command.
  - Depends on linker-fragment files under `cmake/ldscripts/`.
- **Integration role:** Encodes module memory layout and section ordering constraints required by SOF loader/rimage, especially `.buildinfo` placement and `.module` retention.
- **Risks:**
  - Address math/offset assumptions are fixed and opaque; wrong `HPSRAM_ADDR` propagates into runtime load failures.
  - Missing/changed fragment files will silently alter link behavior if not validated.
- **Study notes:**
  - Comments document critical ABI contracts: base FW reads API version at text offset 0 and needs non-GC’d `.module`.

## `sources/multimedia/sof/lmdk/cmake/xtensa-toolchain.cmake`

- **Purpose:** Cross-compilation toolchain definition for Xtensa targets; locates compilers/binutils and constrains CMake find behavior.
- **Important symbols/config:**
  - Required input: `XTENSA_TOOLCHAIN_PATH` (CMake var or env var).
  - `CROSS_COMPILE` prefix fixed to `xt-`; expects tool names like `xt-clang`, `xt-ld`, `xt-objcopy`.
  - `TOOLCHAIN_BASE = <XTENSA_TOOLCHAIN_PATH>/XtensaTools`.
  - `XTENSA_ELF_ROOT` set as find root; library/include searches restricted to root.
- **Dependencies:**
  - Requires Xtensa SDK layout with `XtensaTools/bin` and `xtensa-elf`.
  - CMake `find_program(... NO_DEFAULT_PATH REQUIRED)` makes discovery strict.
- **Integration role:** Enables deterministic cross tool selection for all module builds and post-processing tools used elsewhere in this pipeline.
- **Risks:**
  - Very strict pathing breaks if vendor toolchain layout differs.
  - Fixed `xt-` prefix may not match all installations (`xcc`/`clang` variants can differ by distro/version).
  - `NO_DEFAULT_PATH` prevents fallback to system-installed tools, which is good for reproducibility but brittle for onboarding.
- **Study notes:**
  - `CMAKE_TRY_COMPILE_PLATFORM_VARIABLES XTENSA_TOOLCHAIN_PATH` ensures try-compile checks inherit toolchain path state, avoiding confusing configure-time probe failures.

