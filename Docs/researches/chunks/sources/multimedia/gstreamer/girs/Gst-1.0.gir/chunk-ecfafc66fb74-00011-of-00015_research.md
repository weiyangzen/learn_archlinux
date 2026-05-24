## `sources/multimedia/gstreamer/girs/Gst-1.0.gir` (CHUNK `chunk-ecfafc66fb74-00011-of-00015`)

- **Purpose:** This chunk is GIR introspection metadata for core GStreamer types/APIs around sample containers, seeking/segment math, stream descriptors, task pools, element state machines, and generic key/value structures (`GstStructure`). It is primarily a binding contract (C ABI + ownership + version/deprecation metadata), not implementation logic.

- **Important symbols/configuration:**
  - `GstSample` lifecycle and mutability APIs (`new`, `get_*`, `set_*`, `is_writable`, `make_writable`) with explicit transfer rules.
  - Seek/segment model: `GstSeekFlags`, `GstSeekType`, `GstSegment`, `GstSegmentFlags`, and conversion helpers (`to_running_time`, `to_stream_time`, `position_from_*`, `do_seek`, `clip`).
  - State machine enums: `GstState`, `GstStateChange`, `GstStateChangeReturn` plus `get_name` helpers.
  - Stream model: `GstStream`, `GstStreamCollection`, `GstStreamType`, `GstStreamFlags`, `GstStreamStatusType`, `GstStreamError`.
  - Static descriptors: `GstStaticCaps`, `GstStaticPadTemplate`.
  - `GstSharedTaskPool` (v1.20+) max thread controls.
  - `GstStructure` constructors/getters/setters, serialization notes, and migration from quark-based APIs to `IdStr` APIs (many deprecations at 1.26).

- **Dependencies shown in this chunk:** Heavy coupling to GLib/GObject (`GType`, `GQuark`, `GValue`, `ParamSpec`, `va_list`) and GStreamer core objects (`GstBuffer`, `GstCaps`, `GstTagList`, `GstTaskPool`, `GstEvent`, `GstMessage`). Version tags (`since 1.6/1.10/1.18/1.20/1.26/1.28`) are important for consumers.

- **Integration role:** These declarations drive language bindings and API generation, and codify runtime contracts used by demuxers/decoders/sinks/sources/apps for seek behavior, clock sync, stream selection, and metadata transport.

- **Risks / footguns:**
  - Ownership/mutability mistakes are easy (`transfer-ownership`, “valid while parent valid”, `make_writable` may unref/replace input).
  - Flag aliases share values (`TRICKMODE`/`SKIP`) and some are deprecated, which can confuse downstream logic.
  - Seek constraints are strict (e.g., instant rate change compatibility limits); wrong combinations can yield non-portable behavior.
  - `GstStructure` serialization has backward-compat edge cases for nested caps/structures; strict vs backward-compatible serialization flags matter.
  - Partial-chunk truncation: starts mid-doc and ends mid-signature (`gst_structure_id_str_set_value`), so this is not a complete API slice.

- **Study notes (next-pass focus):**
  - Trace how `GstSegment` fields (`base`, `offset`, `time`, `position`, `applied_rate`) are updated in real element code paths.
  - Build a quick compatibility map of deprecated quark APIs vs `IdStr` replacements for 1.26+ migration.
  - Validate which bindings expose non-introspectable varargs APIs vs only typed helpers.
