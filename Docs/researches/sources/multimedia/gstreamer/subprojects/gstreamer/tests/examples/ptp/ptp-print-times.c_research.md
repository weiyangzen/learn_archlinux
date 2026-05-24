# Research: sources/multimedia/gstreamer/subprojects/gstreamer/tests/examples/ptp/ptp-print-times.c

Source group: `group-025306-6320d2228139`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/tests/examples/ptp/meson.build`

**Purpose**
Builds a small non-installed test/example executable `ptp-print-times` from `ptp-print-times.c`.

**Important symbols/configuration**
- `executable('ptp-print-times', 'ptp-print-times.c', ...)`
- `install: false`: this is for in-tree testing/examples, not system install.
- `dependencies`: `gst_dep`, `gst_net_dep`, `gmodule_dep`, `mathlib`
- `c_args: gst_c_args`: inherits project-wide GStreamer C compiler flags.

**Dependencies**
- Core GStreamer and GStreamer Net libraries are required for PTP APIs and clock usage.
- `gmodule_dep` and `mathlib` are linked from project conventions (even if math use is minimal in this file set).

**Integration role**
- Lives under `tests/examples/ptp`, so it is a developer validation/sample tool for PTP synchronization behavior, not a production component.

**Risks**
- If `gst_net_dep` or helper runtime setup is missing, binary builds but runtime PTP init may fail (see C file comments).
- Since it is not installed, downstream users won’t get this tool unless building from source tree.

**Study notes**
- Check parent Meson files for how `gst_c_args`, `gst_dep`, and helper env vars are defined.
- Useful entry point for understanding GStreamer PTP client clock usage.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/tests/examples/ptp/ptp-print-times.c`

**Purpose**
Creates a GStreamer PTP client clock, waits for synchronization, then continuously prints local time vs PTP time and their difference; optionally prints PTP statistics.

**Important symbols/configuration**
- Globals:
  - `static gint domain = 0;` (PTP domain selection)
  - `static gboolean stats = FALSE;` (enable stats output)
- CLI options via `GOptionEntry opt_entries[]`:
  - `--domain` / `-d` for PTP domain
  - `--stats` / `-s` to enable statistics callback
- `stats_cb(...)`: filters by selected domain and prints `GstStructure` stats as string.
- Main flow:
  1. Parse options + `gst_init_get_option_group()`
  2. `gst_ptp_init(GST_PTP_CLOCK_ID_NONE, NULL)`
  3. Optional `gst_ptp_statistics_callback_add(...)`
  4. `clock = gst_ptp_clock_new("test-clock", domain)`
  5. `gst_clock_wait_for_sync(..., GST_CLOCK_TIME_NONE)` (block until sync)
  6. Infinite loop printing local (`g_get_real_time()*1000`) vs remote (`gst_clock_get_time`) and diff every 100ms.

**Dependencies**
- GLib: option parsing, printing, sleep, memory/error utilities.
- GStreamer core + net (`gst/gst.h`, `gst/net/net.h`) for PTP clock and stats APIs.
- Runtime environment requires working PTP helper setup (comment notes `GST_PTP_HELPER` and required privileges/capabilities when run from build tree).

**Integration role**
- Diagnostic/example tool to validate PTP synchronization and observe drift/offset behavior.
- Demonstrates minimal API sequence for PTP init, clock creation, sync wait, and statistics hooks.

**Risks**
- Uses `g_error(...)` on failures; process aborts rather than graceful exit.
- `gst_clock_wait_for_sync` with `GST_CLOCK_TIME_NONE` can block indefinitely if sync never occurs.
- Infinite loop has no termination handling/signals.
- Accuracy interpretation depends on system clock stability and proper PTP daemon/helper permissions.
- Local time source is wall-clock (`g_get_real_time`), so system time adjustments may affect observed diff.

**Study notes**
- Compare with other PTP examples/tests for teardown patterns and signal handling.
- Trace how `gst_ptp_statistics_callback_add` data fields are structured to interpret stats output meaningfully.
- Verify helper privilege model (`gst-ptp-helper`) when reproducing behavior outside packaged installs.

