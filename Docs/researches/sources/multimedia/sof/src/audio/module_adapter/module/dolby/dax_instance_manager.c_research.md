# Research: sources/multimedia/sof/src/audio/module_adapter/module/dolby/dax_instance_manager.c

Source group: `group-025776-1c559a0714c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/audio/module_adapter/module/dolby/dax.c`
- **Purpose**
  - Main SOF module-adapter implementation for Dolby DAX processing: lifecycle (`init/prepare/process/reset/free`), control handling, parameter blob parsing, media-format checks, and buffer bridging between SOF streams and DAX core.
- **Important symbols/config**
  - `flag_process()` + masks (`DAX_ENABLE_MASK`, `DAX_PROFILE_MASK`, `DAX_PROCESSING_MASK`, `DAX_RESET_MASK`, `DAX_FREE_MASK`) drive deferred, ordered state updates.
  - `dax_set_param_wrapper()` maps IPC controls/IDs to DAX params and local shadow state (`dax_ctx`).
  - `update_params_from_buffer()` parses packed `module_param` records (size/id/data) with validation.
  - `check_and_update_settings()` enforces update ordering: enable → device/ctc → profile → cp → volume.
  - `sof_dax_set_configuration()` supports IPC4 and legacy IPC paths, including fragmented blob configs.
  - Module registration split: LLEXT manifest path vs built-in `DECLARE_MODULE_ADAPTER`.
- **Dependencies**
  - SOF module adapter APIs (`processing_module`, `sof_source/sink`, blob handler, alloc/free).
  - DAX external API from `dax_inf.h` (`dax_process`, `dax_init`, `dax_set_*`, queries).
  - Atomic ops and Zephyr/non-Zephyr behavior differences.
  - Instance arbitration helpers (`dax_register_user`, `dax_check_and_update_instance`).
- **Integration role**
  - Acts as glue layer between pipeline audio transport and vendor DAX engine, including runtime control plane and safe fallback to pass-through when instance not available.
- **Risks**
  - `dax_buffer_consume()` is O(n) memmove-like shifting per consume; potential CPU overhead for large buffers.
  - `get_params_str()` uses a static buffer; logging is non-reentrant/thread-sensitive.
  - Non-Zephyr atomic emulation assumes single-threaded DP mode; portability risk if assumption changes.
  - Endpoint param handling depends on first int32 matching `dax_ctx->endpoint`; silent no-op otherwise.
  - Strict format constraints (e.g., sink channels must be 2) may reject valid topologies unexpectedly.
- **Study notes**
  - Track state machine carefully: flags are intentionally consumed one-at-a-time with early returns.
  - `DAX_PROCESSING_MASK` gates deferred reset/free to avoid teardown during active process.
  - Prepare computes both SOF period and DAX period/buffer sizing; correctness here is central to glitch-free streaming.

### `sources/multimedia/sof/src/audio/module_adapter/module/dolby/dax.h`
- **Purpose**
  - Public local header for DAX module adapter + instance manager contract.
- **Important symbols/config**
  - `DAX_MAX_INSTANCE = 2` limits concurrent users/instances.
  - `enum dax_user_priority` (`P1` highest) used by arbitration.
  - `struct dax_adapter_data` wraps `sof_dax`, processing flags, component ID, assigned priority.
  - Declares buffer helpers and instance-manager APIs.
- **Dependencies**
  - `generic.h` for module framework types.
  - `dax_inf.h` for `struct sof_dax`, DAX constants/types.
- **Integration role**
  - Shared interface between `dax.c` and `dax_instance_manager.c`; centralizes per-module private state layout.
- **Risks**
  - Priority enum uses `DEFAULT` and `P0` both `0`; semantically fine but easy to misread in logs/logic.
- **Study notes**
  - Any ABI/layout change in `dax_adapter_data` affects all users that cast `module private` data.

### `sources/multimedia/sof/src/audio/module_adapter/module/dolby/dax.toml`
- **Purpose**
  - Firmware module manifest/config entry for deploying DAX in SOF topology/build flow.
- **Important symbols/config**
  - Module metadata: `name="DAX"`, UUID `40F66C8B-5AA5-4345-8919-53EC431AAA98`, `instance_count="2"`, `domain_types="1"`, `module_type="9"`.
  - Scheduling caps: `[1, 0x00008000]`.
  - Pin descriptor and `mod_cfg` tuple define runtime/IPC buffer and compute parameters (`CPS`, `IBS`, `OBS`, etc.).
  - `LOAD_TYPE` macro override supports build-time selection.
- **Dependencies**
  - Parsed by SOF manifest/tooling pipeline; values must align with C-side expectations.
- **Integration role**
  - Connects compiled module artifact to firmware loader/scheduler/resource planner.
- **Risks**
  - Hard-coded counts/sizes may diverge from real runtime memory behavior and cause allocation pressure.
  - `instance_count=2` must stay consistent with `DAX_MAX_INSTANCE`.
- **Study notes**
  - Validate `mod_cfg` and pin format assumptions against platform-specific scheduler and pipeline frame settings.

### `sources/multimedia/sof/src/audio/module_adapter/module/dolby/dax_instance_manager.c`
- **Purpose**
  - Global arbitration layer managing limited DAX instance memory across multiple DAX components by priority.
- **Important symbols/config**
  - `struct dax_instance_manager inst_mgr` with fixed `users[DAX_MAX_INSTANCE]`, `available_inst_cnt`, spinlock, init flag.
  - `dax_register_user()` assigns priority from `out_device` (`SPEAKER` => highest).
  - `check_priority_l()` blocks lower-priority allocation while higher-priority users are pending.
  - `dax_check_and_update_instance()` decides establish vs destroy, then synchronizes allocation state.
  - `available_inst_cnt` auto-adjusted on `-ENOMEM` to observed allocatable count.
- **Dependencies**
  - Zephyr spinlock API.
  - DAX lifecycle/memory query APIs plus buffer helpers from `dax.c`.
  - Module-private `dax_adapter_data` state.
- **Integration role**
  - Enforces fairness/priority under memory pressure so critical outputs (speaker path) preempt lower-priority users.
- **Risks**
  - Manager capacity tied to `DAX_MAX_INSTANCE`; no dynamic scaling.
  - Priority decision depends on `out_device` at registration time; later device changes may not re-register priority semantics.
  - `dax_check_and_update_instance()` intentionally tolerates stale `has_priority`; eventual consistency but can cause transient churn.
- **Study notes**
  - Concurrency model: shared bookkeeping under lock, heavy alloc/free outside lock.
  - Teardown path in `dax_unregister_user()` destroys instance before slot clear; important for deterministic reclamation.

### `sources/multimedia/sof/src/audio/module_adapter/module/dolby/dax_mock.c`
- **Purpose**
  - Mock/stub DAX backend for builds/tests without real Dolby library.
- **Important symbols/config**
  - Fixed query outputs (`persist/scratch=8`, `period_frames=256`).
  - `dax_process()` performs simple passthrough copy when input/output space allows.
  - Most setters/init/free return success no-op; `dax_find_params()` returns `NULL`.
- **Dependencies**
  - `dax_inf.h` API contract and `memcpy_s`.
- **Integration role**
  - Enables module integration/testing of control/data plumbing independent of proprietary DSP algorithm.
- **Risks**
  - Behavior differs sharply from production DAX (no real params, no tuning/profile effects), so functional confidence is limited.
  - Typo `peroid_bytes` is harmless but indicates low rigor in mock path.
- **Study notes**
  - Good for pipeline bring-up and lifecycle validation; not suitable for acoustic/performance validation.

### `sources/multimedia/sof/src/audio/module_adapter/module/dolby/llext-wrap.c`
- **Purpose**
  - Linkage stubs for missing reentrant libc/syscall symbols when ported userspace code is linked as LLEXT module.
- **Important symbols/config**
  - `_read_r`, `_write_r`, `_sbrk_r`, `_lseek_r`, `_kill_r`, `_getpid_r`, `_fstat_r`, `_close_r`: all return `-ENOTSUP` and set `errno`.
  - `_exit()` asserts then spins forever.
- **Dependencies**
  - C runtime/newlib-style reentrant syscall signatures; RTOS symbol/link environment.
- **Integration role**
  - Prevents unresolved symbols at link/load time while explicitly disallowing syscall-style behavior in firmware context.
- **Risks**
  - Any unexpected runtime path using these stubs will fail hard (`_exit`) or return unsupported errors.
- **Study notes**
  - Treat as guardrail layer: acceptable only when linked code truly does not depend on OS syscalls.

