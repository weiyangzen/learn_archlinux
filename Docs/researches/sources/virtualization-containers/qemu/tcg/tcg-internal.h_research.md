# Research: sources/virtualization-containers/qemu/tcg/tcg-internal.h

Source group: `group-036786-d99960a674e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tcg/debuginfo.c`
- **Purpose:** Thread-safe bridge between TCG and `elfutils`/`libdwfl` for symbol and source-line lookup by guest address.
- **Key symbols/config:** Global `Dwfl *dwfl`; global `QemuMutex lock`; `dwfl_callbacks` uses `dwfl_standard_find_debuginfo`; `debuginfo_init` constructor initializes lock.
- **Core flow:** `debuginfo_report_elf()` initializes or updates DWFL module set and reports ELF+bias; `debuginfo_query()` resolves `DEBUGINFO_SYMBOL` and/or `DEBUGINFO_LINE` into `debuginfo_query` entries.
- **Dependencies:** QEMU locking (`QEMU_LOCK_GUARD`, mutex APIs), `tcg/debuginfo.h`, `libdwfl` APIs (`dwfl_begin`, `dwfl_report_elf`, `dwfl_addrmodule`, `dwfl_lineinfo`).
- **Integration role:** Consumed by perf/jitdump reporting (`perf.c`) to map guest PCs to human-meaningful symbols/files.
- **Risks/notes:** Global singleton state can become stale if module lifecycle is complex; no explicit teardown; callers must respect `debuginfo_lock/unlock` around query/report interactions.

## `sources/virtualization-containers/qemu/tcg/meson.build`
- **Purpose:** Build wiring for TCG sources and optional instrumentation/features.
- **Key symbols/config:** `have_tcg` gate; `tcg_ss` source set; optional `tcg_interpreter` adds `libffi` + `tci.c`; conditional `debuginfo.c` via `libdw`; Linux-only `perf.c`.
- **Dependencies:** Meson feature options, `dependency('libffi')`, `libdw` variable from higher-level config, host OS detection.
- **Integration role:** Controls whether debug/perf paths are compiled at all, directly affecting runtime observability and optimizer stack composition.
- **Risks/notes:** Feature behavior differs per platform/build flags; missing `libdw` silently removes debuginfo capabilities.

## `sources/virtualization-containers/qemu/tcg/optimize.c`
- **Purpose:** Main TCG IR optimization pass: constant folding, copy propagation, algebraic simplification, mask/sign-bit tracking, memory-copy forwarding, and opcode canonicalization.
- **Key symbols/config:** `OptContext` (carry state, mem-copy interval tree, used temps); `TempOptInfo` (`z_mask/o_mask/s_mask`, copy ring, mem-copy queue); `MemCopyInfo` interval nodes.
- **Core mechanisms:** Per-op `fold_*` handlers in `tcg_optimize()` switch; transform ops in place and inject/remove ops (`tcg_op_insert_before/after`, `tcg_opt_gen_mov/movi`); track EBB/BB boundaries (`finish_bb`, `finish_ebb`); handle carry/borrow chains (`addc*`, `subb*`) with `carry_state`.
- **Dependencies:** TCG opcode metadata (`tcg_op_defs`), temp/op internals from `tcg-internal.h`, target capability macros (`tcg-has.h`), interval tree and queue utilities, bit helpers (`clz/ctz/bswap/...`).
- **Integration role:** Central performance pass between frontend IR generation and backend emission; also shapes backend quality by canonical operand ordering and lowering unsupported ops to supported sequences.
- **Risks/notes:** Very high semantic density; correctness depends on subtle mask invariants and signedness rules (esp. I32 sign-extension model); backend capability conditionals can create host-specific behavior differences; memory-copy forwarding relies on precise invalidation on stores/calls/side effects.

## `sources/virtualization-containers/qemu/tcg/perf.c`
- **Purpose:** Linux perf integration for JITed TCG code via `/tmp/perf-<pid>.map` and `jit-<pid>.dump` records.
- **Key symbols/config:** `perf_enable_perfmap()`, `perf_enable_jitdump()`, `perf_report_code()`, `perf_exit()`; jitdump structs (`jitheader`, `jr_code_load`, `jr_code_debug_info`); `safe_fopen_w()` symlink-safe create.
- **Core flow:** At enable, create files and emit jitdump header; at report, gather per-insn guest addresses, query debuginfo, then emit perfmap lines and jitdump debug/code-load records; cleanup closes files/unmaps marker.
- **Dependencies:** Linux perf conventions/jitdump format, QEMU timing/thread APIs, TCG context arrays (`gen_insn_data`, `gen_insn_end_off`), debuginfo API, TranslationBlock metadata.
- **Integration role:** Converts optimizer/JIT output into external profiling/debug tooling visibility.
- **Risks/notes:** Linux-centric and clock-dependent (`use_rt_clock`); partial failure degrades silently to “no perf data”; `perf_report_code` duplicates address restore logic (explicit FIXME), so drift risk exists if core mapping logic changes.

## `sources/virtualization-containers/qemu/tcg/region.c`
- **Purpose:** TCG code-cache allocation/partitioning, guard-page setup, split-W^X mappings, and TB lookup indexing by translated host PC.
- **Key symbols/config:** Global `region` (`tcg_region_state`), per-region tree array (`region_trees`), `tcg_region_init/alloc/reset_all`, `tcg_tb_insert/remove/lookup`, `tcg_code_size/capacity`, splitwx helpers.
- **Core mechanisms:** Buffer allocation per platform (`mmap`, `VirtualAlloc`, static buffer, memfd/vm_remap splitwx); partition into regions with guard pages; assign regions to TCG contexts under lock; maintain per-region `QTree` of `tb_tc` ranges for fast lookup.
- **Dependencies:** QEMU memory/protection helpers (`qemu_mprotect_*`, `qemu_madvise`, `qemu_memalign`), atomic context arrays, host feature macros (Darwin/Posix/Windows, AArch64 BTI), TranslationBlock lifecycle.
- **Integration role:** Foundational runtime substrate for multi-threaded translation, code cache safety, lookup, and flush/reset behavior.
- **Risks/notes:** Many platform-specific branches and protection transitions (easy portability regression point); region sizing/guard logic must stay consistent with allocator and lookup math; failure paths often fatal during init.

## `sources/virtualization-containers/qemu/tcg/tcg-common.c`
- **Purpose:** Defines global opcode metadata table `tcg_op_defs` from `tcg-opc.h`.
- **Key symbols/config:** `tcg_op_defs[]` entries carry opname and arg counts/flags; `tcg_op_defs_max` is array size.
- **Dependencies:** Macro expansion of `DEF` from `tcg/tcg-opc.h`, public TCG types from `tcg/tcg.h`.
- **Integration role:** Shared schema used broadly by optimizer/generator/validator logic (argument counts, opcode properties).
- **Risks/notes:** Any mismatch between opcode definitions and consumers can break IR handling globally; file itself is simple but high blast radius.

## `sources/virtualization-containers/qemu/tcg/tcg-has.h`
- **Purpose:** Normalizes target capability macros, especially vector support defaults.
- **Key symbols/config:** Defines `TCG_TARGET_MAYBE_vec`; forces vector feature macros (`*_vec`, `HAS_v64/v128/v256`) to `0` if target header omitted them.
- **Dependencies:** `tcg-target-has.h` target-provided macro set.
- **Integration role:** Prevents undefined-macro conditionals throughout TCG (optimizer and emitters can safely test capabilities).
- **Risks/notes:** Incorrect target macro definitions upstream can silently disable optimizations/features; default-off behavior is safe but may hide missed enablement.

## `sources/virtualization-containers/qemu/tcg/tcg-internal.h`
- **Purpose:** Internal TCG declarations/constants used across implementation units.
- **Key symbols/config:** `TCG_HIGHWATER`; global context pointers/counters; region APIs; inline call-operand decoders (`tcg_call_func/info/flags`); vector lane helpers (`TCGV128_LOW/HIGH`); core creation/insertion helpers.
- **Dependencies:** `tcg/helper-info.h`, TCG core types/macros, host endianness macros.
- **Integration role:** Contract layer between TCG core modules (`tcg.c`, `optimize.c`, `region.c`, backends).
- **Risks/notes:** Inline argument decoding assumes exact call-op argument layout; drift in call encoding or macro definitions can cause subtle misreads across many files.

