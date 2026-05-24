# Research: sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstidstr-private.h

Source group: `group-025235-1e21b0c26db4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstevent.c`

- **Purpose**: Core implementation of `GstEvent` lifecycle and the typed event factory/parse API used across pipeline control flow (flush, seek, caps, segment, QoS, stream metadata, etc.).
- **Important symbols/config**:
  - `GstEventImpl` extends public `GstEvent` with `GstStructure *structure` and `running_time_offset`.
  - `event_quarks[]` maps `GstEventType` ↔ canonical names/quarks; initialized in `_priv_gst_event_initialize()`.
  - `gst_event_type_to_sticky_ordering()` contains a compatibility override for `GST_EVENT_INSTANT_RATE_CHANGE` ordering (`FIXME 2.0`).
  - Core memory/COW hooks: `_gst_event_copy`, `_gst_event_free`, `gst_event_make_writable`, `gst_event_is_writable`.
- **Dependencies**: GLib (`GType`, `GQuark`, `GValue`), GStreamer miniobject/refcounting, `GstStructure`, `GstSegment`, `GstTagList`, `GstStream*`, `GstToc`, `GstBuffer`, `GstMessage`.
- **Integration role**:
  - Encodes control-plane semantics parallel to buffers.
  - Standardizes event payload schemas via `GstStructure` keys (e.g., `"segment"`, `"caps"`, `"group-id"`, `"trickmode-interval"`).
  - Supports sticky/sticky-multi behavior via event type + structure naming conventions.
- **Risks / sharp edges**:
  - Many parsers assume required fields exist; malformed custom structures can cause NULL deref/assert paths.
  - Writable checks are required before mutators (`set_seqnum`, `set_group_id`, `set_gap_flags`, etc.).
  - Ownership conventions vary (some APIs transfer full, some borrow; `gst_event_new_sink_message()` has FIXME about ownership consistency).
  - Running-time offset adjustments in QoS parsing can subtly affect timestamp math.
- **Study notes**:
  - Read in pairs: `gst_event_new_*` with matching `gst_event_parse_*`.
  - Track which events are upstream/downstream/serialized/sticky from enum flags (defined in header).
  - Sticky-multi behavior often depends on structure name uniqueness (e.g., TOC/protection/sink-message).

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstevent.h`

- **Purpose**: Public `GstEvent` API contract: event type system, flags, struct layout, helpers/macros, and constructors/parsers.
- **Important symbols/config**:
  - `GstEventTypeFlags` and `GST_EVENT_MAKE_TYPE(num, flags)` bit-packing (`GST_EVENT_NUM_SHIFT=8`).
  - `GstEventType` enum defines transport semantics in values themselves.
  - `GstEvent` struct fields: `type`, legacy `timestamp` (`FIXME 2.0`), `seqnum`.
  - Inline-vs-exported API controlled by `GST_DISABLE_MINIOBJECT_INLINE_FUNCTIONS`.
  - Event utility macros: `GST_EVENT_IS_UPSTREAM/DOWNSTREAM/SERIALIZED/STICKY`.
- **Dependencies**: Pulls most core media types (`gststructure`, `gstsegment`, `gststreams`, `gsttoc`, `gstmessage`, etc.) because event APIs carry these.
- **Integration role**:
  - Single entry point plugins/apps use for constructing and decoding control events.
  - Encodes ABI-visible behavior for negotiation, seeking, stream identity, and rate control.
- **Risks / sharp edges**:
  - Enum ordering/numbers must stay in sync with `gstevent.c` quark table comment.
  - Custom event creators must pick non-conflicting numbers and correct direction/serialization flags.
  - Deprecated API (`gst_event_has_name_id`) still present; avoid in new code.
- **Study notes**:
  - Use this file to infer event routing semantics quickly without opening implementation.
  - Pay attention to `Since:` markers to avoid using newer APIs on older targets.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstformat.c`

- **Purpose**: Runtime registry for `GstFormat` values (standard + dynamically registered custom formats).
- **Important symbols/config**:
  - Global registry state: `_gst_formats` list, `_nick_to_format`, `_format_to_nick`, `_n_values`.
  - Standard formats seeded in `_priv_gst_format_initialize()` from `standard_definitions[]`.
  - Thread safety via global `GMutex mutex`.
- **Dependencies**: GLib collections (`GList`, `GHashTable`, `GMutex`), GType enum registration, GStreamer iterator API.
- **Integration role**:
  - Lets elements agree on units for seeking/query/conversion beyond built-ins.
  - Bridges string nicknames ↔ numeric IDs ↔ quarks for fast lookups.
- **Risks / sharp edges**:
  - Global mutable registry implies process-wide namespace collisions on nick strings.
  - Lifetime of dynamically registered definitions persists; no unregister path.
  - Format IDs are monotonically assigned; assumptions about stable IDs across runs are unsafe for custom formats.
- **Study notes**:
  - `gst_format_register()` first resolves by nick to keep idempotent registration.
  - `gst_format_iterate_definitions()` exposes raw pointers (`G_TYPE_POINTER`), so caller treats entries as read-only.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstformat.h`

- **Purpose**: Public definition of `GstFormat`, percent scaling constants, format metadata struct, and registry/query functions.
- **Important symbols/config**:
  - Built-ins: `UNDEFINED`, `DEFAULT`, `BYTES`, `TIME`, `BUFFERS`, `PERCENT`.
  - `GST_FORMAT_PERCENT_MAX` and `GST_FORMAT_PERCENT_SCALE`.
  - `GstFormatDefinition { value, nick, description, quark }`.
- **Dependencies**: GLib and GStreamer iterator headers.
- **Integration role**:
  - Shared unit vocabulary used by events/queries (notably seek and segment APIs).
  - Public API for extensions to define domain-specific units.
- **Risks / sharp edges**:
  - Header comment requires enum/table sync with `gstformat.c`; drift breaks assumptions.
  - `DEFAULT` is media-type dependent and not universally meaningful across elements.
- **Study notes**:
  - Prefer `GST_FORMAT_TIME` unless plugin-specific reasons justify other formats.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstghostpad.c`

- **Purpose**: Implements proxying pads (`GstProxyPad`) and bin-facing virtual pads (`GstGhostPad`) to expose internal element pads externally.
- **Important symbols/config**:
  - Internal linkage macros: `GST_PROXY_PAD_INTERNAL`, `GST_PROXY_PAD_TARGET`.
  - Default forwarding functions: `gst_proxy_pad_chain_default`, `..._chain_list_default`, `..._getrange_default`, internal-links iterator.
  - Activation propagation logic split for push/pull and src/sink directions (`gst_ghost_pad_*activate*_default`).
  - Construction sets up paired pads of opposite direction and parents internal pad under ghost pad.
- **Dependencies**: `GstPad` activation/link APIs, object locking/refcounting, pad templates/types.
- **Integration role**:
  - Core mechanism enabling `GstBin` encapsulation while preserving normal pad linking semantics.
  - Controls how scheduling mode activation propagates through bin boundaries.
- **Risks / sharp edges**:
  - Target switching (`gst_ghost_pad_set_target`) unlinks/relinks without compatibility checks (`GST_PAD_LINK_CHECK_NOTHING`), so caller must ensure correctness.
  - Disposal path handles unlinking specially to avoid inconsistent callback paths; custom subclassing must preserve lifecycle assumptions.
  - Pull-mode activation behavior differs by direction; easy source of subtle deadlocks/failures if overridden incorrectly.
- **Study notes**:
  - Mentally model ghost pad as a two-pad proxy pair with direction inversion at the internal pad.
  - Review activation paths first when debugging bin-level scheduling problems.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstghostpad.h`

- **Purpose**: Public API/types for `GstProxyPad` and `GstGhostPad`.
- **Important symbols/config**:
  - Type macros and structs for both classes.
  - Constructors: with/without target, with/without template.
  - Target management: `gst_ghost_pad_get_target`, `gst_ghost_pad_set_target`.
  - Exposed default activation helpers for reuse/override.
- **Dependencies**: `gstpad.h` and GObject type system.
- **Integration role**:
  - ABI boundary for plugin/bin authors exposing child pads through container elements.
- **Risks / sharp edges**:
  - `gst_ghost_pad_new()` requires unlinked target pad.
  - Deprecated `gst_ghost_pad_construct()` still declared for compatibility.
- **Study notes**:
  - Use template-based constructors when caps/presence metadata should mirror a known pad template.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstidstr-private.h`

- **Purpose**: Private inline implementation of `GstIdStr` storage and operations with small-string optimization.
- **Important symbols/config**:
  - `GstIdStrPrivate` 16-byte tagged union:
    - `t=0`: inline short string (<=15 chars + NUL),
    - `t=1`: heap string (owned),
    - `t=2`: static pointer string (borrowed for process lifetime).
  - Inline ops cover init/set/set_static/clear/copy/move/compare/access.
  - Macro aliases enable direct inlining unless `GST_ID_STR_DISABLE_INLINES`.
- **Dependencies**: GLib allocation/utilities, pointer-size compile-time branches (32/64-bit only).
- **Integration role**:
  - Performance-focused primitive used by structures/field names to reduce heap churn.
- **Risks / sharp edges**:
  - `set_static_*` requires truly static/lifetime-long storage; misuse yields dangling pointers.
  - Tag/state corruption would break all operations; relies on strict layout assumptions.
  - Thread safety is per-instance/caller-managed; no internal locking.
- **Study notes**:
  - Equality fast path uses full-struct `memcmp`; correctness depends on deterministic zeroed padding and invariant maintenance.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstidstr.c`

- **Purpose**: Out-of-line exported implementations for `GstIdStr` API and boxed type registration.
- **Important symbols/config**:
  - `G_DEFINE_BOXED_TYPE (GstIdStr, gst_id_str, gst_id_str_copy, gst_id_str_free)`.
  - Compile-time `G_STATIC_ASSERT`s verify layout/alignment parity between public and private representations.
  - Functions mostly delegate to private inline helpers.
- **Dependencies**: `gstidstr.h`, private header, GLib boxed type system.
- **Integration role**:
  - Provides ABI-stable callable API when inlines are disabled and for introspection/bindings.
- **Risks / sharp edges**:
  - API docs mention behavior contracts (e.g., length excluding NUL, static string lifetime); misuse can cause memory bugs.
  - Relies on cross-compiler layout guarantees; special-case `_MSC_VER` around one assert.
- **Study notes**:
  - Good example of “public opaque-ish ABI + private packed storage” pattern in GStreamer core.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstidstr.h`

- **Purpose**: Public declaration of the compact `GstIdStr` type and its API.
- **Important symbols/config**:
  - `GstIdStr` fixed-size public struct with opaque pointer/padding.
  - `GST_ID_STR_INIT` initializer.
  - Full API for set/clear/copy/move/compare/access and boxed `GType`.
- **Dependencies**: `gstconfig.h`, `glib-object.h`.
- **Integration role**:
  - Exposes a lightweight string value type for core and plugins, tuned for short identifiers.
- **Risks / sharp edges**:
  - Public struct is not for direct field access; must use API to preserve invariants.
  - Pointer-size assumptions constrained to 32-bit/64-bit builds.
- **Study notes**:
  - Prefer `gst_id_str_set_static_str*()` only for literals/static data; otherwise use copying setters.

