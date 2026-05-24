# Research: sources/multimedia/sof/scripts/cmake/version-build-counter.cmake

Source group: `group-025704-8b2a0f04b09c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/scripts/cmake/defconfigs.cmake`
- **Purpose:** Discovers architecture defconfig files and creates per-config build targets (including override configs).
- **Important symbols/config:** `DEFCONFIGS_DIRECTORY`, `DEFCONFIG_PATHS`, `OVERRIDE_DEFCONFIGS_DIRECTORY`, `DOT_CONFIG_PATH`, `ARCH`, `PYTHON3`, `GENERATED_DIRECTORY`.
- **Dependencies:** `scripts/kconfig/olddefconfig.py`, `scripts/kconfig/overrideconfig.py`, top-level `Kconfig`, CMake `-E copy/-E env`.
- **Integration role:** Enables `make/ninja <name>_defconfig` and `<name>_overridedefconfig`; included from `kconfig.cmake`.
- **Risks:** `file(GLOB ...)` can miss intent if naming conventions drift; depends on env vars and Python scripts being valid.
- **Study notes:** Adds `CMAKE_CONFIGURE_DEPENDS` on config directory to improve reconfigure behavior when configs change.

## `sources/multimedia/sof/scripts/cmake/dist.cmake`
- **Purpose:** Builds a release tarball from `git archive`, injects `.tarball-version`, then gzips to `.tgz`.
- **Important symbols/config:** `TAR_BASENAME=sof-${GIT_TAG}`, `TARBALL_PATH_TMP`, `TARBALL_PATH`, `TARBALL_VERSION_FILE_NAME`, `GIT_LOG_HASH`.
- **Dependencies:** `git`, `tar`, `gzip`, variables produced by `version.cmake`.
- **Integration role:** `dist` custom target for release artifact creation in build dir.
- **Risks:** Requires git checkout context; only tracked files are archived; version changes require CMake cache rebuild (`rebuild_cache` comment warns this).
- **Study notes:** Writes `.tarball-version` both in build root and inside tarball prefix directory.

## `sources/multimedia/sof/scripts/cmake/git-hooks.cmake`
- **Purpose:** Installs repo-local git hook symlinks if hooks are missing.
- **Important symbols/config:** `.git` presence gate; `pre_commit_hook`, `post_commit_hook`; non-Unix shell availability check.
- **Dependencies:** `ln`, shell support (`sh` probe on non-Unix).
- **Integration role:** Developer workflow hygiene (pre/post-commit automation).
- **Risks:** Existing hooks are intentionally not replaced; symlink command assumes Unix-like tooling even after limited host checks.
- **Study notes:** Safe-by-default behavior: only links when target hook file does not exist.

## `sources/multimedia/sof/scripts/cmake/git-submodules.cmake`
- **Purpose:** Validates expected submodule state and warns/fails on common submodule problems.
- **Important symbols/config:** `TOMLC99_MAKE`, env escape hatch `I_KNOW_SUBMODULES`, gates `BUILD_UNIT_TESTS`, `CONFIG_LIBRARY`.
- **Dependencies:** `find_package(Git)`, `git submodule status --recursive`.
- **Integration role:** Configure-time guardrail for required `tools/rimage/tomlc99` content.
- **Risks:** Status-warning heuristic can be noisy; fatal stop if required submodule content missing in non-test/non-library builds.
- **Study notes:** Also warns that legacy `rimage` submodule at repo root is deprecated and ignored.

## `sources/multimedia/sof/scripts/cmake/kconfig.cmake`
- **Purpose:** Central Kconfig orchestration: initial `.config` discovery/generation plus interactive and regeneration targets.
- **Important symbols/config:** `INIT_CONFIG`, `INIT_CONFIG_found`, `DOT_CONFIG_PATH`, `CONFIG_H_PATH`, `ARCH`, `CC_VERSION_TEXT`, `GENERATED_DIRECTORY`.
- **Dependencies:** Python Kconfig scripts (`genconfig.py`, `menuconfig.py`, `olddefconfig.py`, `alldefconfig.py`, `savedefconfig.py`, `overrideconfig.py`), top-level `Kconfig`, includes `defconfigs.cmake`.
- **Integration role:** Bridges configure-time config bootstrapping and build-time targets (`menuconfig`, `genconfig`, `olddefconfig`, etc.).
- **Risks:** First-run `INIT_CONFIG` is intentionally “latched”; later `-DINIT_CONFIG=...` is ignored for that build dir; failures in external scripts stop config/build flow.
- **Study notes:** Explicitly separates configure-time `.config` generation from build-time header regeneration (`genconfig` target).

## `sources/multimedia/sof/scripts/cmake/llext_write_uuids.cmake`
- **Purpose:** Extracts UUID entries from `rimage_config.toml` and writes normalized uppercase UUID list.
- **Important symbols/config:** `${ZEPHYR_BINARY_DIR}/${MODULE}_llext/rimage_config.toml`, output `${MODULE}_llext/llext.uuid`.
- **Dependencies:** TOML file containing `uuid = "..."` lines; CMake regex/string ops.
- **Integration role:** Produces module UUID manifest consumed by LLEXT-related packaging/integration steps.
- **Risks:** Regex is strict (hex+hyphen only); malformed or differently formatted UUID lines may be skipped/misparsed.
- **Study notes:** Recreates output from scratch (`file(REMOVE)` then append loop).

## `sources/multimedia/sof/scripts/cmake/misc.cmake`
- **Purpose:** Shared helper functions/macros for config parsing, optimization flags, conditional source/list wiring, static-lib registration, and relative-path compile definitions.
- **Important symbols/config:** `read_kconfig_config()`, `get_optimization_flag()`, `is_zephyr()`, `add_local_sources_ifdef()`, `sof_list_append_ifdef()`, `add_local_sources()`, `sof_add_static_library()`, `sof_append_relative_path_definitions()`.
- **Dependencies:** `CONFIG_*` variables from Kconfig, `CONFIG_H_PATH`, expected interface target `sof_static_libraries`.
- **Integration role:** Utility layer reused across CMakeLists to reduce duplication and keep Zephyr compatibility patterns aligned.
- **Risks:** Macro condition checks rely on defined vars; imported static-lib path validity is not validated here.
- **Study notes:** `add_local_sources()` sets `OBJECT_DEPENDS` on generated config header to keep source objects sensitive to config header updates.

## `sources/multimedia/sof/scripts/cmake/uuid-registry.cmake`
- **Purpose:** Generates `uuid-registry.h` with context-specific paths/targets across multiple SOF build environments.
- **Important symbols/config:** environment switch via `is_zephyr()` and `PROJECT_NAME`; `TOPDIR`, `UUID_REG_H`, `DEP_TARGET`.
- **Dependencies:** `scripts/gen-uuid-reg.py`, `uuid-registry.txt`, `PYTHON_EXECUTABLE`.
- **Integration role:** Adds `uuid_reg_h` target and hooks it into environment-specific dependency target.
- **Risks:** Multi-environment branching is brittle if project naming/target naming changes; dependency mapping must stay synchronized with each build flavor.
- **Study notes:** Handles “legacy SOF / CONFIG_LIBRARY”, Zephyr module build, SOF tools, and tplg parser as separate execution contexts.

## `sources/multimedia/sof/scripts/cmake/version-build-counter.cmake`
- **Purpose:** Persists and increments firmware build counter (`SOF_BUILD`) via `.build` file.
- **Important symbols/config:** `BUILD_COUNTER_PATH`, `SOF_BUILD`, `sof_add_build_counter_rule()`, `BUILD_COUNTER_INCREMENT`.
- **Dependencies:** Target `sof` (post-build hook), script-mode self-invocation through `cmake -P`.
- **Integration role:** Included by `version.cmake`; provides build number for generated version header.
- **Risks:** Zephyr path explicitly does not increment at build time; counter file corruption resets to `1` with warning; modulo wrap at `65536`.
- **Study notes:** Initializes missing counter file to `1`, then increment path writes `(SOF_BUILD + 1) % 65536`.

## `sources/multimedia/sof/scripts/cmake/version.cmake`
- **Purpose:** Resolves version metadata and source hash, then generates/refreshes `version.h` and a build-time `check_version_h` target.
- **Important symbols/config:** `GIT_TAG`, `GIT_LOG_HASH`, `SOF_MAJOR/MINOR/MICRO`, `SOF_TAG`, `SOF_SRC_HASH`, `SOF_BUILD`, `VERSION_H_PATH`, `.tarball-version`.
- **Dependencies:** git commands (`describe`, `log`, `ls-files`, `hash-object`), `versions.json`, `version-build-counter.cmake`.
- **Integration role:** Core version identity provider for firmware/tooling; used both at configure-time and via recursive script-mode execution at build-time.
- **Risks:** Many `execute_process()` calls are non-fatal by default; shallow/non-git environments trigger fallbacks; source-hash method is documented as imperfect.
- **Study notes:** Uses write-if-changed logic to avoid unnecessary rebuilds when header content is unchanged.

## `sources/multimedia/sof/scripts/cmake/xtensa-platform.cmake`
- **Purpose:** Forces C and ASM object output extension to `.o`.
- **Important symbols/config:** `CMAKE_C_OUTPUT_EXTENSION`, `CMAKE_ASM_OUTPUT_EXTENSION`.
- **Dependencies:** Consumed as `CMAKE_USER_MAKE_RULES_OVERRIDE` by Xtensa toolchain config.
- **Integration role:** Normalizes artifact naming for Xtensa toolchain behavior.
- **Risks:** Minimal; assumes `.o` is correct for all relevant generators/tool invocations.
- **Study notes:** Very small but important for toolchain consistency.

## `sources/multimedia/sof/scripts/cmake/xtensa-toolchain.cmake`
- **Purpose:** Defines Xtensa cross-toolchain setup, including scan-build special mode and compiler/tool discovery.
- **Important symbols/config:** `TOOLCHAIN` (required), `CROSS_COMPILE`, `BUILD_CLANG_SCAN`, `SOF_CC_BASE`, `XCC`, `XCC_TOOLS_VERSION`.
- **Dependencies:** Cross tools in `PATH` (`ld`, `ar`, `ranlib`, `objcopy`, `objdump`), optional xt compiler `--show-config`.
- **Integration role:** Toolchain entry point for Xtensa builds; sets forced compiler/system identity and related CMake find-root behavior.
- **Risks:** Forced compiler IDs bypass normal detection safeguards; missing tools are not hard-failed immediately here; version regex parsing can fail and degrade metadata quality.
- **Study notes:** For `TOOLCHAIN=xt`, marks `XCC` path and derives tool version from compiler config output; scan-build mode intentionally unsets C compiler for proxying.

