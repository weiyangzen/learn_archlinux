# Research: sources/graphics/mesa/src/freedreno/decode/cffdump-desc-handler.lua

Source group: `group-020918-481b9b6f4a83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/freedreno/decode/buffers.c`
- **Purpose:** Owns decoded BO memory and maps GPU virtual addresses to host pointers for cmdstream/crash decoding.
- **Important symbols/config:** `struct buffer`, global `buffers` rb-tree, `add_buffer()`, `hostptr()`, `gpuaddr()`, `hostlen()`, `has_dumped()` (“once” mode tracking by `(gpu base, offset, enable_mask)`).
- **Dependencies:** `util/rb_tree.h`, `ARRAY_SIZE` from `buffers.h`, stdlib/assert/memcmp.
- **Integration role:** Core address-resolution service used by `cffdec` and `crashdec` to dereference IBs, descriptors, shaders, and memory writes.
- **Risks:** Global mutable state (not thread-safe), fixed `offsets[256]` per buffer with assert on overflow, heavy trust in captured data consistency (asserts can abort decode), potential O(n) hostptr→gpuaddr scan cost.

### `sources/graphics/mesa/src/freedreno/decode/buffers.h`
- **Purpose:** Public API for BO address translation and lifecycle.
- **Important symbols/config:** `gpuaddr`, `gpubaseaddr`, `hostptr`, `hostlen`, `has_dumped`, `reset_buffers`, `add_buffer`; fallback `ARRAY_SIZE`.
- **Dependencies:** `<stdbool.h>`, `<stdint.h>`.
- **Integration role:** Shared contract between cmdstream/crash decoders and BO ingestion path.
- **Risks:** API implies ownership transfer in `add_buffer()`; misuse can double-free or leak if callers violate that convention.

### `sources/graphics/mesa/src/freedreno/decode/cffdec.c`
- **Purpose:** Main Freedreno PM4 decoder engine (a2xx–a8xx): parses packets, tracks register state, decodes shader/state payloads, and produces human-readable traces.
- **Important symbols/config:** global `options`; packet dispatch via `type3_op[]`; per-gen special register handlers (`reg_a2xx...reg_a8xx`); register trackers (`type0_reg_vals`, written/rewritten masks); SDS group model (`state[]`, `cp_set_draw_state`); query modes (`QUERY_*`); IB traversal (`cp_indirect`, `cp_start_bin`, `cp_fixed_stride_draw_table`).
- **Dependencies:** `freedreno_pm4.h`, `rnnutil`, `buffers`, `disasm`, Lua hooks (`script.h`, internal packet handlers), redump helpers.
- **Integration role:** Shared decode backend used by `cffdump` and `crashdec`; central place where BO mapping, register DB decoding, disassembly, and scripting meet.
- **Risks:** Very stateful global logic (non-reentrant), many generation-specific heuristics, assert-heavy paths on malformed/corrupt data, output behavior tightly coupled to `quiet()`/summary/query flags, potential recursion/ordering pitfalls in group loading/IB nesting.

### `sources/graphics/mesa/src/freedreno/decode/cffdec.h`
- **Purpose:** Public interface/types for `cffdec` backend.
- **Important symbols/config:** `struct cffdec_options` (query modes, once mode, summary/allregs, crash IB rem/base hints), `struct regacc` 64-bit register accumulator, packet helper inlines (`pkt_is_regwrite`, `pkt_is_opcode`, `find_next_packet`).
- **Dependencies:** PM4 headers, `freedreno_dev_info`, stdbool.
- **Integration role:** Shared ABI for tools (`cffdump`, `crashdec`) and script integration.
- **Risks:** Option fields are broad and loosely validated; callers must initialize consistently (especially `info` and crash-related `ibs[]`).

### `sources/graphics/mesa/src/freedreno/decode/cffdump-desc-handler.lua`
- **Purpose:** Lua policy for deciding which bindless descriptors to decode/print.
- **Important symbols/config:** `show_descriptor()`, `get_stats()`, `append_stats()`, descriptor-type filtering (`DESC_*`), packet-class handling (draw vs compute).
- **Dependencies:** Runtime-provided `r`, `regs`, shader stats (`r.shaderstat`), enums in loaded RNN DB.
- **Integration role:** Called from C descriptor paths to suppress noise and keep descriptor dumps relevant.
- **Risks:** Conservative heuristics can hide useful descriptors or show ambiguous ones; depends on correctness/availability of shader usage stats.

### `sources/graphics/mesa/src/freedreno/decode/cffdump-pkt-handler.lua`
- **Purpose:** Lua emulation hooks for select packet semantics during decode.
- **Important symbols/config:** `CP_REG_RMW()` emulates register result and emits expression; `CP_MEM_WRITE()` writes payload into BO model (`bos.write`).
- **Dependencies:** Runtime globals (`regs`, `priv`, `bos`, `rnn`, `r`).
- **Integration role:** Extends C decoder with scriptable packet behavior/state mutation.
- **Risks:** Partial emulation only; behavior divergence from hardware is possible (explicit warning for CP_SCRATCH writes).

### `sources/graphics/mesa/src/freedreno/decode/cffdump.c`
- **Purpose:** CLI front-end for `.rd` trace decoding.
- **Important symbols/config:** `main()` option parsing (`--summary`, `--query-*`, `--once`, `--script`, etc.), `handle_file()` section loop (`RD_*`), submit/frame filtering.
- **Dependencies:** `io`, `rdutil`, `script`, `buffers`, `cffdec`, pager/disasm/redump.
- **Integration role:** Ingests trace sections, populates BO map, initializes per-GPU decode context, dispatches cmdstream to `dump_commands()`.
- **Risks:** Late validation for some query options, skip heuristics by process name may hide data unintentionally, global mutable `options` reused across files.

### `sources/graphics/mesa/src/freedreno/decode/checkregs.c`
- **Purpose:** Utility to detect overlapping register definitions in RNN XML domains.
- **Important symbols/config:** `elem_range()`, pairwise overlap check across `rnn->dom[0]->subelems`.
- **Dependencies:** `rnn/rnndec/rnnutil`.
- **Integration role:** CI/validation tool for register database integrity.
- **Risks:** O(n²) check (acceptable for current domain sizes), assumes widths/array stride metadata are valid.

### `sources/graphics/mesa/src/freedreno/decode/crashdec-hfi.c`
- **Purpose:** Decodes GMU HFI queue table and HFI messages from crash dumps.
- **Important symbols/config:** HFI header macros, message structs/decoders, queue walk (`decode_hfi`), robust start detection (`is_valid_decode_start`, `find_decode_start`), legacy-vs-new alignment handling.
- **Dependencies:** `crashdec.h`, `util/macros.h`, `is_gmu_legacy()`.
- **Integration role:** Sub-decoder invoked by crash tool when `gmu-hfi` section is present.
- **Risks:** Strong dependence on struct layout/version assumptions; unknown/new message IDs are skipped by validation logic.

### `sources/graphics/mesa/src/freedreno/decode/crashdec-mempool.c`
- **Purpose:** Decodes CP mempool queue state and in-flight register writes from crash dumps.
- **Important symbols/config:** chunk bitfield unpacking, per-queue traversal via linked blocks and chunk pointers, size modes (`FULL/HALF/QUARTER`), `dump_mem_pool_reg_write()`.
- **Dependencies:** `crashdec.h`, register decode helpers (`dump_register_val`, `rnn_pipe`).
- **Integration role:** Deep CP debug path for indexed register sections (`CP_MEM_POOL_DBG`, `CP_BV_MEM_POOL_DBG`).
- **Risks:** Documented heuristics/unknowns (especially block/start interpretation and pool sizing); malformed data can trigger exits/assert-like failures.

### `sources/graphics/mesa/src/freedreno/decode/crashdec-prefetch.c`
- **Purpose:** Adjusts crash location inference to account for CP indirect-buffer prefetch behavior.
- **Important symbols/config:** bounded IB history (`MAX_PREFETCH_IBS`), `scan_cmdstream()`, `reverse_prefetch()`, `handle_prefetch()`.
- **Dependencies:** `crashdec.h`, `cffdec.h` packet helpers, `pktname()/parse_cp_indirect()`, `hostptr()`.
- **Integration role:** Pre-pass used by crash decoder before final cmdstream dump/highlighting.
- **Risks:** Heuristic reconstruction; limited history depth can miss complex chains; behavior intentionally approximate in edge cases.

### `sources/graphics/mesa/src/freedreno/decode/crashdec.c`
- **Purpose:** Main devcoredump decoder: parses YAML-like sections, reconstructs BO/register context, then decodes likely crashing cmdstream position.
- **Important symbols/config:** section parsers (`decode_bos`, `decode_ringbuffer`, `decode_registers`, etc.), ascii85 parser, cmdstream reconstruction (`dump_cmdstream`), snapshot export hooks, kernel-version GMU offset compatibility.
- **Dependencies:** `crashdec.h`, `cffdec`, `buffers`, snapshot helpers, RNN DB loaders, pager/disasm.
- **Integration role:** Orchestrator that combines crash metadata + cffdec backend + optional snapshot emission.
- **Risks:** Input-format assumptions are strict (parse errors exit), many generation/version conditionals, global state and implicit ordering requirements (must decode sections before `dump_cmdstream()`).

### `sources/graphics/mesa/src/freedreno/decode/crashdec.h`
- **Purpose:** Shared crash-decoder declarations and generation helper predicates.
- **Important symbols/config:** global externs (`options`, `rnn_*`, `verbose`), helpers (`is_a6xx/a7xx/is_64b/have_rem_info/is_gmu_legacy`), `a6xx_hfi_state`.
- **Dependencies:** includes most decode subsystems (`buffers`, `cffdec`, `rnnutil`, disasm, pager).
- **Integration role:** Common header for `crashdec*.c` modules.
- **Risks:** Broad include surface increases coupling and rebuild impact.

### `sources/graphics/mesa/src/freedreno/decode/dumpregs.c`
- **Purpose:** Dumps register offset/name pairs for a selected generation.
- **Important symbols/config:** iterates visible domain elements with `rnndec_varmatch`.
- **Dependencies:** `rnndec.h`, `rnnutil.h`.
- **Integration role:** Lightweight introspection utility for RNN data/debug workflows.
- **Risks:** Minimal; assumes first domain is target reg domain.

### `sources/graphics/mesa/src/freedreno/decode/generate-rd.cc`
- **Purpose:** Placeholder target for generated replay source.
- **Important symbols/config:** `UNREACHABLE("you forgot to update generate-rd.cc")`.
- **Dependencies:** replay utility headers/macros.
- **Integration role:** Build artifact slot expected to be replaced by `rddecompiler` output flow.
- **Risks:** Intentionally hard-fails if not replaced; useful guard against accidental usage.

### `sources/graphics/mesa/src/freedreno/decode/io.c`
- **Purpose:** Archive-backed input abstraction for plain/gz/raw files.
- **Important symbols/config:** `io_open/io_openfd/io_readn/io_offset/io_close`, libarchive setup with gzip/none and all/raw formats.
- **Dependencies:** libarchive (`archive.h`, `archive_entry.h`).
- **Integration role:** Shared reader for decode tools (`cffdump`, `pgmdump`, `rddecompiler`, replay paths).
- **Risks:** `io_error()` closes `io` immediately on failures (callers must not reuse); assumes single-entry archive behavior.

### `sources/graphics/mesa/src/freedreno/decode/io.h`
- **Purpose:** Header for IO abstraction and small utility.
- **Important symbols/config:** API declarations; `check_extension()` helper.
- **Dependencies:** standard C string funcs via includers.
- **Integration role:** Thin interface layer for compressed/uncompressed stream reads.
- **Risks:** `check_extension()` does no bounds check for shorter paths.

### `sources/graphics/mesa/src/freedreno/decode/meson.build`
- **Purpose:** Build graph for freedreno decode libraries/tools/tests.
- **Important symbols/config:** static libs `libfreedreno_cffdec`/`libfreedreno_io`; executables (`cffdump`, `crashdec`, `replay*`, `rddecompiler`, `pgmdump*`, `dumpregs`, `checkregs`); Lua header embedding custom targets; unit tests for trace references and crashdec/checkregs.
- **Dependencies:** `dep_lua`, `dep_libarchive`, `dep_libdrm`, freedreno IR/RNN/util libs.
- **Integration role:** Encodes tool availability by KMD/features and wires CI regression coverage.
- **Risks:** Feature gating may silently skip tools when deps missing; generated Lua headers are build-critical.

### `sources/graphics/mesa/src/freedreno/decode/pager.c`
- **Purpose:** Optional pager integration (`less`) for interactive output.
- **Important symbols/config:** `pager_open()` forks/redirects stdout pipe; sets `LESS=FRSMKX`; `pager_close()` waits child.
- **Dependencies:** POSIX process/signal APIs, `util/os_misc.h`.
- **Integration role:** Used by `cffdump`/`crashdec` for readable long output in TTY sessions.
- **Risks:** SIGCHLD handler exits parent immediately on pager death; assumes `less` availability.

### `sources/graphics/mesa/src/freedreno/decode/pager.h`
- **Purpose:** Pager API declaration.
- **Important symbols/config:** `pager_open`, `pager_close`.
- **Dependencies:** none.
- **Integration role:** Keeps pager usage optional/isolated.
- **Risks:** none significant.

### `sources/graphics/mesa/src/freedreno/decode/pgmdump.c`
- **Purpose:** Decoder/disassembler for shader program blobs and shader sections inside `.rd` traces.
- **Important symbols/config:** many packed-ish metadata structs (`pgm_header`, attributes/uniforms/samplers/varyings/uniformblocks/constants), section splitting by sentinel `0xba5eba11`, generation-specific shader extraction (`dump_shaders_a2xx/a3xx`), CLI modes (`--short`, `--raw`, `--dump-shaders`).
- **Dependencies:** `disasm`, `io`, `redump`, utility macros.
- **Integration role:** Specialized reverse-engineering aid complementary to cmdstream decoders.
- **Risks:** Heavy dependence on undocumented/heuristic blob layout and revision checks; fixed-size arrays for metadata pointers can truncate unusual shaders; minimal defensive parsing.

