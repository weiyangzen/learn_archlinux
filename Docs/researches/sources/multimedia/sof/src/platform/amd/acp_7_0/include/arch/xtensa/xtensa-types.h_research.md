# Research: sources/multimedia/sof/src/platform/amd/acp_7_0/include/arch/xtensa/xtensa-types.h

Source group: `group-025933-24417e7c3599`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/amd/acp_7_0/include/arch/xtensa/idma.h`

- **Purpose:** Primary Xtensa iDMA library header for ACP 7.0, but effectively a large header-only implementation too. It defines hardware register mapping, descriptor formats, compile-time feature gating, public APIs (task mode + fixed-buffer mode), and many inline/internal helpers that directly program iDMA.
- **Important symbols/configuration:**
  - Feature gates: `IDMA_USE_64B_DESC`, `IDMA_USE_WIDE_API`, `LIBIDMA_USE_MULTICHANNEL_API`, `IDMA_USE_INTR`, `IDMA_USERMODE`, `IDMA_USE_WIDE_ADDRESS_COMPILE`.
  - Hardware layout: `IDMAREG_BASE(...)`, `IDMA_REG_*` offsets, state bits `IDMA_STATE_*`, interrupt mappings `IDMA_DONE_INT/IDMA_ERR_INT`.
  - Descriptor/control definitions: `idma_desc_t`, `idma_2d_desc_t`, `idma_desc64_t`, control flags like `DESC_NOTIFY_W_INT`, `DESC64_IDMA_LONG_ADDR`, subtype macros for 1D/2D/3D/FBC/ZVC.
  - Public status/error enums: `idma_status_t`, `task_status_t`, `idma_hw_error_t` bitmasks.
  - Buffer/task plumbing: opaque `idma_buffer_t` externally, real `idma_buf_struct` internally with queue/state fields.
- **Dependencies:** Xtensa HAL/core config headers (`xtensa/hal.h`, `xtensa/config/core-isa.h`, external regs), local OS shim `idma_os.h`, C runtime headers (`stdint.h`, `stddef.h`, `time.h`), and external symbols/functions such as `idma_chan_buf_get`, `g_idma_ctrl`, `g_idma_buf_ptr`.
- **Integration role:** This is the low-level DMA contract between SOF platform code and Xtensa iDMA hardware. Upper layers build descriptors/tasks through this API; this layer handles channel selection, descriptor ring bookkeeping, interrupt-safe scheduling, and hardware register writes.
- **Risks/footguns:**
  - Heavy compile-time branching can silently change ABI/API behavior across builds (single vs multi-channel, 32-bit vs wide addressing, 16/32/64-byte descriptor families).
  - Many raw pointer/integer casts and manual address field packing (`void*` ↔ `uint32_t*`) are architecture-sensitive.
  - Concurrency safety relies on `IDMA_DISABLE_INTS` macros; misconfiguration (`IDMA_USE_INTR=0`) shifts correctness burden to polling/process calls.
  - Header contains substantial inline logic, so macro/environment mismatch can produce subtle per-TU behavior differences.
  - Some APIs return generic negative error codes while others return status-like counters; callers must distinguish correctly.
- **Study notes:**
  - Map feature macros to actual ACP_7_0 Xtensa config values first; that determines the real active API surface.
  - Trace `idma_*_i` out-of-line implementations and `idma_os.h` interrupt/thread hooks to understand runtime behavior.
  - Validate which advanced modes are enabled in this target (`2DPRED`, `FBC`, `ZVC`, wide addressing) before reviewing call sites.

## `sources/multimedia/sof/src/platform/amd/acp_7_0/include/arch/xtensa/xtensa-types.h`

- **Purpose:** Minimal portability/type helper header for Xtensa C and assembly contexts.
- **Important symbols/configuration:**
  - Assembly mode (`_ASMLANGUAGE`/`__ASSEMBLER__`): redefines `INT*_C`/`UINT*_C` constants for assembler compatibility.
  - C/C++ mode: includes `<stdint.h>`, defines `XT_INLINE` (`always_inline` with C89/C99 compatibility), and `UNUSED(x)` to suppress warnings/MISRA noise.
- **Dependencies:** Standard `<stdint.h>` in C/C++ path only; no project-local dependencies.
- **Integration role:** Shared foundational header used by low-level platform headers (including `idma.h`) to normalize integer literal macros and inline semantics across toolchains/languages.
- **Risks/footguns:**
  - Macro redefinitions of standard integer constant helpers in assembly context can conflict if include ordering is unusual.
  - `always_inline` may complicate debugging and can increase code size if overused through `XT_INLINE`.
- **Study notes:**
  - Treat this as infrastructure glue, not business logic.
  - When debugging assembly/C interface issues, verify which compilation path (assembler vs C/C++) is active and which macro definitions are in effect.

