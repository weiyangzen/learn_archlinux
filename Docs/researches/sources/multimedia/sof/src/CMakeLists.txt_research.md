# Research: sources/multimedia/sof/src/CMakeLists.txt

Source group: `group-025712-8e72d4d3c9c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/CMakeLists.txt`

**Purpose**
- Top-level source build orchestrator for `src/`; defines which subsystem directories are compiled and when.
- Encodes build composition rules for normal firmware vs library-focused builds.

**Important symbols / configuration**
- Always included: `platform`, `arch`, `ipc`, `audio`, `lib`, `math`, `module`, `drivers`.
- Conditional includes:
- `CONFIG_SAMPLES` → `samples`
- `CONFIG_TRACE` → `trace`
- `CONFIG_PROBE` → `probe`
- `CONFIG_MULTICORE` → `idc`
- `CONFIG_LOADABLE_MODULES` → `library_manager`
- Early exit: `if(CONFIG_LIBRARY) return()` prevents adding `debug`, `init`, `schedule` and later optional runtime subsystems.

**Dependencies and build flow**
- Relies on CMake cache/config symbols (`CONFIG_*`) likely generated from Kconfig/Kbuild-style config.
- Subdirectory order implies layering: low-level architecture/platform first, then IPC/audio/libs/math/modules/drivers, then runtime/control/debug pieces.

**Integration role**
- Central gatekeeper for compilation scope of the SOF `src` tree.
- Bridges configuration system to actual compilation units.

**Risks / gotchas**
- `CONFIG_LIBRARY` changes build shape substantially; accidental enablement can silently omit runtime pieces.
- Config/build drift risk if new Kconfig symbols are added without matching `add_subdirectory(...)` logic (or vice versa).
- Conditional feature directories must tolerate being entirely excluded.

**Study notes**
- Track where `CONFIG_LIBRARY` is set and why.
- Compare this file periodically with `src/Kconfig` includes to detect stale or asymmetric feature wiring.


### FILE: `sources/multimedia/sof/src/Kconfig`

**Purpose**
- Aggregates subsystem Kconfig files for `src` using `rsource`, defining the configuration surface for this part of the project.

**Important symbols / configuration structure**
- Imports config trees for: `arch`, `platform`, `drivers`, `audio`, `trace`, `probe`, `samples`, `schedule` (plus `schedule/Kconfig.threads_prio`), `idc`, `ipc`, `math`, `library_manager`.
- Imports debug-specific config fragments:
- `debug/telemetry/Kconfig`
- `debug/debug_stream/Kconfig`
- `debug/tester/Kconfig`

**Dependencies**
- Depends on each referenced file existing and being parseable.
- Uses `rsource`, so relative path handling and file presence are strict at parse time.

**Integration role**
- Single entrypoint for configuration menu composition under `src`.
- Feeds symbols consumed by CMake conditions in `src/CMakeLists.txt` (`CONFIG_TRACE`, `CONFIG_PROBE`, `CONFIG_MULTICORE`, `CONFIG_SAMPLES`, `CONFIG_LOADABLE_MODULES`, `CONFIG_LIBRARY`).

**Risks / gotchas**
- Inclusion here is broad/unconditional, while actual compilation is conditional in CMake; mismatch can expose options that do not build in some modes if guards are inconsistent.
- Debug config is split across multiple sub-Kconfig files; ownership fragmentation can make option discovery harder.

**Study notes**
- Map each top-level `rsource` to corresponding build directory logic in CMake for consistency checks.
- Inspect whether `trace/probe/samples/idc/library_manager` Kconfig menus self-guard on the same `CONFIG_*` symbols used by CMake.

