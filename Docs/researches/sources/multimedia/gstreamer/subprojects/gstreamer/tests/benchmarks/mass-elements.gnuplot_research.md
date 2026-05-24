# Research: sources/multimedia/gstreamer/subprojects/gstreamer/tests/benchmarks/mass-elements.gnuplot

Source group: `group-025284-21f9bddc299a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `caps.c`
- **Purpose:** Micro-benchmark for `GstCaps` copy/unref cost (creation/destruction throughput).
- **Important symbols/config:** `NUM_CAPS=10000`; `AUDIO_FORMATS_ALL`; `GST_AUDIO_INT_PAD_TEMPLATE_CAPS`; timing via `gst_util_get_timestamp()`.
- **Dependencies:** GStreamer core (`gst/gst.h`), GLib alloc helpers (`g_new`, `g_free`).
- **Integration role:** Standalone benchmark binary used to track caps object overhead in core type system.
- **Risks:** Uses synthetic single template and copy path only; does not cover parsing/mutation/merge negotiation workloads.
- **Study notes:** Good baseline for allocator/refcount regressions; pair with `capsnego.c` for negotiation-path performance.

### `capsnego.c`
- **Purpose:** Benchmark caps negotiation/state-change cost on recursively built audio/video pipeline trees.
- **Important symbols/config:** CLI options `--children/-c`, `--depth/-d`, `--flavour/-f`, `--loops/-l`; factory tables (`factories`, `sink_pads`); recursive builders `create_node()` / `create_nodes()`.
- **Dependencies:** GStreamer elements (`audiotestsrc`, `adder`, `volume`, `audioconvert`, video equivalents, `fakesink`, `identity`), GLib option parsing.
- **Integration role:** Stresses READY↔PAUSED transitions and negotiation complexity as graph fanout/depth grows.
- **Risks:** Uses `GST_PAD_LINK_CHECK_NOTHING` (faster but less validation realism); element availability depends on installed plugins; no teardown-on-partial-build cleanup before `goto Error`.
- **Study notes:** Compare audio vs video flavor to isolate plugin-specific negotiation cost; element count printed via `GST_BIN_NUMCHILDREN`.

### `complexity.c`
- **Purpose:** Builds branching pipelines of configurable “complexity order” and measures lifecycle phases (build, PLAYING, run, NULL, unref).
- **Important symbols/config:** `BUFFER_COUNT=1000`; CLI args `COMPLEXITY_ORDER N_ELEMENTS`; level-growth logic with `max_this_level *= complexity_order`.
- **Dependencies:** GStreamer core elements `pipeline`, `fakesrc`, `tee`, `fakesink`; GLib `GSList`.
- **Integration role:** Core scalability benchmark for graph size/topology impact on setup and execution.
- **Risks:** Uses `atoi` without robust validation; assumes linking always valid for generated structure; bus object from `gst_element_get_bus()` is not explicitly unreffed after poll (possible small leak in benchmark process).
- **Study notes:** The pivot condition `i + max_this_level < n_elements` determines where tree stops branching and starts sinking.

### `complexity.gnuplot`
- **Purpose:** Plot script for `complexity.data`.
- **Important symbols/config:** Log-scale X (`set logscale x`), fixed title for 1024 elements, columns mapped to create/state/run/destroy.
- **Dependencies:** GNUplot + generated `complexity.data`.
- **Integration role:** Visualization companion for `complexity.c` + `complexity.scm`.
- **Risks:** Title hardcodes “1024 Elements” even if data differs.
- **Study notes:** Useful for spotting non-linear state-change or destruction scaling.

### `complexity.scm`
- **Purpose:** Guile harness to run `./complexity` over powers-of-two branch factors and emit `complexity.data`.
- **Important symbols/config:** `*phases* '(create set run destroy)`; `run-tests` doubles `x` each iteration; `parse-time` converts colon-delimited time text to scalar.
- **Dependencies:** Guile/SRFI modules (`srfi-13`, `srfi-1`, `ice-9 popen`, `ice-9 rdelim`); local `./complexity` binary.
- **Integration role:** Automation layer between benchmark binary and plotting.
- **Risks:** Time parsing assumes benchmark output starts with numeric time token and colon format; fragile if output format changes.
- **Study notes:** Writes header `#complexity creation state-change run destroy` for direct GNUplot ingestion.

### `controller.c`
- **Purpose:** Benchmark control-source interpolation performance (insert/read of many timed control points).
- **Important symbols/config:** `NUM_CP=15000`, `BLOCK_SIZE=64`; control binding on `audiotestsrc` property `"freq"`; interpolation mode `GST_INTERPOLATION_MODE_LINEAR`.
- **Dependencies:** GStreamer core + controller API (`gstinterpolationcontrolsource`, `gstdirectcontrolbinding`), `audiotestsrc`, `fakesink`.
- **Integration role:** Measures automation/timeline performance relevant to DAW-like workloads.
- **Risks:** Heavy random insertion/read synthetic pattern may not mirror real project distributions; state-change check is coarse (`if (gst_element_set_state(...))`).
- **Study notes:** Separates three costs clearly: linear insert, random insert, and bulk value-array fetch.

### `gstbufferstress.c`
- **Purpose:** Multi-threaded stress test for `gst_buffer_new()` / unref churn.
- **Important symbols/config:** `MAX_THREADS=1000`; global `nbbuffers`; mutex barrier to synchronize thread start.
- **Dependencies:** GStreamer buffer type, GLib threads/mutex/atomics compatibility header.
- **Integration role:** Contention and allocator/regression stress for buffer object lifecycle.
- **Risks:** `nbbuffers` populated via `atoi` into `guint64` (range/validation weak); per-thread prints can perturb timings.
- **Study notes:** Reports both per-thread total/average and global aggregate average.

### `gstclockstress.c`
- **Purpose:** Multi-thread stress of `gst_clock_get_time()` on system clock.
- **Important symbols/config:** `MAX_THREADS=100`; global `running` flag (5s run), atomic increment counter `count`.
- **Dependencies:** GStreamer system clock, GLib threading/atomics.
- **Integration role:** Measures lock/contention and call throughput on central clock path.
- **Risks:** `running` is plain `gboolean` shared across threads (data-race semantics); `count` is `gint` and can overflow (warn-only).
- **Study notes:** Best used comparatively (before/after changes), not as absolute throughput metric.

### `gstpollstress.c`
- **Purpose:** Stress `GstPoll` operations with concurrent wait and randomized fd control/remove/add activity.
- **Important symbols/config:** global `GstPoll *set`, `GList *fds`, `fdlock`; `mess_some_more()` random op switch; thread `id==0` does `gst_poll_wait`.
- **Dependencies:** GStreamer poll abstraction, GLib threads/timer/list.
- **Integration role:** Concurrency torture test for poll-set mutation/query behavior.
- **Risks:** Infinite loop with no shutdown path; `g_thread_join` is effectively unreachable; random behavior hurts reproducibility.
- **Study notes:** Intentionally chaotic; better for detecting crashes/deadlocks than stable benchmarking.

### `gstpoolstress.c`
- **Purpose:** Compare fresh buffer allocation vs `GstBufferPool` acquisition speed.
- **Important symbols/config:** `BUFFER_SIZE=1400`; CLI `<nbuffers>`; pool config via `gst_buffer_pool_config_set_params`.
- **Dependencies:** GStreamer buffer pool API.
- **Integration role:** Quantifies pooling benefit and potential regressions in allocator/pool internals.
- **Risks:** Ignores return status from `gst_buffer_pool_acquire_buffer`; single-thread, fixed-size scenario only.
- **Study notes:** Prints computed speedup `dur1/dur2`, convenient for CI trend checks.

### `init.c`
- **Purpose:** Minimal benchmark target for GStreamer initialization cost.
- **Important symbols/config:** `gst_init(&argc, &argv)` only.
- **Dependencies:** GStreamer core.
- **Integration role:** Baseline startup overhead reference for all other benchmarks.
- **Risks:** Extremely narrow signal; includes process startup noise unless externally controlled.
- **Study notes:** Useful as a floor when separating init overhead from pipeline work.

### `mass-elements.c`
- **Purpose:** Benchmark long linear pipelines (`src ! N*identity ! sink`) across creation/state/run/destroy phases.
- **Important symbols/config:** defaults `IDENTITY_COUNT=1000`, `BUFFER_COUNT=1000`; optional CLI overrides for counts and source/sink factory names.
- **Dependencies:** GStreamer core + element factories (`identity`, default `fakesrc`/`fakesink`).
- **Integration role:** Measures scaling of large linear element chains and scheduling overhead.
- **Risks:** Uses blocking wait and synthetic elements; real codec/filter behavior not represented.
- **Study notes:** Supports alternative src/sink plugins to compare element-specific scheduling effects.

### `mass-elements.gnuplot`
- **Purpose:** Plot script for `mass_elements.data`.
- **Important symbols/config:** X-axis identities count; curves for create/state/run/destroy.
- **Dependencies:** GNUplot + generated data file.
- **Integration role:** Visualization output of `mass-elements.scm` batch runs.
- **Risks:** Assumes fixed 4-phase data column layout.
- **Study notes:** Good for spotting the knee where state changes dominate over processing.

### `mass-elements.scm`
- **Purpose:** Guile harness to sweep identity counts and generate `mass_elements.data`.
- **Important symbols/config:** `run-test` shells `./mass-elements`; filters banner lines starting with `*`; asserts exactly 4 timing lines.
- **Dependencies:** Guile modules (`srfi-13`, `srfi-1`, `ice-9 popen`), local benchmark binary.
- **Integration role:** Automation and data shaping for plotting.
- **Risks:** Parsing is tightly coupled to current output format and banner prefix conventions.
- **Study notes:** Simpler fixed-step sweep (`start stop step`) than `complexity.scm`’s exponential sweep.

### `meson.build`
- **Purpose:** Declares benchmark executables for Meson build.
- **Important symbols/config:** `benchmarks` list; `executable()` loop with `gst_c_args` and deps `[gst_dep, gst_controller_dep, gmodule_dep]`.
- **Dependencies:** Meson, GStreamer/core/controller deps, gmodule.
- **Integration role:** Build-system entrypoint that makes benchmark binaries available in test/benchmark builds.
- **Risks:** Uniform dependency set may over-link some binaries; `tracerserialize.c` exists but is not listed, so it won’t be built by this file.
- **Study notes:** Benchmark addition/removal is centralized in the `benchmarks` array.

### `tracerserialize.c`
- **Purpose:** Compare serialization/logging overhead across `GstStructure`, preformatted GST debug template, and `GVariant`.
- **Important symbols/config:** `NUM_LOOPS=100000`; helper functions `log_gst_structure`, `log_gst_structure_tmpl`, `log_g_variant`.
- **Dependencies:** GStreamer debug subsystem, GLib varargs + `GVariant`.
- **Integration role:** Micro-benchmark for tracer/log formatting strategy choices.
- **Risks:** Uses private `_gst_debug_min` in fast-path check (internal API coupling); results highly dependent on `GST_DEBUG` runtime configuration; header comment text appears corrupted (`FITcreating %d capsNESS`).
- **Study notes:** Distinguishes object construction+stringify vs direct template logging, which is useful for tracer design decisions.

### `tracing.sh`
- **Purpose:** Shell harness to benchmark tracer overhead using `gst-launch-1.0 playbin` playback runs.
- **Important symbols/config:** Usage `$0 <tracer(s)> [<file>]`; toggles `GST_DEBUG` / `GST_TRACERS`; captures to temp log.
- **Dependencies:** `/usr/bin/gst-launch-1.0`, shell utils (`grep`, `sed`, `mktemp`, `ls`, `head`), local media under `$HOME/Music` if file not passed.
- **Integration role:** Practical end-to-end tracer overhead check outside synthetic C loops.
- **Risks:** Declared `#!/bin/sh` but uses `function test()` (non-POSIX on some `/bin/sh`); filename handling is unsafe for spaces; auto file selection is brittle.
- **Study notes:** Produces three comparative modes: traced+log, traced without GST_DEBUG logging, and baseline reference.

