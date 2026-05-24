# Research: sources/multimedia/sof/src/module/CMakeLists.txt

Source group: `group-025917-e10b21ff7f3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/module/CMakeLists.txt`

### Purpose
Build-system entrypoint for the `src/module` subtree.

### Important symbols/configuration
- `add_subdirectory(audio)`: only explicit build inclusion here; delegates all module-related compilation logic to `src/module/audio`.

### Dependencies
- CMake project context (parent `CMakeLists.txt` must include this directory).
- The `audio/` subdirectory must contain valid CMake targets.

### Integration role
- Acts as a thin router: this file itself defines no targets, but ensures the module audio framework is part of the overall SOF build graph.

### Risks
- If `audio/` is renamed/removed without updating this line, configuration fails.
- Because this file is minimal, visibility into what gets built depends entirely on downstream CMake in `audio/`.

### Study notes
- Next high-value read: `sources/multimedia/sof/src/module/audio/CMakeLists.txt` to enumerate actual targets, compile flags, and conditional options.

---

## FILE: `sources/multimedia/sof/src/module/README.md`

### Purpose
Architecture documentation for SOF’s modern Audio Processing Module API (`src/module` + `src/include/module`), explaining how DSP modules are decoupled from scheduler/OS details and can be static or Zephyr LLEXT loadable.

### Important symbols/configuration
- Core interfaces:
  - `struct module_interface` with ops: `init`, `prepare`, `process`, `reset`, `free`, `set_configuration`.
  - `struct processing_module` as runtime instance/state/resources holder.
- State model:
  - `enum module_state`: `MODULE_DISABLED` → `MODULE_INITIALIZED` → `MODULE_IDLE` → `MODULE_PROCESSING` (with reset/free/stop transitions).
- Data path contract:
  - Source APIs: `source_get_data_s16/s32`, `source_release_data`.
  - Sink APIs: `sink_get_buffer_s16/s32`, `sink_commit_buffer`.
- System glue:
  - Module Adapter (`src/audio/module_adapter`) mediates IPC, lifecycle, resource management, and scheduler compatibility (`comp_dev` facade).

### Dependencies
- SOF pipeline scheduler + legacy `comp_dev` compatibility layer.
- IPC command flow for create/config/trigger/free.
- Source/sink API implementations in `src/module/audio/source_api.c` and `sink_api.c`.
- Zephyr LLEXT infrastructure for dynamic module loading (as documented).

### Integration role
- Defines the contract boundary between SOF core runtime and DSP algorithm implementations.
- Enables reusable module implementations across deployment forms by centralizing lifecycle, memory, and buffer orchestration in the adapter.

### Risks
- Documentation drift risk: README state machine/API semantics may diverge from code.
- Lifecycle misuse risk: modules must obey strict state transitions; invalid transitions can cause resource leaks or unstable processing.
- Buffer accounting risk: mismatch between requested/consumed/committed frame counts can corrupt stream flow.
- Concurrency/locking correctness is implied but not detailed here; behavior depends on adapter/source/sink implementations.

### Study notes
- Verify README claims against:
  - `src/include/module/*` (exact struct/function signatures),
  - `src/audio/module_adapter/*` (real state machine enforcement),
  - `src/module/audio/source_api.c` and `sink_api.c` (locking and frame accounting details).
- Track whether `set_configuration` timing constraints are enforced (init-time vs runtime reconfiguration).

