# Research: sources/multimedia/sof/src/platform/library/CMakeLists.txt

Source group: `group-026014-931ea4c257a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/library/CMakeLists.txt`
- **Purpose**: Declares the platform `library` build composition for SOF sources.
- **Important symbols/configuration**:
  - `add_subdirectory(lib)`
  - `add_subdirectory(schedule)`
  - `add_local_sources(sof panic.c platform.c init.c)`
- **Dependencies**: Relies on parent CMake functions/macros (`add_local_sources`) and the two subdirectories existing with valid CMake logic.
- **Integration role**: Wires this platform layer into the `sof` target and ensures panic/platform/init implementations are compiled for this variant.
- **Risks**:
  - Build-time coupling to custom CMake macros; missing macro definitions upstream would break configuration.
  - Ordering/selection of source files is static; feature toggles are not visible here.
- **Study notes**: Follow `lib/` and `schedule/` CMake files next to understand what this platform library contributes beyond these three C files.

### FILE: `sources/multimedia/sof/src/platform/library/init.c`
- **Purpose**: Provides the firmware-global SOF context instance and accessor.
- **Important symbols/configuration**:
  - `static struct sof sof;` (single static instance)
  - `struct sof *sof_get()` returns `&sof`
- **Dependencies**:
  - `#include <rtos/sof.h>` for `struct sof`
  - `#include <stdlib.h>` (present but unused in this file)
- **Integration role**: Central entry point for retrieving mutable global runtime context used by platform/system init code.
- **Risks**:
  - Singleton global state can make lifecycle/reset behavior implicit.
  - No explicit initialization routine here; correctness depends on static zero-init and later setup.
- **Study notes**: Track all callers of `sof_get()` to map ownership and mutation points of the shared `struct sof`.

### FILE: `sources/multimedia/sof/src/platform/library/panic.c`
- **Purpose**: Minimal panic backend for this library platform.
- **Important symbols/configuration**:
  - `void __panic(uint32_t p, const char *filename, uint32_t linenum)` ignores arguments and calls `abort()`.
- **Dependencies**:
  - `#include <rtos/panic.h>` for panic interface
  - `#include <stdlib.h>` for `abort()`
- **Integration role**: Satisfies required panic symbol in this platform variant; escalates all panics to process abort.
- **Risks**:
  - Drops panic metadata (`p`, `filename`, `linenum`), reducing postmortem observability.
  - Hard abort behavior may be unsuitable for environments expecting controlled recovery/logging.
- **Study notes**: Compare with other platform panic implementations to see expected diagnostics or fault-handling behavior.

### FILE: `sources/multimedia/sof/src/platform/library/platform.c`
- **Purpose**: Implements core platform initialization hooks and shared mailbox/timer stubs for the library target.
- **Important symbols/configuration**:
  - `static SHARED_DATA struct timer timer = {};`
  - `static uint8_t mailbox[...]` sized by mailbox region macros:
    - `MAILBOX_DSPBOX_SIZE`, `MAILBOX_HOSTBOX_SIZE`, `MAILBOX_EXCEPTION_SIZE`,
      `MAILBOX_DEBUG_SIZE`, `MAILBOX_STREAM_SIZE`, `MAILBOX_TRACE_SIZE`
  - `uint8_t *get_library_mailbox()`
  - `platform_init(struct sof *sof)` sequence:
    1. assign `platform_timer`/`cpu_timers`
    2. `platform_clock_init(sof)` (empty)
    3. `scheduler_init_edf()`
    4. `sa_init(sof, CONFIG_SYSTICK_PERIOD)`
    5. `dmac_init(sof)` (stub returns 0)
    6. `ipc_init(sof)`
    7. `dai_init(sof)`
  - `platform_context_save()` stub returns 0.
- **Dependencies**:
  - SOF RTOS types (`rtos/sof.h`, `rtos/timer.h`)
  - IPC (`sof/ipc/driver.h`)
  - Scheduler (`sof/schedule/edf_schedule.h`, `sof/schedule/ll_schedule_domain.h`)
  - Agent/mailbox/DAI subsystems
  - Build-time configs such as `CONFIG_SYSTICK_PERIOD`
- **Integration role**: Acts as platform glue: seeds runtime pointers in `struct sof`, initializes scheduler/agent/IPC/DAI, and provides mailbox backing storage.
- **Risks**:
  - Several stubs/no-ops (`platform_clock_init`, `dmac_init`, `platform_context_save`) may hide unimplemented platform behavior.
  - Commented-out timer domain initialization suggests incomplete low-latency scheduling setup in this variant.
  - No error checking of init calls in `platform_init`; failures (if any) are not propagated.
- **Study notes**:
  - Verify whether this file is intended for simulation/test/library builds where stubs are acceptable.
  - Inspect callers/consumers of `get_library_mailbox()` and mailbox layout assumptions.
  - Cross-check other platform implementations for expected `platform_timer_domain` setup and error-handling patterns.

