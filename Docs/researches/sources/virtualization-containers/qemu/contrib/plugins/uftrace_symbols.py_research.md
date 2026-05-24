# Research: sources/virtualization-containers/qemu/contrib/plugins/uftrace_symbols.py

Source group: `group-036144-4e5c80a3a48c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/contrib/plugins/bbv.c`
- **Purpose:** Emits SimPoint-style basic block vectors (`T:index:count ...`) per vCPU over fixed instruction intervals.
- **Important symbols/config:** `Bb` (per-TB metadata + per-vCPU counter scoreboard), `Vcpu` (interval counter + output file), `interval` (default `100000000`), `outfile` required, output files named `<outfile>.<vcpu>.bb`.
- **Dependencies:** QEMU plugin API (`tb_trans`, inline per-vCPU counters, conditional TB callback, scoreboards), GLib (`GHashTable`, `GRWLock`, memory helpers), stdio.
- **Integration role:** Registers TB translation hooks to create/reuse BB entries and count TB instructions; periodically flushes per-vCPU BB counts to disk; cleans up at plugin exit.
- **Risks/notes:** `interval=0` would make condition always true (pathological overhead/output); BB index assignment depends on hash-table insertion order; one file per vCPU can be large for long runs.

## `sources/virtualization-containers/qemu/contrib/plugins/cache.c`
- **Purpose:** Cache simulator plugin (L1D/L1I + optional unified L2) with per-instruction miss attribution and top-miss reporting.
- **Important symbols/config:** `Cache/CacheSet/CacheBlock`, eviction `policy` (`LRU/FIFO/RAND`), options for block size/assoc/cache size/cores/L2/`evict`/`limit`; callbacks `vcpu_mem_access`, `vcpu_insn_exec`, `vcpu_tb_trans`.
- **Dependencies:** QEMU plugin memory+insn callbacks, GLib containers/locks/random/string, atomic builtins for miss counters.
- **Integration role:** Instruments each translated instruction for fetch + memory accesses, updates per-core simulated caches, emits aggregate stats and top miss instructions at exit.
- **Risks/notes:** `lru_get_lru_block` uses `int` for priorities sourced from `uint64_t` (possible truncation); L2 stats line formatting is conditional on both nonzero accesses and misses; heavy instrumentation overhead and lock contention on multicore traces.

## `sources/virtualization-containers/qemu/contrib/plugins/cflow.c`
- **Purpose:** Tracks control-flow discontinuities (branches and early exits/exceptions) and reports hottest/most exceptional/popular-destination nodes.
- **Important symbols/config:** `NodeData` (destinations, counts, disassembly/symbol, `mid_count/last_count`), scoreboard fields (`tb_pc/end_block/pc_after_block/last_pc`), `sort=` option (`hottest|early|exceptions`), `topn`.
- **Dependencies:** QEMU TB/insn callbacks and scoreboards, GLib hash/list/array/mutex/string.
- **Integration role:** Uses per-vCPU execution-state scoreboarding to detect non-linear flow between TBs, accumulates destination edges per source PC, prints sorted summary at exit.
- **Risks/notes:** `sort=exceptions` maps to destination-popularity mode (likely option mapping bug); debug `fprintf(stderr, ...)` on early exits can be noisy; cleanup of node allocations is not implemented in shown code.

## `sources/virtualization-containers/qemu/contrib/plugins/cpp.cpp`
- **Purpose:** Build/regression sentinel ensuring contrib plugin code compiles as C++ with broad standard header availability.
- **Important symbols/config:** Massive `__has_include` header list; empty `vcpu_tb_trans`; minimal `qemu_plugin_install`.
- **Dependencies:** QEMU plugin API and host C++ standard library headers.
- **Integration role:** Included conditionally by build system when C++ language support exists; verifies compatibility rather than runtime behavior.
- **Risks/notes:** No functional tracing logic; value is compile-time coverage only.

## `sources/virtualization-containers/qemu/contrib/plugins/drcov.c`
- **Purpose:** Generates DynamoRIO `drcov`-compatible basic-block coverage trace (for tools like Lighthouse).
- **Important symbols/config:** `bb_entry_t` (`start/size/mod_id/exec`), global `blocks` pointer array, option `filename=...` (default `file.drcov.trace`), binary output format helpers.
- **Dependencies:** QEMU TB translation/exec callbacks and binary metadata helpers (`path/start/end/entry`), GLib pointer arrays + mutex, stdio.
- **Integration role:** Records every translated TB, marks executed TBs at runtime, emits drcov header + executed BB table on exit.
- **Risks/notes:** `file_name` may be replaced with `g_strdup` without matching free (small leak); `start` is `uint32_t` (address truncation risk on high addresses); global lock around frequent callbacks can be expensive.

## `sources/virtualization-containers/qemu/contrib/plugins/execlog.c`
- **Purpose:** Instruction execution logger with optional address/opcode filters and optional register-delta reporting.
- **Important symbols/config:** `CPU` (`last_exec`, tracked `registers`), `Register` snapshots (`last/new`), filters `ifilter`, `afilter`, `reg`, `rdisas` (disassembly-assisted register-interest).
- **Dependencies:** QEMU insn/memory/register APIs, GLib arrays/patterns/locks/strings/byte arrays.
- **Integration role:** Instruments translated instructions and memory accesses, builds per-vCPU log lines, optionally appends changed register values before emitting previous instruction line.
- **Risks/notes:** High overhead when register reads are enabled; register dependency inference via disassembly text is heuristic; several allocated structures are not reclaimed in shown exit path.

## `sources/virtualization-containers/qemu/contrib/plugins/hotblocks.c`
- **Purpose:** Reports hottest translated blocks by execution count.
- **Important symbols/config:** `ExecCount` keyed by `(start_addr, insns)`, per-vCPU `exec_count` scoreboard, `trans_count`, options `inline` and `limit` (`0` = no cap).
- **Dependencies:** QEMU TB hooks + inline add or callback path, GLib hash/list/mutex/string.
- **Integration role:** Tracks translation reuse and execution frequency, sorts and prints top blocks at shutdown.
- **Risks/notes:** Key includes TB instruction count to distinguish same-PC blocks; inline mode is faster but equivalent semantically; free path releases scoreboard but not all heap records explicitly.

## `sources/virtualization-containers/qemu/contrib/plugins/hotpages.c`
- **Purpose:** Tracks hot memory pages by read/write activity (or MMIO when `io=true`).
- **Important symbols/config:** `PageCounters` (`reads/writes` + CPU bitmasks), `pagesize` (default `4096`), `sortby` (`reads|writes|address|rw default`), `rw` filter and `track_io`.
- **Dependencies:** QEMU memory callbacks and hwaddr helpers, GLib hash/list/mutex/string.
- **Integration role:** Instruments every memory access, normalizes to page base, aggregates counts, emits sorted report at exit.
- **Risks/notes:** CPU bitmask fields are `int` (`1 << cpu_index` overflow for large vCPU counts); exit iteration logic ignores single-entry list and has fragile list-free usage; no explicit table/value destruction in exit path.

## `sources/virtualization-containers/qemu/contrib/plugins/howvec.c`
- **Purpose:** Estimates vectorization/instruction-mix by classifying opcodes into architecture-specific classes and/or individual opcodes.
- **Important symbols/config:** `InsnClassExecCount` tables (`aarch64`, `sparc`, `sparc64`, fallback), `CountType` (`CLASS/INDIVIDUAL/NONE`), options `inline`, `verbose`, `count=<opt>` or `count=!<opt>`.
- **Dependencies:** QEMU insn data/disassembly APIs + scoreboards, GLib hash/list/mutex/string.
- **Integration role:** Selects class table by `info->target_name`, increments class or per-opcode counters during execution, prints class totals and top individual instructions.
- **Risks/notes:** Classification uses only first 32 instruction bits (good for many RISC targets, weak for CISC/variable-width); locking only around per-opcode hash insert; report list iteration/free pattern is somewhat brittle.

## `sources/virtualization-containers/qemu/contrib/plugins/hwprofile.c`
- **Purpose:** Profiles MMIO access per device, with optional per-offset (`pattern`) or per-source-PC (`source`) detail.
- **Important symbols/config:** `DeviceCounts` + optional `detail` hash of `IOLocationCounts`, options `track=read|write`, `pattern`, `source`, repeated `match=<devname>`.
- **Dependencies:** QEMU memory/hwaddr APIs, optional scoreboarding for source PC, GLib hash/list/mutex/string utilities.
- **Integration role:** Hooks memory accesses, filters to IO regions, aggregates totals and optional detailed breakdown, emits sorted device-centric report on exit.
- **Risks/notes:** `pattern` and `source` are mutually exclusive (enforced); device hash uses direct pointer keys for names (assumes stable pointer identity); source scoreboard allocation is not explicitly freed in shown exit path.

## `sources/virtualization-containers/qemu/contrib/plugins/ips.c`
- **Purpose:** Instruction-rate limiter that throttles guest progress to target IPS while advancing guest virtual time consistently.
- **Important symbols/config:** `max_insn_per_second` (`ips=` with `k/m/g` suffixes), `max_insn_per_quantum` (`ipq=` or derived), per-vCPU `vCPUTime` scoreboard, `qemu_plugin_request_time_control`.
- **Dependencies:** QEMU time-control plugin API + scoreboards + TB callbacks, GLib mutex/time/sleep.
- **Integration role:** Counts instructions per quantum, sleeps if vCPU exceeds budget, updates global virtual time monotonically based on retired instructions.
- **Risks/notes:** Uses wall-clock (`g_get_real_time`) and `g_usleep`, so host scheduling jitter affects pacing precision; per-vCPU throttling means aggregate throughput scales with vCPU count.

## `sources/virtualization-containers/qemu/contrib/plugins/lockstep.c`
- **Purpose:** Runs two QEMU instances in lockstep over a Unix socket and reports divergence in executed TB PCs.
- **Important symbols/config:** `ExecState` exchange (`pc`, `insn_count`), divergence history (`DivergeState`), options `sockpath=...`, `verbose=true|false`.
- **Dependencies:** QEMU TB exec callbacks + uninstall hook, GLib singly-linked lists/strings, POSIX Unix sockets (`socket/bind/listen/accept/connect`), file unlink.
- **Integration role:** On each TB execution, synchronizes with peer process, compares PCs, logs divergence trajectory, auto-uninstalls when divergence becomes persistent or socket fails.
- **Risks/notes:** Explicitly not thread-safe; synchronous socket I/O per TB is very heavy and can deadlock/stall if peer lags or dies; suited mainly for deterministic debugging scenarios.

## `sources/virtualization-containers/qemu/contrib/plugins/meson.build`
- **Purpose:** Build manifest for contrib plugins.
- **Important symbols/config:** `contrib_plugins` list, conditional additions (`lockstep.c` skipped on Windows, `cpp.cpp` only when C++ enabled), `get_option('plugins')` gate, `alias_target('contrib-plugins', t)`.
- **Dependencies:** Meson build system, `plugins_deps`, `shared_module`, `fs.stem`.
- **Integration role:** Converts plugin source files into shared modules and appends them to global `plugin_modules`.
- **Risks/notes:** Plugin availability is platform/language dependent; if plugins are disabled, creates a no-op target to keep build graph stable.

## `sources/virtualization-containers/qemu/contrib/plugins/stoptrigger.c`
- **Purpose:** Terminates emulation when instruction count threshold or specified instruction address(es) are reached.
- **Important symbols/config:** per-vCPU scoreboard `InstructionsCount` (`insn_count`, `current_pc`), options `icount=N[:exit_code]`, repeated `addr=0x...[:exit_code]`.
- **Dependencies:** QEMU insn callbacks (inline add/store + conditional callback), GLib hash table/string parsing, libc `exit`.
- **Integration role:** Instruments each instruction to update counters and/or match trigger addresses, then exits process with configured code and message.
- **Risks/notes:** Uses `exit()` directly from callback (abrupt termination path); `icount` trigger checks `insn_count == icount + 1` due pre-increment semantics; address map keying relies on per-entry stable struct storage.

## `sources/virtualization-containers/qemu/contrib/plugins/traps.c`
- **Purpose:** Counts per-vCPU trap-related disconnect events: interrupts, exceptions, hostcalls.
- **Important symbols/config:** `TrapCounters` scoreboard, `vcpu_discon` switch on `qemu_plugin_discon_type`, report CSV-like output at exit.
- **Dependencies:** QEMU disconnect callback API (`QEMU_PLUGIN_DISCON_ALL`), scoreboards, GLib string helpers.
- **Integration role:** Lightweight event counter for trap diagnostics across all vCPUs.
- **Risks/notes:** Interrupt reporting is only meaningful in system emulation (plugin prints note otherwise); no plugin options for filtering/granularity.

## `sources/virtualization-containers/qemu/contrib/plugins/uftrace.c`
- **Purpose:** Produces `uftrace`-compatible traces from QEMU execution, including function entry/exit reconstruction via frame-pointer tracking.
- **Important symbols/config:** `CpuOps` abstraction per arch (`aarch64`, `x86_64`, `riscv64`), `Callstack`, `Trace`, `UftraceEntry` packing, option `trace-privilege-level=bool`.
- **Dependencies:** QEMU register/memory/insn/TB APIs + scoreboards, GLib arrays/strings/byte arrays/filesystem helpers, libc file/time APIs.
- **Integration role:** Creates per-vCPU (and optionally per-privilege-level) `.dat` traces under `uftrace.data/`, writes `info`, `task.txt`, and map file on exit.
- **Risks/notes:** Frame-pointer-based unwind is heuristic and depends on ABI/compiler settings (can mis-reconstruct optimized code); register/memory reads in callbacks are expensive; only three targets are supported.

## `sources/virtualization-containers/qemu/contrib/plugins/uftrace_symbols.py`
- **Purpose:** Post-process helper to generate uftrace symbol/debug/map files from ELF binaries.
- **Important symbols/config:** `Symbol` and `BinaryFile` classes, `get_symbols()` via `nm --print-size`, `find_symbols_locations()` via `addr2line`, `parse_parameter(path[:0xoffset])`, `--prefix-symbols`.
- **Dependencies:** Python 3 stdlib (`argparse`, `os`, `subprocess`) and external binutils tools (`nm`, `addr2line`).
- **Integration role:** Complements `uftrace.c` output by adding symbol and debug metadata files in `uftrace.data/` and generating/merging `sid-0.map`.
- **Risks/notes:** Parsing assumes expected `nm`/`addr2line` output shape; robust behavior depends on tool availability and debug info quality; preserves user-mode map file if detected to avoid overwriting.

