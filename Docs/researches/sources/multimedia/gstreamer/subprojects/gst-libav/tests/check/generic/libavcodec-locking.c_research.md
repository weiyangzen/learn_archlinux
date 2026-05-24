# Research: sources/multimedia/gstreamer/subprojects/gst-libav/tests/check/generic/libavcodec-locking.c

Source group: `group-024213-254d94aa291f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-libav/tests/check/generic/libavcodec-locking.c`

**Purpose**
- Stress-style unit test for libav encoder/decoder locking behavior in a multi-branch GStreamer pipeline.
- Verifies that running many parallel `avenc_mpeg4 -> avdec_mpeg4` chains does not emit error/warning bus messages during a short PLAYING window.

**Important symbols / configuration**
- `NUM_SINKS` (`10`): number of tee branches.
- `setup_pipeline(const gchar *pipe_descr)`: builds pipeline via `gst_parse_launch`, asserts it is a pipeline.
- `run_pipeline(...)`: drives pipeline to `GST_STATE_PLAYING`, polls bus every `GST_SECOND/2`, accepts only allowed message types, tears down to `GST_STATE_NULL`.
- `test_libavcodec_locks`: dynamically builds pipeline string:
  - `videotestsrc ! ... ! tee name=t`
  - each branch: `t.src_%u ! queue ! avenc_mpeg4 ! avdec_mpeg4 ! fakesink sync=true`
- Suite timeout logic:
  - reads `CK_DEFAULT_TIMEOUT`, default `3`, then multiplies by `12`.
- Conditional registration:
  - skipped if `GST_DISABLE_PARSE` is set at build time.
  - runtime gate via `gst_registry_check_feature_version(..., "avenc_mpeg4", ...)`.

**Dependencies**
- GStreamer core/test APIs: `gst/check/gstcheck.h`, pipeline parsing, bus polling, registry checks.
- gst-libav elements: `avenc_mpeg4`, `avdec_mpeg4`.
- GLib helpers: `g_strdup_printf`, `g_strjoinv`, `g_getenv`, `atoi`.

**Integration role**
- Part of gst-libav generic check suite; acts as a regression test for thread/lock safety under fan-out concurrency.
- Uses feature probing so test is only added when encoder is available.

**Risks / limitations**
- Terminal condition is `GST_MESSAGE_UNKNOWN` (poll timeout), so test ends on bus quietness rather than EOS/completion.
- Very short observation window can miss rare races.
- Uses `g_critical` for unexpected messages; behavior depends on test logging/fatal settings.
- String-built pipeline is brittle to element name/caps changes.

**Study notes**
- Good example of “pipeline-as-string” stress construction and conditional test registration.
- To deepen coverage, add explicit EOS-driven completion and longer soak duration.
- Useful pattern: allowlist message mask + fail on error/warning for plugin smoke checks.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-libav/tests/check/generic/plugin-test.c`

**Purpose**
- Basic gst-libav plugin sanity checks:
  1. Plugin `libav` can be loaded.
  2. Registry update does not break factory availability for representative libav elements.

**Important symbols / configuration**
- `test_libav_plugin`:
  - `gst_plugin_load_by_name("libav")`
  - fails if `NULL`.
- `test_libav_update_reg`:
  - creates `avenc_mpeg2video`, `avdec_mpeg2video`, `avmux_dvd`
  - calls `gst_update_registry()`
  - recreates same factories and asserts non-`NULL` again.
- `plugin_test_suite` adds both tests under `Plugin/existence`.
- `GST_CHECK_MAIN(plugin_test)` provides test entrypoint.

**Dependencies**
- GStreamer check framework and plugin/factory APIs.
- gst-libav plugin and specific factories (`avenc_mpeg2video`, `avdec_mpeg2video`, `avmux_dvd`).

**Integration role**
- Fast smoke/regression layer in CI to catch plugin load failures or registry-refresh regressions.
- Complements deeper runtime tests by validating availability/lifecycle of key factories.

**Risks / limitations**
- Assumes selected codec/muxer factories are built; if upstream FFmpeg/libav config excludes them, test fails even if plugin is otherwise healthy.
- No behavioral encode/decode verification, only existence.
- No explicit guard/skipping path for missing optional factories.

**Study notes**
- Clear minimal pattern for plugin-health tests: load plugin, instantiate factories, refresh registry, instantiate again.
- Candidate hardening: switch to capability-based skip logic (feature checks) similar to `libavcodec-locking.c`.

