# Research: sources/graphics/mesa/src/intel/tools/intel_eu_stall_viewer.cpp

Source group: `group-021549-c7990b664682`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/tools/gfx10_context.h`
- **Purpose:** Emits prebuilt logical-ring context images (render/blitter/video) for Gfx10 into a dword buffer.
- **Key symbols/config:** `gfx10_*_context_init`, `CONTEXT_RENDER_SIZE`/`CONTEXT_OTHER_SIZE`, `MI_LOAD_REGISTER_IMM_vals`, `MI_BATCH_BUFFER_END | 1`.
- **Dependencies:** `intel_context.h` macros/constants and `intel_context_parameters` (`ring_addr`, `ring_size`, `pml4_addr`).
- **Integration role:** Used by AUB/dump tooling when synthesizing executable GPU contexts for replay/simulation.
- **Risks:** Hardcoded MMIO offsets and exact NOOP padding are fragile across gens/steppings; any mismatch can make replay invalid.

### `sources/graphics/mesa/src/intel/tools/gfx8_context.h`
- **Purpose:** Same as Gfx10 header, but for Gfx8-era register layout/context format.
- **Key symbols/config:** `gfx8_*_context_init`, PDP programming, ring/head/tail setup, power clock state write.
- **Dependencies:** Same `intel_context.h` macro layer and context parameter struct.
- **Integration role:** Gen-specific context image backend selected by tooling for older hardware.
- **Risks:** `RING_BUFFER_CONTROL` in render path uses `(params->ring_addr - 4096) | 1` (looks inconsistent with other paths using `ring_size`); also one `*data = 0` (no increment) pattern may be accidental and layout-sensitive.

### `sources/graphics/mesa/src/intel/tools/intel_aub.h`
- **Purpose:** Defines AUB trace format opcodes, trace types, address-space bits, and state-structure typing helpers.
- **Key symbols/config:** `CMD_MEM_TRACE_*`, `AUB_TRACE_OP_*`, `AUB_TRACE_TYPE_*`, `aub_state_struct_type`, `AUB_TRACE_TYPE()` / `AUB_TRACE_SUBTYPE()`.
- **Dependencies:** Consumers in AUB writer/decoder code; no runtime logic beyond inline decode helpers.
- **Integration role:** Shared ABI contract between generated trace streams and replay/analysis tools.
- **Risks:** Bitfield constants are protocol-critical; incorrect composition silently corrupts trace interpretation.

### `sources/graphics/mesa/src/intel/tools/intel_context.h`
- **Purpose:** Common constants/macros/types for context-image construction across gens.
- **Key symbols/config:** ring/context sizes, MMIO unit base macros, `MI_LOAD_REGISTER_IMM_vals` variadic encoder, `intel_context_parameters`.
- **Dependencies:** `util/macros.h`; includes `gfx8_context.h` and `gfx10_context.h`.
- **Integration role:** Central glue used by context-init headers and dump/replay code paths.
- **Risks:** Size constants are shared assumptions; changing one without matching per-gen layout logic can break emitted context blobs.

### `sources/graphics/mesa/src/intel/tools/intel_dev_info.c`
- **Purpose:** CLI utility to print Intel GPU topology/capabilities, optional hwconfig/workarounds, and JSON dump.
- **Key symbols/config:** `print_base_devinfo`, `print_regions_info`, `print_wa_info`, `--platform`, `--json`, `--all`.
- **Dependencies:** libdrm device enumeration, `intel_device_info*` APIs, hwconfig, Parson JSON, BRW blake3 helper.
- **Integration role:** Diagnostics/tooling entrypoint for platform introspection and serialized devinfo generation.
- **Risks:** Limited device array (`devices[8]`), render-node open failures are silently skipped, typo in error text (“Not device found”).

### `sources/graphics/mesa/src/intel/tools/intel_dump_gpu.c`
- **Purpose:** `LD_PRELOAD` shim that intercepts i915 ioctls and writes AUB traces from live app execution.
- **Key symbols/config:** BO table (`struct bo`), `dump_execbuffer2`, `intercept_ioctl`, config via `INTEL_DUMP_GPU_CONFIG`.
- **Dependencies:** i915 UAPI, AUB writer, intel_devinfo/intel_debug metadata, dynamic libc symbol interposition (`dlsym`).
- **Integration role:** Main capture engine behind `intel_dump_gpu` script.
- **Risks:** Fixed BO/FD caps (`MAX_BO_COUNT`, `MAX_FD_COUNT`), complex state tracking across many ioctl paths, device-override behavior can diverge from real kernel semantics.

### `sources/graphics/mesa/src/intel/tools/intel_dump_gpu.in`
- **Purpose:** User-facing launcher script for dump shim.
- **Key symbols/config:** Writes temp config file; supports `--device/--platform`, `--frame`, `--only-capture`, `-v/-vv`, optional gdb.
- **Dependencies:** `libintel_dump_gpu.so` via `LD_PRELOAD`.
- **Integration role:** Thin UX wrapper that converts CLI options into key-value config consumed by `intel_dump_gpu.c`.
- **Risks:** Script parsing is shell-fragile if unusual argument values are passed; output defaults to `intel.aub`.

### `sources/graphics/mesa/src/intel/tools/intel_eu_stall_viewer.cpp`
- **Purpose:** ImGui viewer correlating per-instruction EU stall CSV data with shader disassembly text dumps.
- **Key symbols/config:** `stall_type`, `shader` class, sparse `shader_map`, heatmap rendering.
- **Dependencies:** ImGui + Mesa imgui wrapper, `util_sparse_array`, C++ filesystem/regex/streams.
- **Integration role:** Post-processing UI for `intel_monitor` output + shader dumps.
- **Risks:** `stall_csv_filename` is not initialized before option parsing; shader load path uses `new shader(path)` then copy-constructs via pointer ctor (likely leak/odd ownership); O(N) instruction hit lookup can be expensive.

### `sources/graphics/mesa/src/intel/tools/intel_hang_replay.c`
- **Purpose:** Replays hang dump files (`intel_error2hangdump` output) against i915/Xe to reproduce hangs.
- **Key symbols/config:** block parser, `process_i915_dmp_file`, `replay_dmp_file`, options (`--list`, `--shader`, `--dumpable`, `--scratch`).
- **Dependencies:** hang dump common structs, i915/Xe replay helpers, dynarray, disassembler helper.
- **Integration role:** Core CLI replay frontend, dispatching to i915 or Xe backend.
- **Risks:** Heavy use of `assert`/`exit` for runtime errors; block parsing assumptions are strict and can fail hard on malformed dumps.

### `sources/graphics/mesa/src/intel/tools/intel_hang_replay_lib.c`
- **Purpose:** Small shared helpers for hang replay backends.
- **Key symbols/config:** `compare_bos`, `skip_data`, `write_malloc_data`.
- **Dependencies:** `gem_bo` struct from header; POSIX read/lseek.
- **Integration role:** Utility layer reused by i915/Xe replay code.
- **Risks:** `compare_bos` returns boolean-like value, not full three-way comparator, so qsort ordering is technically non-compliant.

### `sources/graphics/mesa/src/intel/tools/intel_hang_replay_lib.h`
- **Purpose:** Shared data model/API for hang replay modules.
- **Key symbols/config:** `struct gem_bo` (file offset, GPU offset, size, props), helper declarations.
- **Dependencies:** `intel_hang_dump.h`.
- **Integration role:** Contract between parser (`intel_hang_replay.c`) and backend implementations.
- **Risks:** `gem_bo` reuses `offset` for different meanings in some flows (GPU VA vs host pointer for USERPTR), increasing misuse risk.

### `sources/graphics/mesa/src/intel/tools/intel_hang_replay_xe.c`
- **Purpose:** Xe-specific replay backend: create VM, create/bind BOs, set HW image, execute, sync/wait.
- **Key symbols/config:** syncobj helpers, `xe_vm_bind`, `process_xe_dmp_file`, handling for null/read-only/userptr memory types.
- **Dependencies:** Xe DRM UAPI, intel ioctl wrappers, perf/private headers, shared replay lib.
- **Integration role:** Called by generic replay frontend when `devinfo->kmd_type == XE`.
- **Risks:** Complex cleanup/error paths; USERPTR path repurposes `bo->offset`; compressed PAT only warns (no robust handling).

### `sources/graphics/mesa/src/intel/tools/intel_hang_replay_xe.h`
- **Purpose:** Declaration for Xe replay entrypoint.
- **Key symbols/config:** `process_xe_dmp_file(...)` signature includes VM flags, dumpable toggle, scratch toggle.
- **Dependencies:** dynarray, device info, hang dump structs.
- **Integration role:** Interface boundary between frontend replay parser and Xe backend.
- **Risks:** API surface is broad and easy to call inconsistently if shared struct semantics change.

### `sources/graphics/mesa/src/intel/tools/intel_hang_viewer.cpp`
- **Purpose:** Interactive ImGui viewer/editor for hang dumps (BOs, batch decode, shader disassembly, AUX page tables).
- **Key symbols/config:** global `context`, window classes (`batch_window`, `shader_window`, `edit_window`, `aux_tt_window`), block parser.
- **Dependencies:** ImGui, aubinator viewer decode helpers, intel spec/disassembler, hang dump format.
- **Integration role:** GUI analysis companion for hang capture/replay workflow.
- **Risks:** Large mutable global state; parsing assumes valid block layout; `open_memstream`-allocated buffer in shader window is not visibly freed.

### `sources/graphics/mesa/src/intel/tools/intel_measure.py`
- **Purpose:** Parses utrace CSV logs into condensed GPU timing CSV (`eop` or `top`) with optional annotation filtering.
- **Key symbols/config:** `Line`, `Annotations`, `Utrace_Parser`, modes `--eop/--top`, `--trace`.
- **Dependencies:** Python stdlib (`argparse`, `re`, `pathlib`).
- **Integration role:** Offline analysis script for Mesa GPU trace instrumentation.
- **Risks:** Annotation nesting is explicitly incomplete; relies on regex/string formats that may drift; stores begins by function name only (can conflict for nested same-name events).

### `sources/graphics/mesa/src/intel/tools/intel_monitor.c`
- **Purpose:** CLI sampler framework currently focused on EU stall sampling (Xe2+), stop-on-keypress, dump CSV.
- **Key symbols/config:** sampling mode enum, `kbhit`, plug-in function pointers (`do_sample`, `do_dump_results`, `do_close`), `-e/-t/-f`.
- **Dependencies:** libdrm enumeration, `intel_monitor_eustall.*`, device info APIs.
- **Integration role:** Runtime collector that feeds `intel_eu_stall_viewer`.
- **Risks:** Polling loop with terminal mode toggling per iteration is coarse; no signal-driven shutdown path; mode extensibility exists but only one mode implemented.

### `sources/graphics/mesa/src/intel/tools/intel_monitor_eustall.c`
- **Purpose:** EU stall stream lifecycle: open OA stream, poll/read samples, accumulate, sort, and emit CSV.
- **Key symbols/config:** `eustall_setup/sample/dump_results/close`, `intel_perf_eustall_*` calls.
- **Dependencies:** perf backend APIs, hash table utilities, qsort.
- **Integration role:** Sampling backend called by `intel_monitor`.
- **Risks:** `compare_ip_addr` uses subtraction cast to `int` (overflow risk); memory ownership split between hash entries and dump loop is delicate.

### `sources/graphics/mesa/src/intel/tools/intel_monitor_eustall.h`
- **Purpose:** Public config struct and API for EU stall monitor backend.
- **Key symbols/config:** `struct eustall_config` fields for fd/buffer/rates/result accumulator.
- **Dependencies:** `perf/intel_perf.h`.
- **Integration role:** Shared interface between monitor frontend and eustall implementation.
- **Risks:** Struct is mutable and directly exposed; callers can misuse lifecycle state (`fd`, `record_size`, buffer pointers).

### `sources/graphics/mesa/src/intel/tools/intel_noop_drm_shim.c`
- **Purpose:** Fake i915 DRM shim for running tools/drivers without real hardware, with optional JSON device info injection.
- **Key symbols/config:** ioctl dispatch table, BO/mmap/context/query handlers, env vars `INTEL_STUB_GPU_*`.
- **Dependencies:** drm-shim framework, intel devinfo serialization, i915 UAPI.
- **Integration role:** Backing library for `intel_stub_gpu` wrapper and CI/offline testing scenarios.
- **Risks:** Many ioctl responses are simplified/no-op; behavior may diverge from real kernel and mask real bugs.

### `sources/graphics/mesa/src/intel/tools/intel_sanitize_gpu.c`
- **Purpose:** `LD_PRELOAD` sanitizer that pads GEM BOs and checks padding after execution to detect GPU OOB writes.
- **Key symbols/config:** fd->BO-size tracking hash tables, `create_with_padding`, `exec_and_check_padding`, noise generation.
- **Dependencies:** i915 ioctls, pthread mutex, Mesa hash/log/cache ops.
- **Integration role:** Runtime debugging guardrail for memory corruption by GPU workloads.
- **Risks:** Global mutex around intercepted calls can serialize/slow workloads; only covers some allocation paths; abort-on-detection behavior is hard-stop.

### `sources/graphics/mesa/src/intel/tools/intel_sanitize_gpu.in`
- **Purpose:** Launcher script for sanitize shim with optional gdb wrapper.
- **Key symbols/config:** `LD_PRELOAD` injection of `libintel_sanitize_gpu.so`.
- **Dependencies:** Installed libexec path from Meson config.
- **Integration role:** User entrypoint for sanitizer workflow.
- **Risks:** Minimal argument handling by design; invalid options exit helpfully.

### `sources/graphics/mesa/src/intel/tools/intel_stub_gpu.in`
- **Purpose:** Launcher script to run apps against noop DRM shim with selected fake platform.
- **Key symbols/config:** `INTEL_STUB_GPU_PLATFORM`, optional `--gdb`/`--valgrind`, `MESON_DEVENV` path behavior.
- **Dependencies:** `libintel_noop_drm_shim.so`.
- **Integration role:** UX wrapper for shim-based testing.
- **Risks:** Defaults to `skl` if unspecified; platform mismatch can produce misleading results.

### `sources/graphics/mesa/src/intel/tools/intel_tools.c`
- **Purpose:** Shared abstraction helpers over BRW/ELK disassembly and decoder init.
- **Key symbols/config:** `intel_disassemble`, `intel_decoder_init`, `not_supported`.
- **Dependencies:** BRW/ELK compiler/ISA/decoder components, `intel_device_info`.
- **Integration role:** Common utility library used by hang/aub viewers and replay tooling.
- **Risks:** Build-time feature gating (`INTEL_USE_ELK`) causes runtime hard-fail on unsupported gens.

### `sources/graphics/mesa/src/intel/tools/intel_tools.h`
- **Purpose:** Public header for `intel_tools` helper APIs and ISA union wrapper.
- **Key symbols/config:** `struct intel_isa_info`, C/C++ linkage guards, helper prototypes.
- **Dependencies:** Intel decoder and compiler ISA headers.
- **Integration role:** Shared include boundary for tools needing disassembly/decoder setup.
- **Risks:** Union layout depends on compile-time feature set; consumers must match build config.

### `sources/graphics/mesa/src/intel/tools/meson.build`
- **Purpose:** Build/install graph for Intel tooling: static helper lib, CLI tools, GUI viewers, preload shims, wrapper scripts.
- **Key symbols/config:** `libintel_tools`, tool executables (`intel_hang_replay`, `intel_monitor`, `intel_dev_info`, etc.), conditional blocks (`with_tools`, `with_intel_tools`), configured scripts.
- **Dependencies:** Heavy linkage on `idep_intel_dev`, decoder/compiler libs, libdrm, imgui, zlib, dl/thread/m.
- **Integration role:** Defines how all source files in this group become installable tooling artifacts.
- **Risks:** Conditional compilation means feature/tool availability depends on build options; wrappers rely on configured install paths matching runtime environment.

