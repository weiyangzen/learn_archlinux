# Research: sources/multimedia/sof/src/audio/codec/CMakeLists.txt

Source group: `group-025739-e898cb5e4ad7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/codec/CMakeLists.txt`

- **Purpose**: Wires DTS codec sources/libs into the Zephyr build path for SOF codec abstraction.
- **Important symbols/config**:
  - `is_zephyr(zephyr)` gates all logic.
  - `CONFIG_DTS_CODEC` controls whether DTS support is included.
  - `CONFIG_DTS_CODEC STREQUAL "m" AND DEFINED CONFIG_LLEXT` chooses loadable-extension flow.
  - `CONFIG_DTS_CODEC_STUB` chooses stub source vs real prebuilt library.
- **Build behavior**:
  - Module (`m`) + `CONFIG_LLEXT`: `add_subdirectory(dts/llext ...)` and `add_dependencies(app dts)`.
  - Non-module DTS enabled: compile `dts/dts.c`; if stub enabled add `dts/dts_stub.c`; else import `libdts-sof-interface-i32.a` as `DtsCodec`.
  - `return()` exits early for Zephyr branch; non-Zephyr branch has no actions in this file.
- **Dependencies**:
  - Zephyr CMake helpers (`zephyr_library_sources`, `zephyr_library_import`).
  - External binary: `${sof_top_dir}/third_party/lib/libdts-sof-interface-i32.a`.
  - DTS llext subtree: `dts/llext`.
- **Integration role**: Central switchboard deciding whether DTS is linked as source, stub, prebuilt static archive, or llext module.
- **Risks**:
  - Real DTS build fails if prebuilt archive is absent/mismatched.
  - `tristate` string checks (`"m"`) can be fragile if config semantics change.
  - No visible fallback for non-Zephyr builds in this file.
- **Study notes**:
  - Inspect `dts/llext` CMake and target name `dts` for module loading path.
  - Verify ABI/arch compatibility of `libdts-sof-interface-i32.a`.

## `sources/multimedia/sof/src/audio/codec/Kconfig`

- **Purpose**: Defines DTS codec feature toggles and test stub behavior.
- **Important symbols/config**:
  - `DTS_CODEC` (`tristate`): main feature flag.
  - `select DTS_CODEC_STUB if COMP_STUBS`: auto-enables stub in stub/component test contexts.
  - `DTS_CODEC_STUB` (`bool`, `depends on DTS_CODEC`): explicit stub toggle.
- **Dependencies**:
  - External proprietary DTS static library required for non-stub real integration.
  - Mentions Xperi as provider/contact for library access.
- **Integration role**: User/config layer that feeds the CMake decisions for source/stub/library path.
- **Risks**:
  - Enabling `DTS_CODEC` without library availability causes compile/link errors.
  - `select` behavior can hide that CI/stub path differs from production codec behavior.
- **Study notes**:
  - Trace where `COMP_STUBS` is set to understand default test matrix.
  - Confirm how `tristate` (`y/m/n`) is consumed by runtime/loading expectations.

## `sources/multimedia/sof/src/audio/codec/README.md`

- **Purpose**: High-level documentation for codec abstraction/adapters and DTS-specific build/config entry points.
- **Important symbols/configuration called out**:
  - `Kconfig`: `DTS_CODEC`, `DTS_CODEC_STUB`, and prebuilt library requirement.
  - `CMakeLists.txt`: Zephyr + `llext` modular path, static linking path, stub path.
  - Topology config: `tools/topology/topology2/include/components/dts.conf`.
- **Topology details noted**:
  - Defines `dts` widget with `cpc`.
  - Byte control size `2048` with `extctl` operations.
  - Default UUID `4f:c3:5f:d9:0f:37:c7:4a:bc:86:bf:dc:5b:e2:41:e6`.
- **Dependencies**:
  - SOF topology tooling/config files.
  - DTS external codec integration assets.
- **Integration role**: Connects build-time toggles (Kconfig/CMake) with topology-time component instantiation.
- **Risks**:
  - Doc drift risk if topology/CMake/Kconfig evolve independently.
  - External/proprietary dependency may limit reproducible local builds.
- **Study notes**:
  - Cross-check README statements against current `dts.conf` and actual CMake targets.
  - Validate whether UUID/control size are consumed by firmware IPC/control handlers.

