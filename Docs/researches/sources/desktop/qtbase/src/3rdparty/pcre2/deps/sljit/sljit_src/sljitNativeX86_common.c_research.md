# Research: sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeX86_common.c

Source group: `group-014027-31f2d07d90a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitNativeX86_common.c`

- **Purpose:** Core x86/x64 backend for SLJIT code emission. It maps SLJIT IR ops to machine code bytes, manages jump/label patching, CPU feature detection, and emits integer/FP/SIMD/atomic/control-flow instructions.
- **Important symbols/configuration:**
  - Register maps and ABI-dependent tables: `reg_map`, `reg_lmap`, `freg_map`, `freg_lmap`, plus `_WIN64` vs non-Windows calling convention differences.
  - Encoding flags/macros: `EX86_*`, `VEX_*`, opcode constants (`ADD`, `MOV*`, `UCOMISD`, etc.), `REX_*`.
  - Feature detection path: `get_cpu_features()`, `execute_cpu_id()`, `execute_get_xcr0_low()`, cached in `cpu_feature_list`.
  - Two-pass code finalize: `reduce_code_size()` then `sljit_generate_code()`, with late patching via `generate_jump_or_mov_addr()`.
  - CPU capability API: `sljit_has_cpu_feature()`.
  - CET/shadow stack support guards: `SLJIT_CONFIG_X86_CET`, `__SHSTK__`, `emit_endbranch`, `adjust_shadow_stack`.
  - Includes architecture split files: `sljitNativeX86_32.c` / `sljitNativeX86_64.c`.
- **Dependencies:** SLJIT core macros/types (`ensure_buf`, `emit_x86_instruction`, `SLJIT_MEMCPY`, `SLJIT_UPDATE_WX_FLAGS`, jump/label structs), compiler intrinsics (`cpuid`, `_xgetbv`), and platform/compiler preprocessor gates.
- **Integration role:** This is the main executable code generator used by PCRE2’s embedded SLJIT on x86-family targets; higher-level regex JIT flow depends on this for final native code correctness/perf.
- **Risks:**
  - Heavy macro/ABI branching increases regression risk for rare compiler/OS/CPU combinations.
  - Late jump shrinking/patching is sensitive to offset math and signed range boundaries.
  - Feature probing and VEX/SSE path selection can misbehave on unusual virtualization/OSXSAVE states.
  - CET/shadow-stack paths are niche and easy to under-test.
- **Study notes:**
  - Trace one op end-to-end (`sljit_emit_op2` → helpers → `emit_x86_instruction`) to internalize encoding strategy.
  - Review jump lifecycle (`sljit_emit_jump` → `detect_*_jump_type` → patch).
  - Cross-check `compiler->mode32` transitions in 64-bit builds; many subtle bugs live there.

## FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitSerialize.c`

- **Purpose:** Serialize/deserialize `sljit_compiler` state so partially built compiler IR/buffers/metadata can be persisted and restored.
- **Important symbols/configuration:**
  - Wire-format structs: `sljit_serialized_compiler`, `*_label`, `*_jump`, `*_const`, optional `sljit_serialized_debug_info`.
  - Format guards: `SLJIT_SERIALIZE_SIGNATURE`, `SLJIT_SERIALIZE_VERSION`, `SLJIT_SERIALIZE_ALIGN`.
  - Label identity logic: `SLJIT_GET_LABEL_INDEX`, extended-label handling (`SLJIT_LABEL_ALIGNED`).
  - Introspection helpers: `sljit_jump_has_label`, `sljit_jump_has_target`, `sljit_jump_is_mov_addr`.
- **Dependencies:** SLJIT allocator/arena (`SLJIT_MALLOC`, `ensure_abuf`), compiler linked lists (`buf`, `labels`, `jumps`, `consts`), architecture-specific fields gated by preprocessor (`ARM_V6`, `MIPS`, `X86_32`, debug/status flags).
- **Integration role:** Supports checkpointing/reloading compiler construction state; useful for tooling, caching, or staged JIT pipelines.
- **Risks:**
  - Format version is fixed (`1`): any struct/layout evolution requires strict compatibility handling.
  - Endianness is encoded only by signature expectation; cross-endian interchange is effectively unsupported.
  - Deserializer has many bounds checks, but input should still be treated as untrusted and fuzzed.
  - `cpu_type` currently mainly carries debug-presence bit; not a full ISA compatibility contract.
- **Study notes:**
  - Verify round-trip invariants: counts, ordering, and label index mapping.
  - Audit all `#if` architecture fields when upgrading SLJIT to avoid silent format drift.
  - If used for persistent storage, define explicit external versioning/migration above this API.

## FILE: `sources/desktop/qtbase/src/3rdparty/pcre2/deps/sljit/sljit_src/sljitUtils.c`

- **Purpose:** Platform utility layer for locking, page-size alignment, executable allocator synchronization, and SLJIT utility stack allocation/resizing/freeing.
- **Important symbols/configuration:**
  - Allocator lock macros: `SLJIT_ALLOCATOR_LOCK/UNLOCK` with pthread mutex or Windows mutex.
  - Page granularity helper: `get_page_alignment()` (cached).
  - Stack APIs: `sljit_allocate_stack`, `sljit_free_stack`, `sljit_stack_resize`.
  - Build-mode switches: `SLJIT_UTIL_STACK`, `SLJIT_UTIL_SIMPLE_STACK_ALLOCATION`, `SLJIT_EXECUTABLE_ALLOCATOR`, `SLJIT_WX_EXECUTABLE_ALLOCATOR`, `SLJIT_SINGLE_THREADED`.
  - POSIX mapping fallback without `MAP_ANON`: `/dev/zero` path via `open_dev_zero()`.
- **Dependencies:** OS VM APIs (`VirtualAlloc/VirtualFree`, `mmap/munmap`, `posix_madvise`, `madvise`), threading primitives (pthread/Interlocked/Win32 mutex), SLJIT alloc macros.
- **Integration role:** Shared runtime substrate used by SLJIT allocator and optional managed stack utility; affects memory behavior and thread safety across backends.
- **Risks:**
  - Platform-specific VM semantics differ; commit/decommit behavior must match stack growth model.
  - `/dev/zero` fallback and lazy global fd init add legacy-path complexity.
  - `sljit_stack_resize` behavior depends on OS support (`POSIX_MADV_DONTNEED`, Windows commit/decommit), so memory pressure/perf can vary.
- **Study notes:**
  - Validate stack growth/shrink behavior under stress on each target OS.
  - Confirm lock strategy matches allocator mode (`WX` allocator paths intentionally bypass some locking codepaths).
  - For hardened deployments, review whether utility stack mode should be simple allocation or VM-backed resizing.

