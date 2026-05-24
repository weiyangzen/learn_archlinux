# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/audiomixmatrix/test-audiomixmatrix.c

Source group: `group-024646-70855d84317e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/audiomixmatrix/meson.build`

**Purpose**
Builds a non-installed example executable `test-audiomixmatrix` from `test-audiomixmatrix.c` for local testing/demonstration.

**Important Symbols / Configuration**
- `executable('test-audiomixmatrix', ...)`: defines the target.
- `include_directories : [configinc]`: uses project config headers.
- `dependencies : gst_dep`: links against GStreamer dependency bundle.
- `c_args : gst_plugins_bad_args`: applies gst-plugins-bad compile flags.
- `install: false`: explicit test/example artifact, not shipped.

**Dependencies**
- Meson target depends on top-level variables: `configinc`, `gst_dep`, `gst_plugins_bad_args` (defined elsewhere in the parent build system).

**Integration Role**
- Part of `tests/examples`; validates or showcases `audiomixmatrix` behavior within gst-plugins-bad tree.
- Serves as runnable sample during development/CI builds where examples are enabled.

**Risks**
- Assumes parent Meson scope exports required vars correctly.
- No install target means downstream users won’t get this binary from `ninja install`.

**Study Notes**
- Good reference for minimal Meson wiring of a GStreamer C example.
- If adapting, check whether example targets are gated by options in parent Meson files.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/examples/audiomixmatrix/test-audiomixmatrix.c`

**Purpose**
Demonstrates constructing and running a GStreamer pipeline using `audiomixmatrix`, including manual matrix property setup and CAPS observation on sink/src pads.

**Important Symbols / Configuration**
- `message_cb`: bus handler; on `ERROR` logs details then falls through to EOS handling and quits loop.
- `_event_received`: pad probe callback; inspects downstream `GST_EVENT_CAPS`, prints fixed caps for source/sink pad.
- Pipeline elements:
  - `audiotestsrc -> capsfilter -> audiomixmatrix -> audioconvert -> autoaudiosink`
- Input caps on `capsfilter`:
  - `audio/x-raw, channels=4, channel-mask=(bitmask)0, format=S32LE`
- `audiomixmatrix` properties:
  - `in-channels=4`
  - `out-channels=2`
  - `channel-mask=3`
  - `matrix` set via nested `GValue` arrays to identity-like first-two-channel selection:
    - Row1: `[1,0,0,0]`
    - Row2: `[0,1,0,0]`
- Uses `gst_value_serialize(&v)` to print serialized matrix form.

**Dependencies**
- GStreamer core API (`gst/gst.h`) and GLib types/signals/main loop.
- Runtime plugins/elements required: `audiotestsrc`, `capsfilter`, `audiomixmatrix`, `audioconvert`, `autoaudiosink`.

**Integration Role**
- Example-level validation of `audiomixmatrix` property wiring, caps negotiation visibility, and live playback path.
- Useful for debugging matrix serialization/config and downstream caps transitions.

**Risks**
- No element creation/link success checks (`gst_element_factory_make`, `gst_element_link_many` return values ignored).
- Main loop exits only on EOS or ERROR; `audiotestsrc` is typically non-EOS, so run may continue indefinitely unless interrupted or sink behavior triggers EOS.
- `GMainLoop` object is not explicitly unreffed after run (minor cleanup gap).
- Hard-coded caps and matrix shape can fail if plugin behavior/caps expectations differ.

**Study Notes**
- Shows canonical `GValue` nested array construction for `GST_TYPE_ARRAY` matrix properties.
- Demonstrates pad probes for CAPS event introspection (`GST_PAD_PROBE_TYPE_EVENT_DOWNSTREAM`).
- The explicit error-to-EOS fallthrough pattern is intentional to terminate on both error and end-of-stream.

