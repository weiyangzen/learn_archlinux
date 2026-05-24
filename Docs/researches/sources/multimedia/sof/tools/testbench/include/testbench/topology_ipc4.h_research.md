# Research: sources/multimedia/sof/tools/testbench/include/testbench/topology_ipc4.h

Source group: `group-026175-572dd9d4cd3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/testbench/include/testbench/file.h`

**Purpose**
Defines core data model and helper APIs for testbench “file component” behavior (read/write/duplex audio file endpoints in pipelines).

**Important symbols / configuration**
- `FILE_MAX_COPIES_TIMEOUT`: timeout threshold for repeated copy attempts.
- Sample conversion macros:
  - `FILE_BYTES_TO_S16_SAMPLES(s)`
  - `FILE_BYTES_TO_S32_SAMPLES(s)`
- `tb_file_uuid`: static UUID identifying this component type.
- Enums:
  - `enum file_mode`: `FILE_READ`, `FILE_WRITE`, `FILE_DUPLEX`
  - `enum file_format`: `FILE_TEXT`, `FILE_RAW`
- `struct file_state`: runtime state (handles, mode, format, rate/channels, EOF/failure/timeout flags, copy counters).
- `struct file_comp_data`: wrapper used by copier gateway, includes frame format, container size, selected processing callback (`file_func`), and max-limit fields.
- Inline adapters between copier private data and file component data:
  - `get_file_comp_data()`
  - `file_set_comp_data()`

**Dependencies**
- C stdint and `FILE*` (implies stdio use from including C units).
- SOF types: `sof_uuid`, `sof_ipc_frame`, `audio_stream`, `copier_data`, `ipcgtw_data`.

**Integration role**
Acts as the contract between topology/copier logic and concrete file I/O processing code. `file_func` allows runtime dispatch based on mode/format/frame layout.

**Risks**
- Raw casts in inline helpers assume `ccd->ipcgtw_data` always points to a valid `file_comp_data`.
- `char *fn` ownership/lifetime not documented here.
- `FILE_TEXT` vs `FILE_RAW` semantics are declared but not described, so behavior must be confirmed in implementation.
- Timeout/copy counters can mask stalls if thresholds are mis-tuned.

**Study notes**
Trace where `file_func` is assigned and where `reached_eof`, `write_failed`, `copy_timeout` are consumed; these are key to stop/loop behavior in tests.

---

### `sources/multimedia/sof/tools/testbench/include/testbench/file_ipc4.h`

**Purpose**
Defines IPC4-specific configuration payload layout for file modules.

**Important symbols / configuration**
- `struct ipc4_file_config`:
  - `rate`, `channels`, `fn`, `mode`, `frame_fmt`, `direction`.
- `struct ipc4_file_module_cfg`:
  - embeds `ipc4_base_module_cfg` + `ipc4_file_config`.
  - marked `__packed __aligned(8)` for ABI layout constraints.

**Dependencies**
- IPC topology and IPC4 base config headers:
  - `<ipc/topology.h>`
  - `<ipc4/base-config.h>`

**Integration role**
Carries host/testbench file endpoint configuration into IPC4 module instantiation/config flow.

**Risks**
- Contains pointer `char *fn` inside an IPC config struct; cross-boundary serialization assumptions must be validated (pointer validity scope).
- Packed/aligned ABI structs are sensitive to compiler/architecture differences.

**Study notes**
Confirm in implementation whether `fn` is copied into shared payload or dereferenced locally only; this affects portability and correctness.

---

### `sources/multimedia/sof/tools/testbench/include/testbench/topology_ipc4.h`

**Purpose**
Declares IPC4 topology/pipeline management APIs and constants used by testbench.

**Important symbols / configuration**
- Size limits:
  - `TB_IPC4_MAX_TPLG_OBJECT_SIZE` (4096)
  - `TB_IPC4_MAX_MSG_SIZE` based on `MAILBOX_DSPBOX_SIZE + sizeof(ipc4_module_large_config)`.
- Module IDs for canonical testbench blocks (`MIXIN`, `MIXOUT`, `PGA`, `SRC`, `ASRC`, `PROCESS`, file AIF/DAI in/out IDs).
- `enum tb_pin_type`: input/output pin direction.
- API surface for lifecycle and configuration:
  - pipeline/route setup/free/state transitions
  - widget setup (`base_config`, IPC)
  - control send helpers (`tb_send_volume_control`, `tb_send_alsa_control`, `tb_send_bytes_data`)
  - format matching and instance ID lookup.

**Dependencies**
- IPC4 base config, mailbox-related constants, topology parser types (`tplg_*`), and testbench core structs from `utils.h`.

**Integration role**
This is the IPC4 orchestration interface: creation, config, linking, runtime state transitions, and control-plane messaging for testbench pipelines.

**Risks**
- Hardcoded module IDs assume stable mapping with firmware/plugin side.
- Message size limit coupling to mailbox size can break with ABI changes.
- Multiple setup functions imply strict call ordering; incorrect sequence can cause partially configured graphs.

**Study notes**
Map call graph from `tb_set_up_all_pipelines()`/startup path to these declarations to capture required ordering and error rollback behavior.

---

### `sources/multimedia/sof/tools/testbench/include/testbench/trace.h`

**Purpose**
Minimal interface for runtime trace control in testbench.

**Important symbols / configuration**
- `tb_enable_trace(unsigned int log_level)`
- `tb_check_trace(unsigned int log_level)`

**Dependencies**
- `<stdbool.h>`.

**Integration role**
Centralizes log-level gating so components can cheaply check whether to emit trace output.

**Risks**
- No documented log-level scheme in header; interpretation must match implementation and callers.
- Global/shared trace state may be non-thread-safe unless externally serialized.

**Study notes**
Find where `tb_check_trace()` is used to understand effective verbosity boundaries and performance impact.

---

### `sources/multimedia/sof/tools/testbench/include/testbench/utils.h`

**Purpose**
Primary shared header for testbench global constants, runtime state, control metadata, and cross-module utility APIs.

**Important symbols / configuration**
- Limits and buffers (`TB_MAX_INPUT_FILE_NUM`, `TB_MAX_PIPELINES_NUM`, `TB_MAX_BYTES_DATA_SIZE`, etc.) define capacity boundaries.
- `struct file_comp_lookup`: maps topology IDs/instance/pipeline to `file_state`.
- `struct tb_ctl`: normalized control object with topology control union (`mixer/enum/bytes`) plus module/instance metadata and volume table.
- `struct tb_glb_state`: global control registry snapshot (`SOF_MAGIC`, control count, pointer).
- IPC4-only (`#if CONFIG_IPC_MAJOR_4`):
  - queue descriptor `tb_mq_desc`
  - stream config `tb_config`
  - IPC4 runtime lists and IDs in `testbench_prm`.
- `struct testbench_prm`: main global runtime context (files, topology, controls, pipeline ids, scheduling params, format/rate/channels, IPC4 lists/queues/configs).
- Heap profiling:
  - `struct tb_heap_usage_record`
  - `tb_collect_heap_usage(...)`
- Large API set for topology load/parse/setup, pipeline state ops, control parsing/apply, scheduling checks, stats/debug/time helpers.

**Dependencies**
- Topology parser and ALSA topology control structs (`snd_soc_tplg_*`).
- SOF core/types (`sof_uuid`, `ipc`, `pipeline`, `sof`).
- Standard C types, `FILE`, `timespec`, list infrastructure for IPC4 path.

**Integration role**
Serves as the central contract between CLI/config parsing, topology handling, file components, control-plane operations, pipeline runtime, and profiling/debug tooling.

**Risks**
- Many fixed-size arrays and char limits can truncate or overflow if not consistently validated in source.
- `testbench_prm` is highly coupled and monolithic (noted by TODO), increasing regression risk when extending features.
- Mixed ownership of pointers (`char*`, `ctl->data`, file names, topology objects) requires careful lifecycle discipline.
- Compile-time split by `CONFIG_IPC_MAJOR_4` can create behavior drift between IPC major versions.

**Study notes**
Prioritize tracing `testbench_prm` initialization/teardown paths (`tb_setup`, `tb_free`, `tb_free_topology`) and all places that mutate `input/output_file_index`, pipeline arrays, and control structures to understand state consistency guarantees.

