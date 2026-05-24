# Research: sources/virtualization-containers/qemu/include/plugins/qemu-plugin.h

Source group: `group-036444-a6b0232ad186`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/include/plugins/qemu-plugin.h`

**Purpose**
- Public C API header for QEMU runtime plugins.
- Defines ABI/version contract, callback types, opaque handles, and registration/query functions used by out-of-tree plugin shared libraries.

**Important symbols and configuration**
- Export/visibility macros: `QEMU_PLUGIN_EXPORT`, `QEMU_PLUGIN_API`, `QEMU_PLUGIN_LOCAL` (platform-dependent DLL/ELF behavior).
- ABI versioning:
  - Plugin must export `qemu_plugin_version`.
  - Current header API level: `QEMU_PLUGIN_VERSION 6`.
  - `qemu_info_t.version.{min,cur}` enables runtime compatibility checks.
- Mandatory entrypoint: `qemu_plugin_install(qemu_plugin_id_t, const qemu_info_t*, int, char**)`.
- Lifecycle control: `qemu_plugin_uninstall`, `qemu_plugin_reset`, `qemu_plugin_register_atexit_cb`, `qemu_plugin_register_flush_cb`.
- Instrumentation registration families:
  - vCPU lifecycle (`*_vcpu_init/exit/idle/resume/discon`).
  - translation block (`*_tb_trans`, `*_tb_exec*`, inline ops).
  - instruction (`*_insn_exec*`, disassembly/symbol/data/address helpers).
  - memory (`*_mem_cb`, mem metadata/hwaddr queries).
  - syscall (`*_syscall_cb`, `*_syscall_filter_cb`, `*_syscall_ret_cb`).
- State/metrics helpers:
  - Scoreboards (`qemu_plugin_scoreboard_*`, `qemu_plugin_u64_*`) for per-vCPU counters.
- Register/memory mutation APIs:
  - `qemu_plugin_read_register` / `write_register`, `qemu_plugin_set_pc`.
  - vaddr/hwaddr memory read/write, address translation.
- Time control APIs: `qemu_plugin_request_time_control`, `qemu_plugin_update_ns`.

**Dependencies**
- Standard C headers plus GLib types (`GArray`, `GByteArray`, `g_free` ownership expectations).
- Depends on QEMU internals via opaque types (`qemu_plugin_tb`, `qemu_plugin_insn`, `qemu_plugin_hwaddr`, etc.), preserving ABI stability at the boundary.

**Integration role**
- Core boundary between QEMU execution engine and plugin modules.
- Plugins attach callbacks at translation/execution/syscall/memory points, enabling tracing, profiling, fault injection, policy enforcement, and limited execution steering (register/PC/memory/time changes).
- Opaque-handle pattern prevents direct coupling to internal structs while allowing rich instrumentation.

**Risks and sharp edges**
- Context-sensitive API legality:
  - Register APIs require matching callback flags (`QEMU_PLUGIN_CB_R_REGS` / `RW_REGS`).
  - Some APIs invalid in certain callbacks (`atexit`, `flush`) or outside vCPU context.
- Lifetime constraints:
  - Many handles valid only during callback; `qemu_info_t` transient except `argv`.
- Concurrency:
  - Memory callbacks may run while other threads execute; plugin must synchronize shared state.
- Async lifecycle:
  - `uninstall`/`reset` complete asynchronously; callbacks may still fire until completion callback.
- Memory write semantics:
  - vaddr/hwaddr writes are not strong consistency points; TB/code patching has explicit caveats.
- Target-mode differences:
  - Some functions only meaningful/valid in softmmu vs linux-user/system emulation.
- ABI drift:
  - Plugin built for wrong API version may fail or misbehave if not checking min/cur.

**Study notes**
- Treat this file as the canonical plugin ABI contract; read alongside example plugins to see valid callback contexts and flag usage.
- Focus first on lifecycle + TB/insn execution hooks + scoreboard inline ops, then memory/syscall filters, then mutating APIs (`set_pc`, write_memory, time control) due to higher risk.
- Keep a quick reference matrix of “API -> valid context -> thread-safety obligations -> ownership/lifetime rules.”

