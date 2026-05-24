# Research: sources/multimedia/sof/zephyr/include/sof/trace/preproc.h

Source group: `group-026235-f80ea4e62985`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/zephyr/include/sof/trace/preproc.h`

**Purpose**
- Zephyr-specific trace preprocessor guard layer for SOF.
- Enforces that legacy SOF DMA trace path is not used in Zephyr builds, and provides a minimal unused-argument helper when Zephyr logging is disabled.

**Important symbols / configuration**
- `CONFIG_TRACE`:
  - Hard build stop via `#error` if enabled.
  - Message directs users to `CONFIG_ZEPHYR_LOG`.
- `CONFIG_ZEPHYR_LOG`:
  - If **not** defined, defines `SOF_TRACE_UNUSED(arg1, ...) ((void)arg1)`.
- `SOF_TRACE_UNUSED`:
  - Only casts first argument to void; comment explicitly says this is weaker than XTOS behavior for suppressing unused warnings.

**Dependencies**
- No external includes in this header.
- Depends entirely on compile-time config macros from build system/Kconfig.

**Integration role**
- Acts as policy gate in Zephyr trace stack: blocks unsupported trace backend (`CONFIG_TRACE`) early.
- Supplies compatibility macro expected by shared SOF trace code when Zephyr logging is absent.

**Risks**
- Variadic `SOF_TRACE_UNUSED` ignoring only `arg1` can leave warnings for additional unused args.
- Misconfigured builds that still set `CONFIG_TRACE` will fail immediately (intentional, but disruptive if migration incomplete).

**Study notes**
- This file is mostly enforcement/compatibility glue, not runtime logic.
- Compare with non-Zephyr/XTOS preproc counterpart to understand macro-behavior differences and warning-suppression expectations.

---

## `sources/multimedia/sof/zephyr/include/sof/trace/trace.h`

**Purpose**
- Zephyr adaptation of SOF trace interface.
- Bridges SOF tracing to Zephyr facilities, currently using `printk`-based output with timestamp prefix.

**Important symbols / configuration**
- Include guard: `__SOF_TRACE_TRACE1_H__`.
- Conditional include block:
  - If `ZEPHYR_INCLUDE_LOGGING_LOG_H_` not already defined, includes:
    - `<zephyr/logging/log.h>`
    - `<zephyr/sys/printk.h>`
  - Defines `SOF_ZEPHYR_TRACE_LEVEL` as `LOG_LEVEL_INF`.
- `USE_PRINTK 1`:
  - Forces `mtrace_printf` override to `printk` path.
- Includes common SOF trace header:
  - `../../../../src/include/sof/trace/trace.h`
- Declares:
  - `struct timer;`
  - `uint64_t platform_timer_get(struct timer *timer);`
- Overrides `mtrace_printf`:
  - `#undef mtrace_printf`
  - New macro prints `"<cycle>: <format>\n"` via `printk` when `level <= SOF_ZEPHYR_TRACE_LEVEL`.
  - Timestamp source: `sof_cycle_get_64()`.
- Non-`USE_PRINTK` branch is unimplemented: `#error "TODO: Z_LOG()"`.

**Dependencies**
- Zephyr logging and console APIs (`LOG_LEVEL_*`, `printk`).
- SOF core trace API/header and `sof_cycle_get_64()` symbol from shared SOF code.
- Relies on C99 variadic macro behavior (`##__VA_ARGS__`).

**Integration role**
- Provides Zephyr-side runtime trace emission while preserving SOF trace call sites through `mtrace_printf` macro compatibility.
- Serves as interim backend until Zephyr-native `Z_LOG()` integration is implemented.

**Risks**
- `USE_PRINTK` hardcoded to 1 means no selectable backend; compile-time path to `Z_LOG` is intentionally blocked.
- `printk`-based tracing may differ from structured Zephyr logging behavior (filtering/transport/format consistency).
- Macro override can diverge from upstream SOF semantics if shared expectations around `mtrace_printf` evolve.
- Header end comment (`__INCLUDE_TRACE__`) does not match guard name; harmless but maintenance-noisy.

**Study notes**
- Key migration seam is `mtrace_printf` override; check where this macro is invoked to understand practical trace behavior.
- Follow-up research target: Zephyr shared memory logger + `CONFIG_TRACEM` interaction referenced in comments, since this file hints at mixed logging paths.

