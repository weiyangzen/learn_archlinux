# Research: sources/graphics/mesa/src/intel/tools/aubinator_error_decode_lib.h

Source group: `group-021548-8765a446b0bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/tools/README.md`
- **Purpose:** Operator guide for Intel tools around AUB/error-state decode, fake device replay, and hang-dump conversion/replay/view/edit.
- **Important symbols/config:** Explicit i915 vs Xe dump paths, expected output artifacts (`error.dmp`), and device override usage (`intel_stub_gpu -p <platform>`).
- **Dependencies:** Kernel debugfs/devcoredump files, Mesa build outputs under `src/intel/tools/`.
- **Integration role:** Entry point for troubleshooting workflows from kernel dump capture to replay/inspection.
- **Risks:** Path assumptions (`card0`) and permissions can fail on multi-GPU/non-default setups.
- **Study notes:** Treat this as the workflow map; code files below implement each step.

## `sources/graphics/mesa/src/intel/tools/aub_mem.c`
- **Purpose:** In-memory GGTT/PPGTT/physical memory model used by decoders/viewers.
- **Important symbols/config:** `struct bo_map`, `struct ggtt_entry`, `struct phys_mem`; `aub_mem_*write`; `aub_mem_get_ggtt_bo`, `aub_mem_get_ppgtt_bo`; `ppgtt_walk`.
- **Dependencies:** `util/list.h`, `util/rb_tree.h`, `os_create_anonymous_file`, `mmap/munmap`.
- **Integration role:** Callback target for `aub_read` writes; supplies BO mappings to batch decode paths.
- **Risks:** Heavy `mmap` usage (`vm.max_map_count` sensitivity), assert-driven failure on malformed mappings, and subtle page alignment assumptions.
- **Study notes:** Core idea is sparse page tracking in RB trees + memfd-backed remaps for contiguous decode views.

## `sources/graphics/mesa/src/intel/tools/aub_mem.h`
- **Purpose:** Public API/state definition for AUB memory emulation.
- **Important symbols/config:** `struct aub_mem { pml4, mem_fd, maps, ggtt, mem }`; init/fini/write/get APIs.
- **Dependencies:** decoder BO type (`intel_batch_decode_bo`), device/decoder headers, list/RB-tree utils.
- **Integration role:** Shared contract between parser (`aub_read`) and consumers (`aubinator`, viewer).
- **Risks:** API is low-level and assumes caller obeys address-space semantics.
- **Study notes:** Read with `aub_mem.c` to understand ownership and map lifetime (`aub_mem_clear_bo_maps`).

## `sources/graphics/mesa/src/intel/tools/aub_read.c`
- **Purpose:** Packet parser for legacy/new AUB streams with callback dispatch.
- **Important symbols/config:** opcode/subopcode macros, `aub_read_command`, handlers for header/block/reg/mem writes, execlist reconstruction from submitport writes.
- **Dependencies:** `intel_aub.h`, `intel_context.h`, `intel_get_device_info_from_pci_id`.
- **Integration role:** Front-door parser feeding memory writers and execution callbacks.
- **Risks:** Strict format handling; unknown/future blocks fail hard; malformed lengths can terminate decode.
- **Study notes:** Understand `do_write(address_space, ...)` and reg-write execlist state tracking first.

## `sources/graphics/mesa/src/intel/tools/aub_read.h`
- **Purpose:** Callback interface/state carrier for `aub_read_command`.
- **Important symbols/config:** Function pointers for write paths (`local/phys/ggtt/ggtt_entry`), command submission (`ring_write`, `execlist_write`), and metadata/error hooks.
- **Dependencies:** `intel_device_info`, engine enum.
- **Integration role:** Decouples packet parsing from storage/decoding policy.
- **Risks:** Caller must initialize callbacks coherently; partial setup can silently drop data paths.
- **Study notes:** ELSP arrays/indexes are parser-internal state for submitport assembly.

## `sources/graphics/mesa/src/intel/tools/aub_write.c`
- **Purpose:** AUB generator for traces, mappings, contexts, and execution triggers.
- **Important symbols/config:** `aub_file_init/finish`, `aub_map_ppgtt`, `aub_write_ggtt`, `aub_write_trace_block`, `aub_write_exec`, engine table (`RCS/VCS/BCS`).
- **Dependencies:** `intel_aub.h`, `intel_context.h`, device info/context init blobs.
- **Integration role:** Backend used by converters (e.g., `error2aub`) to synthesize replayable AUB files.
- **Risks:** Assert-heavy assumptions (alignment, allocator limits), fixed context count, legacy/execlist branching complexity.
- **Study notes:** Track allocators (`phys_addrs_allocator`, `ggtt_addrs_allocator`) and how page tables are materialized incrementally.

## `sources/graphics/mesa/src/intel/tools/aub_write.h`
- **Purpose:** Public writer structures/macros/APIs.
- **Important symbols/config:** `_fail_if`, `MAX_CONTEXT_COUNT`, `aub_file`, `aub_ppgtt_table`, `aub_use_execlists`, `aub_write_reloc`.
- **Dependencies:** device info, GEM/intel address helpers.
- **Integration role:** Shared type contract for AUB-producing tools.
- **Risks:** Hard abort error model; structure sizes and enums are tightly coupled to writer logic.
- **Study notes:** `aub_file` layout explains persistent writer state across mapping and exec calls.

## `sources/graphics/mesa/src/intel/tools/aubinator.c`
- **Purpose:** CLI AUB decoder that prints command streams/batches.
- **Important symbols/config:** options (`--gen`, `--headers`, `--xml`, `--max-vbo-lines`, color/pager), callbacks to `aub_mem_*`, `handle_execlist_write`, `handle_ring_write`.
- **Dependencies:** `aub_read`, `aub_mem`, `intel_decoder`.
- **Integration role:** Main textual decode tool for replay traces.
- **Risks:** Relies on context image layout offsets; malformed AUB can assert/crash.
- **Study notes:** Execution path is: parse packets -> write memory model -> submit callback -> `intel_print_batch`.

## `sources/graphics/mesa/src/intel/tools/aubinator_error_decode.c`
- **Purpose:** Decode i915/Xe kernel error dumps into readable register + batch analysis.
- **Important symbols/config:** i915 parser (`read_i915_data_file`), Xe switch via `XE_KMD_ERROR_DUMP_IDENTIFIER`, section capture (`MAX_SECTIONS`), flags (`--all-bb`, `--kernels`).
- **Dependencies:** ascii85/zlib decode, device spec loader, Xe helper module.
- **Integration role:** Primary post-crash diagnostic frontend for raw driver dumps.
- **Risks:** Text parsing is format-fragile; static section cap; many assumptions on ring/context lines.
- **Study notes:** Two phases: parse/collect buffers and metadata, then decode batches with BO lookup callback.

## `sources/graphics/mesa/src/intel/tools/aubinator_error_decode_lib.c`
- **Purpose:** Shared helpers for error decode flows.
- **Important symbols/config:** `ring_name_to_class`, `dump_shader_binary`.
- **Dependencies:** engine enum, stdio/string utilities.
- **Integration role:** Normalizes engine naming across i915/Xe decoders and optional shader extraction.
- **Risks:** Filename generation may overwrite existing dumps; ring-name parsing is heuristic.
- **Study notes:** Legacy ring aliases are centralized here; extend this first for new engine labels.

## `sources/graphics/mesa/src/intel/tools/aubinator_error_decode_lib.h`
- **Purpose:** Public declarations for shared decode helpers.
- **Important symbols/config:** `enum decode_color`, ring mapping and shader dump prototypes.
- **Dependencies:** `intel/common/intel_engine.h`.
- **Integration role:** Shared header for i915/Xe decoder frontends.
- **Risks:** None significant beyond API drift.
- **Study notes:** Small but important for option plumbing consistency.

## `sources/graphics/mesa/src/intel/tools/aubinator_error_decode_xe.c`
- **Purpose:** Xe-specific error dump parser and batch decoder.
- **Important symbols/config:** topic-driven parser (`XE_TOPIC_*`), VM reconstruction (`struct xe_vm`), `print_batch`, register pretty-print hooks.
- **Dependencies:** `error_decode_xe_lib`, Intel decoder/spec/ISA init.
- **Integration role:** Xe path used by `aubinator_error_decode` for modern kernel dump format.
- **Risks:** Topic-format drift can break parsing; engine class may be stale if multiple engines appear; OOM paths partially recover.
- **Study notes:** Key flow is building VM entries from `[addr].{length,data,properties}` then resolving batch BOs by VM lookup.

## `sources/graphics/mesa/src/intel/tools/aubinator_error_decode_xe.h`
- **Purpose:** Interface for Xe dump decode entrypoint.
- **Important symbols/config:** `read_xe_data_file(...)` signature with decode flags/options.
- **Dependencies:** decoder flags + shared color enum.
- **Integration role:** Bridge called by generic error decoder.
- **Risks:** None beyond signature compatibility.
- **Study notes:** Keeps Xe implementation isolated from i915 parser.

## `sources/graphics/mesa/src/intel/tools/aubinator_viewer.cpp`
- **Purpose:** ImGui interactive AUB viewer/editor for commands, memory, shaders, URB, and page tables.
- **Important symbols/config:** window system structs, exec-range indexing pass (`store_exec_begin/end`), `update_mem_for_exec`, edit windows with writable AUB-backed pages.
- **Dependencies:** `aub_read`, `aub_mem`, ImGui, intel decode/spec/disasm utilities.
- **Integration role:** GUI companion to CLI decoders, enabling navigation and live memory edits.
- **Risks:** Complex lifetime management, assert-prone on malformed traces, and writable-mapping edits can corrupt backing data.
- **Study notes:** Architecture is two-pass: first identify exec chunks, then replay state up to selected exec for contextual decode.

## `sources/graphics/mesa/src/intel/tools/aubinator_viewer.h`
- **Purpose:** Shared viewer decode/UI state definitions.
- **Important symbols/config:** `aub_viewer_cfg`, `aub_viewer_decode_cfg`, URB stage structs, `aub_viewer_decode_ctx` callbacks and state-base fields.
- **Dependencies:** ImGui + decoder/disassembler types.
- **Integration role:** Contract between viewer UI and decoder renderer.
- **Risks:** Callback misuse can break dynamic tools (shader view/edit hooks).
- **Study notes:** `decode_ctx` is the main extensibility surface.

## `sources/graphics/mesa/src/intel/tools/aubinator_viewer_decoder.cpp`
- **Purpose:** Instruction-level decode/render logic for viewer, with command-specific enrichments.
- **Important symbols/config:** `ctx_get_bo`, `aub_viewer_print_group`, decoder tables (`display_decoders`, `info_decoders`), recursive `aub_viewer_render_batch`.
- **Dependencies:** intel spec/group iterators, ImGui rendering, BO provider callback.
- **Integration role:** Converts raw batches into interactive semantic views (state pointers, samplers, shaders, URB, etc.).
- **Risks:** Heuristic count guesses, recursion depth guard only by batch-start counter, and many command-name string matches.
- **Study notes:** Best entrypoints: `aub_viewer_render_batch` and `handle_state_base_address`.

## `sources/graphics/mesa/src/intel/tools/aubinator_viewer_urb.h`
- **Purpose:** Small ImGui helper widget to visualize URB allocation and constant input regions.
- **Important symbols/config:** `AubinatorViewerUrb::DrawAllocation`, hover tooltip logic.
- **Dependencies:** ImGui drawing APIs, `aub_decode_urb_stage_state`.
- **Integration role:** Optional visualization invoked from viewer decoder (`3DPRIMITIVE` path).
- **Risks:** `end_urb_offset` zero can cause invalid scaling/division behavior.
- **Study notes:** Stateless renderer except for row height; good candidate for standalone unit tests.

## `sources/graphics/mesa/src/intel/tools/error2aub.c`
- **Purpose:** Convert i915 textual error_state dumps into replayable AUB files.
- **Important symbols/config:** BO discovery/classification (`struct bo`), `engine_from_name`, ascii85 data ingestion, context patching (ring head/tail + pml4 fields), `aub_write_*` emission.
- **Dependencies:** `aub_write`, `error_decode_lib`, Mesa engine enums.
- **Integration role:** Recovery path from production crash dumps to simulator-friendly AUB replay.
- **Risks:** Strong dependence on dump text format and context layout offsets; chooses first batch as trigger; unknown BO handling may zero-fill.
- **Study notes:** Critical section is BO table reconstruction followed by per-type emission strategy.

## `sources/graphics/mesa/src/intel/tools/error2hangdump.c`
- **Purpose:** Convert i915/Xe dumps into Intel hang-dump (`.dmp`) format for `intel_hang_replay`.
- **Important symbols/config:** i915 parser mirrors `error2aub` BO extraction; Xe path delegates to `read_xe_data_file`; engine selection via `--engine`.
- **Dependencies:** `error2hangdump_lib`, `error2hangdump_xe`, `error_decode_lib`.
- **Integration role:** Produces structured binary dump format for downstream replay/view/edit tooling.
- **Risks:** Requires expected batch/HW-context presence; textual parser fragility; engine filter can miss intended workload.
- **Study notes:** Compare with `error2aub` to see shared parsing patterns and different serialization target.

## `sources/graphics/mesa/src/intel/tools/error2hangdump_lib.c`
- **Purpose:** Binary block writer for generic hang-dump records.
- **Important symbols/config:** `write_header`, `write_buffer`, `write_hw_image_buffer`, `write_exec`.
- **Dependencies:** `intel_hang_dump.h` block structs/constants.
- **Integration role:** Serialization core used by i915 and Xe converters.
- **Risks:** No explicit `fwrite` error checks.
- **Study notes:** Straight struct-dump I/O; ABI/layout compatibility is critical.

## `sources/graphics/mesa/src/intel/tools/error2hangdump_lib.h`
- **Purpose:** Shared failure macros and write API declarations for hangdump conversion.
- **Important symbols/config:** `_fail`, `_fail_if`, `fail_if`, `fail`.
- **Dependencies:** stdio/stdarg stdlib.
- **Integration role:** Centralized abort-on-error behavior across hangdump tools.
- **Risks:** Immediate `abort()` may hinder graceful CLI error reporting.
- **Study notes:** Consistent with Mesa tooling style: fail-fast over recovery.

## `sources/graphics/mesa/src/intel/tools/error2hangdump_xe.c`
- **Purpose:** Xe dump to hang-dump converter with VM property preservation.
- **Important symbols/config:** topic parser loop, VM entry/hwctx assembly, `write_xe_vm_flags`, `write_xe_buffer`, multi-`write_exec`.
- **Dependencies:** `error_decode_xe_lib`, `error2hangdump_xe_lib`, hangdump core helpers.
- **Integration role:** Xe-specific producer for replayable hang dumps, including VMA metadata.
- **Risks:** Assumes topic order/consistency; partial allocation failures continue and may yield incomplete dumps.
- **Study notes:** Differentiates batch BOs by address match against `batch_addr[]` list.

## `sources/graphics/mesa/src/intel/tools/error2hangdump_xe.h`
- **Purpose:** Xe hangdump conversion entrypoint declaration.
- **Important symbols/config:** `read_xe_data_file(FILE*, FILE*, bool)`.
- **Dependencies:** stdio/bool types.
- **Integration role:** Called from generic `error2hangdump.c`.
- **Risks:** Minimal.
- **Study notes:** Keep signature synchronized with caller flags/options.

## `sources/graphics/mesa/src/intel/tools/error2hangdump_xe_lib.c`
- **Purpose:** Xe-specific hangdump block writers.
- **Important symbols/config:** `write_xe_vm_flags`, `write_xe_buffer` (fills `props` fields into BO header).
- **Dependencies:** `intel_hang_dump.h`, Xe VMA properties struct.
- **Integration role:** Extends generic hangdump serialization with Xe VM metadata.
- **Risks:** Struct field mapping must stay aligned with kernel/user ABI definitions.
- **Study notes:** Key bridge from parsed textual properties to binary replay metadata.

## `sources/graphics/mesa/src/intel/tools/error2hangdump_xe_lib.h`
- **Purpose:** Declarations for Xe-specific hangdump writers.
- **Important symbols/config:** APIs for VM flags and BO serialization with properties.
- **Dependencies:** `error_decode_xe_lib.h`.
- **Integration role:** Shared between Xe parser and serialization implementation.
- **Risks:** Minimal.
- **Study notes:** Thin header, but ties parser-side property model to output writer.

## `sources/graphics/mesa/src/intel/tools/error_decode_lib.c`
- **Purpose:** Shared binary decode primitives (ASCII85 + optional zlib inflate).
- **Important symbols/config:** `ascii85_decode_char`, `ascii85_decode`, `zlib_inflate`.
- **Dependencies:** zlib, dynamic memory allocation.
- **Integration role:** Common payload decoding for i915/Xe crash dump parsers.
- **Risks:** Trusts input shape strongly; realloc failure handling returns 0 but callers must check rigorously.
- **Study notes:** `~`/`:` callers decide whether to inflate compressed payloads.

## `sources/graphics/mesa/src/intel/tools/error_decode_lib.h`
- **Purpose:** Public interface for decode helpers.
- **Important symbols/config:** prototypes for ASCII85 and inflate helpers.
- **Dependencies:** stdint/stdbool.
- **Integration role:** Shared include across converters/decoders.
- **Risks:** Minimal.
- **Study notes:** Small but central utility API.

## `sources/graphics/mesa/src/intel/tools/error_decode_xe_lib.c`
- **Purpose:** Parser and VM container utilities for Xe textual coredump format.
- **Important symbols/config:** topic detection, parameter readers, VM line/property parsers, binary line parser, VM entry append/lookup, partial-address data view helpers.
- **Dependencies:** generic decode lib, GEM address canonicalization helper, hangdump constants for property validation.
- **Integration role:** Foundational library used by Xe decode and Xe hangdump conversion paths.
- **Risks:** Parsing is string-fragile; linear VM lookup may scale poorly; some paths log-and-continue on malformed data.
- **Study notes:** `error_decode_xe_vm_entry_get` + `*_address_get_data/len` are the key BO resolution path used by decoders.

## `sources/graphics/mesa/src/intel/tools/error_decode_xe_lib.h`
- **Purpose:** Shared Xe parser/VM model declarations.
- **Important symbols/config:** topic/type enums, `xe_vma_properties`, `xe_vm_entry`, `xe_vm`, parser and VM management APIs.
- **Dependencies:** `intel_hang_dump.h` for property constant compatibility.
- **Integration role:** Type contract across Xe tooling modules.
- **Risks:** Enum/value drift with kernel output schema can break interpretation.
- **Study notes:** Read this first before diving into Xe parser implementations.

