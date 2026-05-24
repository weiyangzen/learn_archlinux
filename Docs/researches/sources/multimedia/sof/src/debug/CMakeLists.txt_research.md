# Research: sources/multimedia/sof/src/debug/CMakeLists.txt

Source group: `group-025826-1fb2d46bfeef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/debug/CMakeLists.txt`

**Purpose**
- Wires debug-related submodules into the SOF build, with Zephyr- and config-gated inclusion.

**Important symbols/configuration**
- `CONFIG_GDB_DEBUG`: enables `add_subdirectory(gdb)`.
- `add_subdirectory(tester)`: always included.
- `is_zephyr(zephyr)` + `if(zephyr)`: gates Zephyr-only debug pieces.
- Zephyr-only subdirs: `debug_stream`, `telemetry`.
- `zephyr_library_sources_ifdef(CONFIG_COLD_STORE_EXECUTE_DEBUG dram.c)`: conditionally compiles `dram.c`.

**Dependencies**
- Build-system macros/functions: `is_zephyr`, `zephyr_library_sources_ifdef`.
- Kconfig-style options (`CONFIG_*`) defined elsewhere.

**Integration role**
- Acts as the root aggregator for `src/debug` features, controlling which debug runtime code enters firmware per platform/config.

**Risks**
- Silent feature omission if `CONFIG_*` is mis-set (e.g., expecting `dram.c` checks but not enabling `CONFIG_COLD_STORE_EXECUTE_DEBUG`).
- Platform divergence: Zephyr-only paths may hide issues in non-Zephyr builds.

**Study notes**
- Cross-check where each `CONFIG_*` is defined and defaulted.
- Verify whether `tester` is intended for production images or only debug/test profiles.

---

### `sources/multimedia/sof/src/debug/dram.c`

**Purpose**
- Runtime guard for “hot path vs cold path” execution discipline: detects forbidden cold-function execution while hot-path monitoring is active.

**Important symbols/configuration**
- `LOG_MODULE_REGISTER(dbg_path, CONFIG_SOF_LOG_LEVEL)`: log domain and verbosity.
- Globals:
  - `hot_path_lock` (`k_spinlock`)
  - `hot_path_depth` (nested watch count)
  - `cold_path_fn` (last recorded cold function name)
  - `hot_path_confirmed` (whether hot path was actually entered)
- Exported API:
  - `dbg_path_cold_enter(const char *fn)` (`EXPORT_SYMBOL`)
  - `dbg_path_hot_start_watching()`
  - `dbg_path_hot_confirm()`
  - `dbg_path_hot_stop_watching()`

**Dependencies**
- Zephyr/RTOS primitives: `k_spin_lock`, `k_spin_unlock`.
- Logging: `LOG_ERR`.
- Assertion path: `__ASSERT`.
- Enabled only when `CONFIG_COLD_STORE_EXECUTE_DEBUG` (from CMake gating).

**Integration role**
- Likely instrumentation hooks called from performance-critical code and from known cold-path functions.
- Uses lock-protected shared state to support concurrent contexts and nested watch scopes.

**Risks**
- Global state can conflate independent call paths/cores if used concurrently in unrelated flows.
- `cold_path_fn` is a pointer only; correctness assumes stable string lifetime.
- Error condition depends on `hot_path_confirmed`; missing `dbg_path_hot_confirm()` calls may mask violations.
- `hot_path_depth` underrun logs error but does not hard-fail.

**Study notes**
- Find call sites to validate pairing discipline: `start_watching`/`confirm`/`stop_watching`.
- Check whether lock/variable scope is sufficient for multicore DSP scenarios.

---

### `sources/multimedia/sof/src/debug/panic.c`

**Purpose**
- Captures panic context (metadata, stack, registers), flushes to mailbox, notifies host, then halts.

**Important symbols/configuration**
- `dump_panicinfo(...)`: copies `sof_ipc_panic_info` into exception mailbox and writebacks cache.
- `dump_stack(...)`: computes stack bounds (`arch_get_stack_*`), copies stack slice, may override panic code to `SOF_IPC_PANIC_STACK`.
- `panic_dump(...)`: global IRQ disable, optional trace flush, stack dump, register dump (`arch_dump_regs`), host notification (`platform_panic`), infinite loop.
- `__panic(...)`: builds `panic_info` (filename truncation/prefix logic), writes reserved exception cause (`63`) via Xtensa asm, then calls `panic_dump`.

**Dependencies**
- Arch/RTOS/platform layers: interrupts, stack/register helpers, cache writeback, mailbox mapping, platform panic signaling.
- Safe copy/string helpers: `memcpy_s`, `rstrlen`.
- Trace path under `#if CONFIG_TRACE`: `trace_flush_dma_to_mbox`.
- IPC structures/constants: `sof_ipc_panic_info`, `MAILBOX_EXCEPTION_SIZE`, `ARCH_OOPS_SIZE`.

**Integration role**
- Core terminal fault path bridging DSP firmware state to host-visible crash dump format/coredump tooling.
- Relies on mailbox layout contract and architecture-specific register dump implementation.

**Risks**
- Multiple `assert(!ret)` in panic context may be fragile if assert handling is not panic-safe (noted by TODO comments).
- Stack boundary math is architecture-sensitive; incorrect offsets could truncate/skip useful evidence.
- Infinite loop is expected for fatal path but requires external recovery/watchdog policy.
- Inline assembly (`wsr.exccause`) is ISA/toolchain-specific and excluded from clang static analyzer.

**Study notes**
- Confirm mailbox exception window sizing against worst-case stack copy.
- Review host-side parser expectations for `exccause=63` and filename truncation semantics.
- Verify whether cache writeback plus DMA trace flush ordering is sufficient on all platforms.

