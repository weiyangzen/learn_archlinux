# Research: sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstpad.h

Source group: `group-025239-7a595bb30027`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstpad.c`

- **Purpose**: Core `GstPad` runtime implementation. It owns pad lifecycle, activation/deactivation, link/unlink checks, probe dispatch, sticky-event storage/replay, event/query forwarding, push/pull dataflow, and pad task control.
- **Important symbols/configuration**:
  - Private/event machinery: `GstPadPrivate`, `PadEvent`, `events_cookie`, `GST_PAD_FLAG_PENDING_EVENTS`.
  - Activation path: `gst_pad_set_active()`, `gst_pad_activate_mode()`, `activate_mode_internal()`, `pre_activate()/post_activate()`.
  - Link path: `gst_pad_link_prepare()`, `gst_pad_link_full()`, `gst_pad_unlink()`, hierarchy/caps checks via `GstPadLinkCheck`.
  - Probe engine: `gst_pad_add_probe()`, `do_probe_callbacks()`, `probe_hook_marshal()`, `cleanup_hook()`.
  - Dataflow path: `gst_pad_push_data()`, `gst_pad_chain_data_unchecked()`, `gst_pad_get_range_unchecked()`, `gst_pad_pull_range()`.
  - Event/query path: `gst_pad_push_event_unchecked()`, `gst_pad_send_event_unchecked()`, `gst_pad_query_default()`, `gst_pad_query_caps_default()`, `gst_pad_query_accept_caps_default()`.
  - Build/runtime toggles: `GST_ENABLE_EXTRA_CHECKS`; many behavior branches on pad flags (`PROXY_*`, `FIXED_CAPS`, `ACCEPT_*`, `FLUSHING`, `EOS`, `NEED_RECONFIGURE`).
- **Dependencies**: GLib/GObject primitives (`GCond`, `GRecMutex`, `GHookList`, arrays, iterators, quarks), plus GStreamer core objects (`GstEvent`, `GstQuery`, `GstCaps`, `GstBuffer/List`, `GstTask`, tracer hooks, messages).
- **Integration role**: Central boundary between element internals and graph-level transport. Element-provided callbacks (chain/getrange/event/query/link) are invoked through this file’s lock/probe/flag logic, so nearly all buffer/event/query traffic crosses these codepaths.
- **Risks / tricky behavior**:
  - **Concurrency complexity**: frequent lock/unlock/relock with cookie checks; race windows are acknowledged (e.g., unlink/link concurrent changes).
  - **Probe side effects**: probes can drop/handle/replace payloads and mutate flow-return semantics; misused probes can stall or alter ordering.
  - **Sticky event ordering/state**: strict ordering assumptions (stream-start/caps/segment/EOS), resend logic, flush interactions; easy source of subtle bugs.
  - **Activation/task deadlocks**: stream lock + activation cond coordination is sensitive; `gst_pad_stop_task()` warns about self-thread deadlock.
  - **Pad offset caveat**: setting offset on sink pads is explicitly warned as unreliable.
- **Study notes**:
  - Trace three end-to-end flows first: `gst_pad_push()`, `gst_pad_push_event()`, `gst_pad_query()`.
  - Then map how probes wrap each flow (`BLOCK` → normal push/pull probes → idle probes).
  - Finally study sticky handling (`store_sticky_event()`, `check_sticky()`, `push_sticky()`) together with flush/EOS paths.

## FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/gst/gstpad.h`

- **Purpose**: Public `GstPad` API/ABI contract. Declares enums, flags, callback signatures, object layout, helper macros, and all exported pad operations.
- **Important symbols/configuration**:
  - Core enums: `GstPadDirection`, `GstPadMode`, `GstPadLinkReturn`, `GstFlowReturn`, `GstPadLinkCheck`.
  - Probe model: `GstPadProbeType`, `GstPadProbeReturn`, `GstPadProbeInfo`, probe accessor/setter APIs.
  - State flags: `GstPadFlags` (`FLUSHING`, `EOS`, `NEED_RECONFIGURE`, `PROXY_*`, `FIXED_CAPS`, etc.).
  - Callback contracts: activate/activate-mode, chain/chain-list/getrange, event/event-full, query, iterate-internal-links, link/unlink.
  - Public ops grouped by concern: creation, activation, linking, caps/sticky events, push/pull/chain/get-range, queries, probes, tasks.
- **Dependencies**: Publicly ties pads to `GstObject`, `GstBuffer/List`, `GstCaps`, `GstEvent`, `GstQuery`, `GstTask`, plus GLib object/type/locking primitives.
- **Integration role**: This is the plugin-facing surface for element authors and the ABI anchor for core/runtime code in `gstpad.c`. It defines how custom elements plug transport logic into the pipeline.
- **Risks / usage pitfalls**:
  - Many macros are raw field accessors and explicitly non-locking; incorrect direct use can create races.
  - Direction/mode constraints are strict (`src` vs `sink`, push vs pull); violations map to hard failures/warnings.
  - Link-check flags can trade safety for speed; disabling checks can cause runtime incompatibility.
  - Probe callbacks may replace/drop data; callers must obey transfer/ref semantics in `GstPadProbeInfo`.
- **Study notes**:
  - Read this header as the contract, then verify each callback/flag behavior in `gstpad.c`.
  - Keep a quick map of ownership/transfer annotations (`transfer full/none`) because many APIs consume refs.
  - Pay attention to stream-lock macros and “use function instead of macro” guidance for thread-safe usage.

