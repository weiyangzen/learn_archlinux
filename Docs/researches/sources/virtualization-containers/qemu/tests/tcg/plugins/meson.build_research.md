# Research: sources/virtualization-containers/qemu/tests/tcg/plugins/meson.build

Source group: `group-036971-ee0ee2d9ad58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [bb.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/plugins/bb.c)
- **Purpose:** Test plugin paths for basic-block/instruction counting, comparing callback-based vs inline instrumentation.
- **Key symbols/config:** `CPUCount`, scoreboard `counts`; options `inline=<bool>`, `idle=<bool>`; callbacks `vcpu_tb_trans`, `vcpu_tb_exec`, `vcpu_idle`, `plugin_exit`.
- **Dependencies:** GLib (`GString`, `g_strsplit`), QEMU plugin scoreboard + TB exec registration APIs.
- **Integration role:** Per-vCPU counters updated on TB execution; final per-CPU + total report at plugin exit; optional idle-time per-CPU report.
- **Risks/study notes:** Uses `(void *)n_insns` / `uintptr_t` round-trip for callback userdata; safe in practice here but architecture-width dependent pattern to watch.

### [discons.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/plugins/discons.c)
- **Purpose:** Exercise/validate discontinuity API (`qemu_plugin_register_vcpu_discon_cb`) against instruction-flow expectations.
- **Key symbols/config:** `cpu_state` scoreboard (`last_pc`, `from_pc`, `next_pc`, flags), `report_mismatch`, `addr_eq`; options `abort=<bool>`, `trace-all=<bool>`.
- **Dependencies:** GLib formatting/strings, QEMU discontinuity callbacks, vaddr→hwaddr translation.
- **Integration role:** Inline per-insn stores capture expected control-flow PCs; discontinuity callback checks source/target continuity and reports or aborts.
- **Risks/study notes:** System-emulation-only test path (`info->system_emulation` guard). Address alias tolerance via translation is important for MMU/alias cases.

### [empty.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/plugins/empty.c)
- **Purpose:** Baseline overhead test with an empty TB translation callback.
- **Key symbols/config:** `vcpu_tb_trans` is intentionally no-op.
- **Dependencies:** QEMU TB translation callback API only.
- **Integration role:** Measures cost of registering plugin translation hook without runtime instrumentation work.
- **Risks/study notes:** Minimal logic; useful control case for plugin overhead comparisons.

### [inline.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/plugins/inline.c)
- **Purpose:** Demonstrate/test inline ops correctness vs callback counters for TB, insn, and memory events, including conditional callbacks.
- **Key symbols/config:** `CPUCount`, `CPUData`, scoreboards `counts`/`data`; `cond_trigger_limit=100`; callback + inline registrations in `vcpu_tb_trans`.
- **Dependencies:** GLib (`GString`, `GMutex`, assertions), broad QEMU plugin inline/callback APIs (TB/insn/mem, conditional callbacks).
- **Integration role:** Cross-validates per-vCPU inline counters against callback counters and global totals; exits with assert-backed consistency checks.
- **Risks/study notes:** Heavy assertion-based test (intended to fail fast). Pointer-identity userdata checks (`tb`, `insn`, offset mem marker) are deliberate API behavior probes.

### [insn.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/plugins/insn.c)
- **Purpose:** Instruction counting plugin with optional size histogram and disassembly-prefix match tracking.
- **Key symbols/config:** options `inline`, `sizes`, `match=<prefix>`, `trace`; `Match`, `MatchCount`, `Instruction`; `match_insn_records` hash table.
- **Dependencies:** GLib arrays/hash/mutex, QEMU insn APIs (`disas`, `size`, `vaddr`) and register-read APIs in `vcpu_init`.
- **Integration role:** TB translation registers generic insn counter plus optional per-match callbacks; exit prints totals, size distribution, and per-match hits.
- **Risks/study notes:** `Instruction.hits` increments are unsynchronized; acceptable for test usage but racy under high concurrency. Hash table/records are not explicitly destroyed (short-lived test process may tolerate).

### [mem.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/plugins/mem.c)
- **Purpose:** Memory access instrumentation test: count accesses, classify IO vs RAM, optionally print accesses, and validate mirrored region contents.
- **Key symbols/config:** `CPUCount`, `RegionInfo`; options `haddr`, `track=r|w|rw`, `inline`, `callback`, `print-accesses`, `region-summary`; `update_region_info`.
- **Dependencies:** GLib hash/list/mutex/string, QEMU mem callback/inline APIs, mem value/endian helpers, hwaddr APIs.
- **Integration role:** TB translation wires per-insn mem hooks; runtime updates counters and region mirror; exit prints totals and optional region table.
- **Risks/study notes:** `print-accesses` intentionally leaks `InsnInfo` for lock avoidance. `inline` + `region-summary` can lead to mixed counting paths; ensure test invocations choose compatible options.

### [meson.build](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/plugins/meson.build)
- **Purpose:** Build wiring for TCG test plugins as shared modules.
- **Key symbols/config:** `test_plugins` list; gated on `get_option('plugins')`; outputs alias target `test-plugins`; appends to `plugin_modules`.
- **Dependencies:** Meson `shared_module`, `fs.stem`, `plugins_deps`.
- **Integration role:** Central manifest for which plugin test sources are built and exposed to test infrastructure.
- **Risks/study notes:** If plugins disabled, creates no-op `run_target('test-plugins')` to keep target name stable.

### [patch.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/plugins/patch.c)
- **Purpose:** Test runtime instruction patching by matching instruction byte patterns and writing replacement bytes.
- **Key symbols/config:** `str_to_bytes`, `target_data`, `patch_data`, `use_hwaddr`; callbacks `patch_hwaddr`/`patch_vaddr`; args `target=`, `patch=`, `use_hwaddr=`.
- **Dependencies:** GLib byte arrays/strings, QEMU insn-byte extraction + memory read/write APIs (hwaddr and vaddr variants).
- **Integration role:** On TB translation, scans insn bytes and registers TB-exec patch callback when match found; callback writes then read-backs to verify.
- **Risks/study notes:** Requires equal target/patch lengths. Matching is prefix-based against instruction bytes of current insn length, and repeated TB executions may attempt repeated writes.

### [registers.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/plugins/registers.c)
- **Purpose:** Validate register API read/write semantics at vCPU init, including readonly behavior.
- **Key symbols/config:** `vcpu_init_cb` scans `qemu_plugin_get_registers()` for writable then readonly descriptor.
- **Dependencies:** GLib arrays/byte arrays, QEMU register descriptor/read/write APIs.
- **Integration role:** Simple conformance test used to catch regressions in register access plumbing across targets.
- **Risks/study notes:** Uses `g_assert` heavily; expected to abort on API contract regressions. Does not attempt writing readonly registers (documented API assert risk).

### [reset.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/plugins/reset.c)
- **Purpose:** Test plugin lifecycle transitions: reset, then uninstall, and final process teardown.
- **Key symbols/config:** state flags `was_reset`, `was_uninstalled`; callback chain `tb_exec_before_reset -> after_reset -> tb_exec_after_reset -> after_uninstall`.
- **Dependencies:** GLib assertions, QEMU plugin reset/uninstall APIs and TB callbacks.
- **Integration role:** Exercises dynamic callback re-registration across reset and validates uninstall callback execution.
- **Risks/study notes:** Uses destructor (`__attribute__((destructor))`) instead of `atexit` because plugin self-uninstalls; ordering assumptions are explicit via asserts.

### [setpc.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/plugins/setpc.c)
- **Purpose:** Test program-counter redirection via `qemu_plugin_set_pc`, driven by magic syscall and marker instruction/memory access.
- **Key symbols/config:** `MAGIC_SYSCALL=4096`, modes `SETPC`/`SETTARGET`; globals `source_pc`, `target_pc`, `target_vaddr`; `vcpu_syscall_filter`.
- **Dependencies:** QEMU syscall-filter API, TB translation, insn/mem callbacks requiring `QEMU_PLUGIN_CB_RW_REGS_PC`.
- **Integration role:** Installs syscall filter plus broad per-insn/per-mem hooks; when marker conditions hit, forces control-flow jump to test target.
- **Risks/study notes:** Global marker state is shared (no per-vCPU isolation), so behavior assumes controlled test setup.

### [syscall.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/tcg/plugins/syscall.c)
- **Purpose:** Syscall tracing/statistics plugin with optional write-buffer hexdump and syscall filtering test hook.
- **Key symbols/config:** `SyscallStats`, `arch_syscall_info` map for `write` syscall number, options `print`, `log_writes`; magic filter `(num==4096 && a1==0x66CCFF)`.
- **Dependencies:** GLib hash/list/mutex/byte array/string, QEMU syscall enter/return/filter callbacks and vaddr memory reads.
- **Integration role:** Counts calls/errors per syscall (unless print mode), logs selected write payloads, prints sorted stats at exit.
- **Risks/study notes:** `log_writes` fails install if target arch write syscall number is unknown (`-1`). Parse failures for booleans print errors but mostly continue unless unsupported argument.

