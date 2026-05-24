# Research: sources/multimedia/sof/src/logging/log_backend_probe.c

Source group: `group-025910-13e735fd8e82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/logging/CMakeLists.txt`

**Purpose**
- Conditionally includes probe logging backend source into the SOF build.

**Important symbols/configuration**
- `add_local_sources_ifdef(CONFIG_LOG_BACKEND_SOF_PROBE sof log_backend_probe.c)`
- Build gate: `CONFIG_LOG_BACKEND_SOF_PROBE` (backend only compiled when enabled).

**Dependencies**
- CMake helper macro `add_local_sources_ifdef`.
- Target/source group `sof`.

**Integration role**
- Wiring point that turns on `log_backend_probe.c` at build time; without the Kconfig option, probe backend code is absent.

**Risks**
- Misconfigured `CONFIG_LOG_BACKEND_SOF_PROBE` silently disables this backend.

**Study notes**
- Check where `CONFIG_LOG_BACKEND_SOF_PROBE` is defined/selected to understand runtime availability expectations.

---

### FILE: `sources/multimedia/sof/src/logging/log_backend_probe.c`

**Purpose**
- Implements a custom Zephyr log backend for SOF probe transport, including lazy startup buffering before probe DMA/hook is ready.

**Important symbols/configuration**
- Concurrency guard:
  - `static struct k_spinlock probe_lock;`
  - Used in `.process` and `.panic` paths to prevent SMP races/garbled output.
- Output format:
  - `probe_log_format_current` initialized from `CONFIG_LOG_BACKEND_SOF_PROBE_OUTPUT`.
  - `.format_set` updates format at runtime.
  - `format_flags()` adds level/timestamp flags and optional formatted timestamp via `CONFIG_LOG_BACKEND_FORMAT_TIMESTAMP`.
- Log output plumbing:
  - `LOG_OUTPUT_DEFINE(log_output_adsp_probe, probe_char_out, log_buf, sizeof(log_buf));`
  - `LOG_BACKEND_DEFINE(log_backend_adsp_probe, ..., true);`
- Hook/buffering:
  - `probe_logging_hook_t probe_hook` set by `probe_logging_init()`.
  - Pre-buffer (`PRE_BUFFER_SIZE=4096`) stores logs until hook exists.
  - `probe_char_out()` either buffers or drains+pushes.
- Exported integration helpers:
  - `probe_logging_init(probe_logging_hook_t fn)` (`EXPORT_SYMBOL`)
  - `log_backend_probe_get()`
  - `probe_is_backend_configured()`

**Dependencies**
- Zephyr logging core/backend/output APIs (`log_backend.h`, `log_core.h`, `log_output.h`, `log_backend_std.h`), kernel spinlocks.
- SOF memory allocator (`rzalloc`, `rfree`), notifier/probe/topology headers.
- Safe copy utility `memcpy_s`.
- Optional debug path (`PROBE_LOG_DEBUG`) uses `snprintf`, cycle/time helpers.

**Integration role**
- Acts as a bridge from Zephyr log messages to SOF probe transport via callback (`probe_hook`).
- Supports boot/early phase by caching logs before transport is ready, then draining once initialized.

**Risks**
- Pre-buffer accounting: `prebuf.len` tracks total attempted bytes, while actual stored bytes are capped by `memcpy_s`; can diverge and only reflected in debug messages.
- Fixed pre-buffer size (`4096`) may drop early logs under heavy startup logging.
- `probe_hook` access is unsynchronized; expected usage appears one-time init then steady state, but concurrent reconfiguration is not protected.
- `log_push()` stops on negative hook return; partial write handling depends on hook correctness.

**Study notes**
- Verify expected contract of `probe_logging_hook_t` (return semantics, blocking behavior, thread/CPU context safety).
- Trace who calls `probe_logging_init()` and when relative to backend activation to assess early-log loss window.
- Compare with other SOF logging backends for consistency in panic and dropped-message handling.

