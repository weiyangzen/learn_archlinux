# Research: sources/multimedia/sof/src/platform/mt8195/include/platform/trace/trace.h

Source group: `group-026047-df7c2754f9cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/mt8195/include/platform/trace/trace.h`

### Purpose
Platform-specific trace hook for MT8195 in SOF. It defines how a trace “point” value is emitted through DSP mailbox registers when the generic trace layer (`sof/trace/trace.h`) is active.

### Important symbols / configuration
- `ADSP_TRACE_POINT (0x2)`
  - Platform trace command code written to mailbox command register.
- `platform_trace_point(__x)` (macro)
  - Writes payload `__x` to `MTK_DSP_MBOX_OUT_CMD_MSG0(2)`.
  - Then writes command `ADSP_TRACE_POINT` to `MTK_DSP_MBOX_OUT_CMD(2)`.
  - Wrapped in `do { ... } while (0)` for statement safety.
- Include guards:
  - Requires `__SOF_TRACE_TRACE_H__` to be defined; otherwise triggers:
    - `#error "This file shouldn't be included from outside of sof/trace/trace.h"`
  - Enforces inclusion layering through common SOF trace header.

### Dependencies
- SOF headers:
  - `<sof/lib/mailbox.h>`
  - `<sof/lib/memory.h>`
  - `<sof/lib/io.h>` (provides `io_reg_write`)
- Platform header:
  - `<platform/drivers/mt_reg_base.h>` (provides `MTK_DSP_MBOX_OUT_CMD_MSG0`, `MTK_DSP_MBOX_OUT_CMD` register macros)

### Integration role
Bridges generic SOF tracing API to MT8195 hardware signaling path. The generic trace framework can call `platform_trace_point()` and get platform-correct mailbox writes without embedding MT8195 register details in common code.

### Risks / caveats
- Macro performs raw MMIO writes with no explicit ordering/barrier shown here; correctness relies on `io_reg_write` semantics and mailbox protocol assumptions.
- Uses hardcoded mailbox index `2`; mismatch with firmware/host expectations could route trace events incorrectly.
- Minimal type safety/debuggability due to macro form.
- Direct hardware side effect: calling from wrong context/frequency may affect mailbox traffic.

### Study notes
- Verify where `platform_trace_point()` is invoked in the generic trace path to understand trace event lifecycle.
- Check `mt_reg_base.h` definitions for mailbox instance mapping and whether index `2` is reserved for trace.
- Review host-side mailbox consumer to confirm interpretation of command `0x2` and payload format.

