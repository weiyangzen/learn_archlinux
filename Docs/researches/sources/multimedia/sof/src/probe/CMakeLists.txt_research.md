# Research: sources/multimedia/sof/src/probe/CMakeLists.txt

Source group: `group-026084-1ec25184cc2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/probe/CMakeLists.txt`
- **Purpose:** Build-time selection for Probe support, either as a loadable extension (`llext`) or built-in source.
- **Important symbols/configuration:** `CONFIG_PROBE`, `CONFIG_LLEXT`, `add_subdirectory(llext ...)`, `add_local_sources(sof probe.c)`.
- **Dependencies:** CMake target graph (`app` depends on `probe` when modular), and presence of `src/probe/llext` subtree for module builds.
- **Integration role:** This is the switch that decides whether probe logic is linked into firmware directly or delivered as a separately built module.
- **Risks:** Behavior depends on `CONFIG_PROBE` being string `"m"` vs truthy; mis-set Kconfig/CMake mapping could silently choose the wrong packaging mode.
- **Study notes:** Trace this with `CONFIG_PROBE_MODULE` paths in `probe.c` to understand static vs LLEXT runtime behavior.

### `sources/multimedia/sof/src/probe/Kconfig`
- **Purpose:** Defines Probe feature toggles and sizing limits.
- **Important symbols/configuration:** `PROBE` (`tristate`), `PROBE_POINTS_MAX` (default `16`), `PROBE_DMA_MAX` (default `0`), conditional block `if PROBE != n`.
- **Dependencies:** Defaults depend on `LIBRARY_DEFAULT_MODULAR` and `CAVS`; downstream arrays in `probe.c` are compile-time sized by these values.
- **Integration role:** Controls memory footprint and capability surface (number of probe points and injection DMAs).
- **Risks:** Large values increase static memory usage; default `PROBE_DMA_MAX=0` disables injection capacity unless explicitly overridden.
- **Study notes:** Check board/platform defconfigs for actual shipped values; these directly affect `struct probe_pdata` size and runtime limits.

### `sources/multimedia/sof/src/probe/probe.c`
- **Purpose:** Full probe subsystem implementation for extracting/injecting audio buffer data via DMA, including IPC3/IPC4 control paths and optional log streaming.
- **Important symbols/configuration:**  
  `struct probe_pdata`, `struct probe_dma_ext`, `struct probe_dma_buf`;  
  `probe_init/probe_deinit`, `probe_dma_add/remove`, `probe_point_add/remove`;  
  callbacks `probe_cb_produce`, `probe_cb_free`; task `probe_task`;  
  compile-time branches `CONFIG_IPC_MAJOR_3/4`, `CONFIG_ZEPHYR_NATIVE_DRIVERS`, `CONFIG_LOG_BACKEND_SOF_PROBE`, `CONFIG_PROBE_MODULE`.
- **Dependencies:** DMA API (`dma_*`, `dma_copy_*`), scheduler/task APIs, cache maintenance (`dcache_*`), IPC topology/component lookup, buffer stream helpers, module adapter/LLEXT APIs for IPC4 module mode.
- **Integration role:** Sits between runtime audio buffers and host/debug tooling. It attaches callbacks onto buffers, packets extracted data (`probe_data_packet` + checksum), and orchestrates DMA transfers to/from host.
- **Risks:**  
  `probe_logging_hook()` computes `max_len` from `avail` (used bytes) rather than free space, which can underflow and relies on later guards.  
  Shared ring state (`r_ptr/w_ptr/avail`) is updated from callbacks/task paths with no explicit locking in this file; correctness depends on execution model assumptions.  
  Error paths in init/start sequences can return early without fully unwinding allocated DMA/buffer state.  
  Heavy compile-time branching increases drift risk between IPC3/IPC4 and native/legacy DMA paths.
- **Study notes:**  
  Follow data flow in this order: `probe_point_add` -> buffer callback install -> `probe_cb_produce` -> ring copy helpers -> `probe_task` DMA flush.  
  For IPC4, also review module entry points (`probe_mod_init`, `probe_set_config`, `probe_get_config`) and `probe.toml` manifest coupling.

### `sources/multimedia/sof/src/probe/probe.toml`
- **Purpose:** IPC4 module manifest/config entry for the Probe module.
- **Important symbols/configuration:** module name `PROBE`, UUID `UUIDREG_STR_PROBE4`, `load_type` via `LOAD_TYPE` macro, `module_type = "9"`, scheduling caps `sched_caps = [1, 0x00008000]`, `mod_cfg` tuple, `instance_count = "1"`, `auto_start = "0"`.
- **Dependencies:** Consumed by SOF module packaging/manifest generation; tied to IPC4-specific `probe4` UUID and module interface in `probe.c`.
- **Integration role:** Declares how the Probe module is instantiated and scheduled by firmware runtime in modular IPC4 deployments.
- **Risks:** `mod_cfg` fields are positional and opaque here; misinterpretation or mismatch with module expectations can cause runtime misbehavior that is hard to diagnose.
- **Study notes:** Cross-check `mod_cfg` semantics against IPC4 module config docs and probe module parser code; verify `LOAD_TYPE` handling in build variants (built-in vs loadable).

