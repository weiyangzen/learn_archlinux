# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/shout2/meson.build

Source group: `group-024955-486598766cd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/shout2/gstshout2.c`

**Purpose**
Implements `shout2send`, a `GstBaseSink` element that streams encoded media buffers to Icecast/Shoutcast via `libshout` (non-blocking send, reconnect-on-first-render model, metadata/tag propagation for MP3).

**Important symbols and configuration**
- Type/registration:
  - `G_DEFINE_TYPE_WITH_CODE(..., GST_TYPE_BASE_SINK, G_IMPLEMENT_INTERFACE(GST_TYPE_TAG_SETTER, NULL))`
  - `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE(shout2send, ...)`
- Sink caps (`SHOUT2SEND_CAPS`): `application/ogg`, `audio/ogg`, `video/ogg`, MPEG audio layer 1-3, `audio/webm`, `video/webm`.
- Runtime properties (GObject):
  - Connection/auth: `ip`, `port`, `username`, `password`, `protocol`, `mount`, `timeout`
  - Stream metadata: `public`, `streamname`, `description`, `genre`, `url`
  - Behavior: `send-title-info` (since 1.22), `user-agent` (supports `{VERSION}` substitution, noted since 1.24 behavior)
- Signal:
  - `connection-problem` (comment says FIXME remove in 2.0), emitted on connect/send timeout/failure.
- Core lifecycle:
  - `start`: allocates/configures `shout_t` (protocol/host/auth/meta/mount/agent)
  - `render`: lazy-connects (`gst_shout2send_connect`), pacing via `shout_delay`, sends buffers via `shout_send`
  - `stop`: closes/frees connection state
- Caps-to-libshout mapping:
  - `gst_shout2send_setcaps` maps mime type to `SHOUT_FORMAT_*` and `SHOUT_USAGE_*`.
- Metadata handling:
  - `set_shout_metadata` builds `"artist - title"` fallback strings.
  - `GST_EVENT_TAG` path updates server song metadata only for MP3 (`SHOUT_FORMAT_MP3`).

**Dependencies**
- GStreamer core/base APIs (`GstBaseSink`, events, tags, caps, buffers, polling/timing).
- `libshout` API (`shout_*`, `shout_metadata_*`, error codes).
- GLib/GObject (`GParamSpec`, `GString`, enums, memory management, i18n glue).

**Integration role**
Provides the network egress sink for pipelines that already produce supported muxed/encoded formats; plugs into plugin registration (`shout2` plugin) and uses standard Gst element properties/events for app control and observability.

**Risks / edge cases**
- Credentials default to insecure placeholders (`hackme`, localhost) if not overridden.
- No automatic reconnect loop after hard send failures; returns `GST_FLOW_ERROR`.
- Metadata updates intentionally limited for MP3 path; users may expect broader behavior.
- `connection-problem` is legacy/deprecation-marked in comments, potentially unstable API surface long-term.
- Timeout/stall detection depends on queue/send-rate heuristics; may false-positive on pathological network/server behavior.

**Study notes**
- The delayed connect in `render` is intentional: format is unknown at `start`, and it avoids blocking the app thread early.
- Version-compat path exists around metadata UTF-8 setter (`shout_set_metadata_utf8` fallback macro).
- `user-agent` token replacement (`{VERSION}`) is a small but important runtime detail for server-side diagnostics.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/shout2/gstshout2.h`

**Purpose**
Declares the `GstShout2send` final type, protocol enum, and per-instance state backing the sink implementation.

**Important symbols/configuration**
- `GstShout2SendProtocol` enum:
  - `XAUDIOCAST`, `ICY`, `HTTP`
- Type declaration:
  - `G_DECLARE_FINAL_TYPE (GstShout2send, ..., GstBaseSink)`
- Instance fields include:
  - Connection/session: `shout_t *conn`, `connected`, `protocol`, `timeout`, `format`, `usage`
  - Send/stall monitoring: `prev_queuelen`, `data_sent`, timestamps, `stalled`
  - Config strings: host/auth/mount/meta/user-agent
  - Tag-related state: `GstTagList *tags`, `songmetadata`, `songartist`, `songtitle`
  - Async wait helper: `GstPoll *timer`
- Export macro:
  - `GST_ELEMENT_REGISTER_DECLARE(shout2send)`

**Dependencies**
- GStreamer headers (`gst.h`, `gstbasesink.h`)
- `libshout` headers (`shout/shout.h`)
- GLib type system via GObject macros.

**Integration role**
Defines ABI-visible structure/layout used by `gstshout2.c`; provides compile-time contract for the plugin unit and GStreamer type registration/export.

**Risks / edge cases**
- Struct contains many mutable pointers/state fields; lifecycle correctness depends on strict init/finalize/stop discipline in `.c`.
- Any future field/order ABI changes must respect plugin binary compatibility expectations.

**Study notes**
- Clear separation between configuration fields and transient runtime/send telemetry fields helps trace behavior in debugging.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/shout2/meson.build`

**Purpose**
Build-system definition for optional `shout2` plugin compilation, docs source listing, and feature gating by `libshout` availability/version.

**Important symbols/configuration**
- Sources/headers:
  - `shout2_sources = ['gstshout2.c']`
  - `shout2_headers = ['gstshout2.h']`
- Documentation source aggregation into `plugin_sources['shout2']`.
- Dependency gate:
  - `dependency('shout', version: '>= 2.4.3', required: get_option('shout2'))`
- Conditional compile flag:
  - Adds `-DHAVE_SHOUT_2_4_6_OR_NEWER` when dependency version is `>= 2.4.6`.
- Library target:
  - `library('gstshout2', ..., dependencies: [gstbase_dep, shout2_dep], install: true, install_dir: plugins_install_dir)`

**Dependencies**
- Meson build framework.
- GStreamer build variables (`gst_plugins_good_args`, `gstbase_dep`, include dirs, plugin install dir).
- External `libshout` pkg-config dependency.

**Integration role**
Controls whether this sink plugin exists in a build, and toggles source-level compatibility paths for differing `libshout` APIs.

**Risks / edge cases**
- If `shout2` option is enabled but `libshout` missing/too old, feature is unavailable or build behavior depends on Meson option strictness.
- Macro-gated behavior means runtime metadata API path differs by linked libshout version.

**Study notes**
- Version threshold split (`2.4.3` minimum, `2.4.6` feature macro) directly mirrors compatibility branches in `gstshout2.c`.

