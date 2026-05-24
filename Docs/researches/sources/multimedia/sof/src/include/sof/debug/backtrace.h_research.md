# Research: sources/multimedia/sof/src/include/sof/debug/backtrace.h

Source group: `group-025891-253426aabaf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/include/sof/debug/backtrace.h`

**Purpose**
- Thin wrapper header that exposes architecture-specific backtrace support through a stable SOF include path.

**Important symbols / configuration**
- Include guard: `__SOF_DEBUG_BACKTRACE_H__`
- Only symbol-level behavior is delegated via:
  - `#include <arch/debug/backtrace.h>`

**Dependencies**
- Hard dependency on arch layer implementation at `arch/debug/backtrace.h`.

**Integration role**
- Acts as abstraction boundary: generic SOF code can include `sof/debug/backtrace.h` without directly depending on arch include paths.

**Risks**
- If an architecture does not provide compatible `arch/debug/backtrace.h`, build breaks or backtrace APIs diverge silently across platforms.

**Study notes**
- Actual behavior and callable APIs must be studied in the arch-specific header(s), not here.

---

### FILE: `sources/multimedia/sof/src/include/sof/debug/debug.h`

**Purpose**
- Central debug utility header for SOF firmware: mailbox dumps, lightweight runtime breadcrumbs, and trace hex dumping, with compile-time gating by debug/trace configs.

**Important symbols / configuration**
- Compile-time requirement:
  - `RELATIVE_FILE` must be defined or compilation fails (`#error ... sof_append_relative_path_definitions`).
- Config switches:
  - `CONFIG_DEBUG` enables mailbox/object dump macros and `SOF_IPC_INFO_BUILD` in ready flags.
  - `CONFIG_TRACE` enables `dump_hex(...)`.
  - `CONFIG_GDB_DEBUG` contributes `SOF_IPC_INFO_GDB` to `DEBUG_SET_FW_READY_FLAGS`.
- Key macros:
  - `DEBUG_SET_FW_READY_FLAGS`
  - Mailbox breadcrumbs/value/data dumps: `dbg`, `dbg_at`, `dbg_val`, `dbg_val_at`, `dump`, `dump_at`
  - Object dump helpers: `dump_object`, `dump_object_ptr`, `dump_object_ptr_at`
  - Endianness helper: `bswap32`
  - Trace chunk dumper: `dump_hex(ptr, idx, len)` (up to 4 words/call, increments `idx`)

**Dependencies**
- SOF/RTOS headers for panic/cache/cpu/string/mailbox and IPC info/trace.
- `mailbox_get_debug_base()` is required for debug memory writes.
- `comp_info(dev, ...)` is required for `dump_hex` under `CONFIG_TRACE`.
- Uses `IS_ENABLED(...)` config idiom.

**Integration role**
- Provides low-overhead diagnostics in firmware where standard debugging is limited.
- Encodes file/function/line breadcrumbs into shared mailbox memory for postmortem or host-side inspection.
- Adds firmware capability bits (`BUILD`, `GDB`) during FW ready signaling.

**Risks**
- Macros are side-effect-prone and untyped (multiple evaluation concerns are limited here but still macro-based).
- `dbg` only stores first 4 chars of `RELATIVE_FILE` and `__func__`, so identifiers are lossy.
- Raw mailbox writes have no bounds checks; misuse of offsets/counts can corrupt debug region.
- `dump_hex` assumes specific context (`dev` symbol in scope) and always byte-swaps (TODO notes portability issue).
- Non-debug builds compile to no-ops, potentially hiding logic if callers rely on side effects.

**Study notes**
- Verify mailbox layout/size expectations where these macros are consumed.
- Trace decoding must account for forced `bswap32` behavior.
- Check call sites for hidden assumptions (`dev` presence, word alignment, object size `% 4 == 0`).

