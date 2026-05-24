# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/imagefreeze/gstimagefreeze.h

Source group: `group-024992-9a8776a311ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gst/imagefreeze/gstimagefreeze.c`

**Purpose**
- Implements the `imagefreeze` GStreamer element: consumes one image/video frame and emits a still-frame stream at negotiated framerate.
- Supports both non-live (seekable, segment-driven) and live (clock-paced) output modes.

**Important symbols / behavior**
- Type/registration: `G_DEFINE_TYPE(GstImageFreeze, ...)`, `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE`, `GST_PLUGIN_DEFINE`.
- Properties:
  - `num-buffers` (`PROP_NUM_BUFFERS`): total output buffers before EOS (`-1` unlimited).
  - `allow-replace`: if `TRUE`, newer incoming buffers replace stored frame.
  - `is-live`: toggles live clock-driven behavior and seekability.
- Pads/templates:
  - `sink` and `src` support `video/x-raw`, `video/x-bayer`, `image/jpeg`, `image/x-jxsc` (frame-aligned), `image/png`.
- Core flow:
  - `gst_image_freeze_sink_chain()` stores first/latest buffer, starts `src` task.
  - `gst_image_freeze_src_loop()` duplicates frame, timestamps via segment/framerate, pushes EOS/segment-done when complete.
- Negotiation/caps:
  - `gst_image_freeze_sink_setcaps()` negotiates framerate with downstream (fixates near `25/1`).
  - `gst_image_freeze_query_caps()` strips/flexibilizes framerate (`0/1..G_MAXINT/1`) for negotiation.
- Queries/events:
  - Handles `CONVERT`, `POSITION`, `DURATION`, `SEEKING`, `LATENCY`, `CAPS`.
  - Custom seek handling on src pad (`GST_EVENT_SEEK`) for non-live mode.
  - `send_event(EOS)` path uses `direct_eos` to terminate loop promptly.
- Concurrency/state:
  - Shared state protected by `GMutex lock`, `GCond blocked_cond`.
  - Clock wait (`clock_id`) used in live mode; unscheduled on flush/deactivate/EOS.
  - `gst_image_freeze_change_state()` coordinates blocking/no-preroll semantics for live mode.

**Dependencies**
- GStreamer core (`gst/gst.h` APIs: pads, tasks, events, queries, caps, segments, clock).
- GLib synchronization (`GMutex`, `GCond`).
- Internal header `gstimagefreeze.h`.

**Integration role**
- Acts as a plugin element in `gst-plugins-good` for turning still images into stream-like video.
- Bridges static image decoders and downstream video consumers that expect frame cadence, queries, and seek semantics.

**Risks / edge cases**
- Threading complexity: multiple async paths (`flush`, `seek`, `EOS`, task start/stop) rely on correct lock discipline.
- Caps/framerate negotiation can fail (`GST_FLOW_NOT_NEGOTIATED`) if downstream cannot accept fixated candidates.
- Behavior differs materially with `allow-replace` and `is-live`; pipeline semantics can surprise users.
- In live mode, late downstream consumption causes offset jumps (intentional frame skipping).

**Study notes**
- Read this file alongside GStreamer task/pad activation docs; this is a task-driven source element pattern.
- Focus on three state machines: segment progression, live clock scheduling, and flush/seek transitions.
- `seqnum` propagation is important for seek/EOS/segment-done coherence.

---

## `gst/imagefreeze/gstimagefreeze.h`

**Purpose**
- Declares `GstImageFreeze`/`GstImageFreezeClass`, GObject type macros, and plugin registration declaration.

**Important symbols / configuration**
- Type macros: `GST_TYPE_IMAGE_FREEZE`, cast/check helpers.
- `struct _GstImageFreeze` fields mirror runtime state:
  - Pads: `sinkpad`, `srcpad`.
  - Cached media state: `buffer`, `buffer_caps`, `current_caps`.
  - Timing/segment: `fps_n/fps_d`, `segment`, `offset`, `need_segment`, `seqnum`.
  - Control flags: `allow_replace`, `is_live`, `blocked`, `flushing`, `direct_eos`.
  - Synchronization: `lock`, `blocked_cond`, `clock_id`.
  - Output limits: `num_buffers`, `num_buffers_left`.

**Dependencies**
- `#include <gst/gst.h>` only; no extra external headers.

**Integration role**
- Private-state contract used by `gstimagefreeze.c`; not exposing public API beyond element type registration.

**Risks**
- Most fields are mutable/shared; correctness depends on strict lock usage in implementation.
- Header exposes internal layout, so structural changes require careful ABI consideration inside plugin build context.

**Study notes**
- Use as a map when tracing c-file logic: each boolean corresponds to specific event/state transitions.
- `direct_eos` is a dedicated control path distinct from normal upstream EOS handling.

---

## `gst/imagefreeze/meson.build`

**Purpose**
- Defines build and install rules for the `imagefreeze` plugin library.

**Important symbols / configuration**
- Source/header lists: `imagefreeze_sources`, `imagefreeze_headers`.
- Documentation aggregation: `doc_sources` added into `plugin_sources['imagefreeze']`.
- Feature option gate: `if get_option('imagefreeze').disabled() subdir_done()`.
- Library target:
  - `library('gstimagefreeze', imagefreeze_sources, ...)`
  - uses `gst_plugins_good_args`, includes `[configinc, libsinc]`, dependency `[gst_dep]`
  - installs to `plugins_install_dir`.
- Appends built target to `plugins`.

**Dependencies**
- Meson variables from parent project (`gst_dep`, `plugins_install_dir`, etc.).
- GStreamer plugin-good build infrastructure.

**Integration role**
- Hooks this element into gst-plugins-good plugin build graph and installation set.

**Risks**
- Misconfigured Meson options or missing parent vars can skip or break build silently at subdir level.
- Only `gstimagefreeze.c` is compiled; any future split files must be added explicitly.

**Study notes**
- Option gating is the main toggle for packaging.
- `plugin_sources` entry suggests source indexing for docs/introspection tooling in the broader project.

