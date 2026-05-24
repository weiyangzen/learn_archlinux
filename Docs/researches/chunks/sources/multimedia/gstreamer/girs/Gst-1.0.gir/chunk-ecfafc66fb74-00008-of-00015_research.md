## CHUNK Notes — `sources/multimedia/gstreamer/girs/Gst-1.0.gir` (`chunk-ecfafc66fb74-00008-of-00015`)

### Purpose
This chunk documents core GStreamer introspection metadata for:
- `GstMiniObject` lifecycle/metadata APIs.
- `GstObject` base class (naming, parenting, locking, controlled properties).
- `GstPad` API surface (linking, activation, streaming, events, queries, probes).
- Many C macros/constants exposed in GIR (mostly non-introspectable utility/access macros).

It acts as binding-facing API contract (ownership, nullability, callback lifetimes, thread-safety notes), not implementation logic.

### Important symbols / configuration
- `GstMiniObject`:
  - Ref/lifetime helpers: `replace`, `take`, `steal`, `weak_ref`, `weak_unref`, `unref`.
  - Parent/qdata helpers: `remove_parent`, `set_qdata`, `steal_qdata`.
  - Flags: `LOCKABLE`, `LOCK_READONLY`, `MAY_BE_LEAKED`, subclass `LAST`.
  - Callback contracts: copy/dispose/free/notify function typedefs.
- `GstObject`:
  - Core methods: `set/get_name`, `set/get_parent`, `unparent`, `ref/unref`, `replace`.
  - Ancestor checks: `has_as_ancestor`, `has_as_parent` (plus deprecated `has_ancestor`).
  - Control-binding subsystem: add/remove bindings, get/control-rate, sync/value/value_array APIs.
  - Async call: `gst_object_call_async` (since 1.28).
  - Properties: `name`, `parent`; signal: `deep-notify`.
  - Flags: `MAY_BE_LEAKED`, `CONSTRUCTED` (since 1.24), `LAST`.
- `GstPad`:
  - Construction: `new`, `new_from_template`, `new_from_static_template`.
  - Dataflow: `push`, `chain`, `pull_range`, `get_range`, `push_list`, `chain_list`.
  - Negotiation/query: `query_caps`, `peer_query_caps`, `get_allowed_caps`, `get_current_caps`, `query_*`.
  - Topology: `link`, `link_full`, `link_maybe_ghosting(_full)`, `get_peer`, internal-link iterators.
  - Runtime control: `set_active`, `activate_mode`, probes, task pause/state, reconfigure flags.
  - Event handling: `send_event`, `push_event`, `event_default`, sticky-event helpers.
- Parameter flags/constants:
  - `GST_PARAM_CONTROLLABLE`, `GST_PARAM_MUTABLE_READY/PAUSED/PLAYING`,
    `GST_PARAM_CONDITIONALLY_AVAILABLE`, `GST_PARAM_DOC_SHOW_DEFAULT`, `GST_PARAM_USER_SHIFT`.
- Version markers appear throughout (`1.2`, `1.4`, `1.6`, `1.8`, `1.10`, `1.12`, `1.14`, `1.18`, `1.24`, `1.28`), important for compatibility gating.

### Dependencies
- Heavy GLib/GObject integration:
  - Types: `GObject`, `GInitiallyUnowned`, `GParamSpec`, `GValue`, `GList`, `GMutex`, `GRecMutex`, `GQuark`, `GError`.
  - Ownership callbacks: `GDestroyNotify`.
- GStreamer core types:
  - `GstCaps`, `GstEvent`, `GstQuery`, `GstBuffer`, `GstBufferList`, `GstStream`, `GstElement`, `GstControlBinding`, `GstIterator`, `GstTask`.
- GIR annotations drive bindings:
  - `transfer-ownership`, `nullable`, `allow-none`, `closure`, `destroy`, `scope`, `introspectable`.

### Integration role
- Defines the foundational object/pad semantics every plugin/element and language binding relies on.
- Encodes threading and lock expectations (`MT safe`, object lock vs stream lock, “don’t unref with lock held”).
- Exposes convenience APIs/macros that standardize pad negotiation, event/query forwarding, and control-binding behavior across the ecosystem.

### Risks / pitfalls
- Ownership mistakes are easy:
  - Many APIs transfer full ownership of `GstBuffer`/`GstEvent`/returned objects; misuse leads to leaks or UAF.
- Concurrency hazards:
  - Some macros/getters explicitly do no locking; docs often point to safer function alternatives.
  - Deadlock risk noted for `gst_object_unref()` if called while object lock is held.
- API visibility mismatch:
  - Numerous macros and some funcs are `introspectable="0"`; not reliably available in language bindings.
- Behavioral assumptions:
  - `peer_query_accept_caps` returning `TRUE` with no peer can mask topology errors.
  - `link_full` performance flags can bypass checks and cause subtle breakage if misused.
- Compatibility:
  - Version-tagged APIs/flags require runtime feature checks in portable code.

### Study notes
- Treat this GIR chunk as ABI/FFI contract documentation first, tutorial second.
- For bindings work, prioritize reading annotations over prose examples.
- For plugin authoring, focus on:
  - `GstObject` ref/parent/name rules.
  - `GstPad` activation/linking/event/query lifecycle.
  - Control-binding functions and `GST_PARAM_CONTROLLABLE`.
- This chunk is partial and ends mid-`gst_pad_set_query_function_full`; remaining pad setter APIs are outside the visible range.
