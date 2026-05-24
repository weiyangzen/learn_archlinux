# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/qsv/qsvenc-dynamic-reconfigure.c

Source group: `group-024665-3339353ad008`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/qsv/meson.build`

**Purpose**
Builds a non-installed test/example binary for dynamic runtime reconfiguration of QSV encoders.

**Important symbols/configuration**
- `if host_system not in ['windows', 'linux'] subdir_done()`: hard-gates this example to OSes with expected QSV+decoder/sink support paths in the sample.
- `executable('qsvenc-dynamic-reconfigure', [...])`: compiles `qsvenc-dynamic-reconfigure.c` plus shared input helper `../key-handler.c`.
- `dependencies: [gst_dep, gstbase_dep, gstvideo_dep]`: requires GStreamer core/base/video APIs.
- `c_args : gst_plugins_bad_args`: inherits project-wide compile flags.
- `install: false`: test utility only, not shipped.

**Dependencies**
- Internal Meson vars: `configinc`, `gst_plugins_bad_args`, `gst_dep`, `gstbase_dep`, `gstvideo_dep`.
- Source-level dependency on `key-handler` helper.

**Integration role**
- Lives under `tests/examples/qsv`, so it is a manual/interactive validation tool, not library/runtime code.
- Ensures the example participates in build only where platform branches in C source are meaningful.

**Risks**
- Linux/Windows-only guard may hide portability regressions on other hosts.
- Build success depends on parent project defining all Meson dependency variables correctly.

**Study notes**
- Cross-check with sibling examples to see standard test/example build conventions in `gst-plugins-bad`.
- Verify whether CI actually compiles this target on both Windows and Linux.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/qsv/qsvenc-dynamic-reconfigure.c`

**Purpose**
Interactive GStreamer example that exercises live reconfiguration of Intel QSV encoder properties (bitrate, max bitrate, AVBR params, QP values, and input resolution) while pipeline is running.

**Important symbols/configuration**
- Enums:
  - `RcMode`: `CBR`, `VBR`, `AVBR`, `CQP`.
  - `Codec`: `AVC`, `HEVC`, `VP9`, `AV1`.
- Global tunables/state:
  - Geometry: `width`, `height`.
  - Rate control: `bitrate`, `max_bitrate`, `avbr_accuracy`, `convergence`.
  - QP: `qp_i`, `qp_p`, `qp_b`, `max_qp`.
- Concurrency:
  - `G_LOCK_DEFINE_STATIC(input_lock)` protects shared mutable config between key callback and pad probe thread activity.
- CLI options:
  - `--encoder` (default `qsvh264enc`)
  - `--rate-control` (default `cbr`)
  - `--b-frames`
- Pipeline pattern:
  - `videotestsrc -> capsfilter -> qsv*enc -> queue -> parser -> platform decoder -> queue -> sink`
  - Decoder/sink are OS-switched (`d3d11*` on Windows, `va*` + `glimagesink` on Linux).
- Runtime reconfigure paths:
  - Keyboard updates encoder properties via `g_object_set`.
  - `resolution_change_probe` updates `capsfilter` caps on-the-fly when width/height changed.

**Dependencies**
- GStreamer/GLib APIs: elements, bus watches, pad probes, caps rewrite, option parsing, main loop.
- Local helper: `../key-handler.h` (`set_key_handler`, `unset_key_handler`, key constants).
- Runtime plugins: QSV encoders (`qsvh264enc/qsvh265enc/qsvvp9enc/qsvav1enc`), parsers, decoders, sinks.

**Integration role**
- Acts as a focused manual regression/stress example for dynamic encoder property changes and resolution renegotiation.
- Validates interaction between QSV encoder controls and downstream parser/decoder paths across codecs.

**Risks**
- Likely bug: `'c'` key path says “Decrease AVBR Convergence” but uses `convergence++` (increments instead of decrements).
- Resource leak risk: `resolution_change_probe` gets `peer = gst_pad_get_peer(pad)` but does not unref `peer`.
- Probe behavior risk: sets `ret = GST_PAD_PROBE_HANDLED` before peer checks; if peer is null, buffer may be swallowed.
- Property compatibility risk: assumes encoder properties exist for selected codec/mode; mismatches would fail at runtime.
- Negotiation/perf risk: frequent caps changes and per-buffer probe handling can destabilize throughput.

**Study notes**
- Confirm intended AVBR convergence semantics against QSV encoder property docs and fix key handling if needed.
- Audit pad probe for correct ownership/unref and pass/drop semantics.
- Compare with other GStreamer dynamic-reconfigure samples for best-practice renegotiation patterns.
- Useful as a template for testing live property updates, but treat as example code, not production-grade pipeline control logic.

