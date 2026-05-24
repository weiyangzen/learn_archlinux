# Research: sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-media-factory-uri.h

Source group: `group-025149-1b249c891e77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-latency-bin.c`
### Purpose
Wraps a single `GstElement` in a `GstBin` that **isolates latency side effects** from the rest of an RTSP pipeline. It suppresses external latency negotiation and applies latency directly to the wrapped element.

### Important symbols/config
- `GstRTSPLatencyBinPrivate`: stores `sinkpad` ghost pad and wrapped `element`.
- Property: `element` (`G_PARAM_CONSTRUCT_ONLY`) is mandatory for practical use.
- Overrides:
  - `GstElementClass::query` → swallows `GST_QUERY_LATENCY`.
  - `GstElementClass::send_event` → swallows `GST_EVENT_LATENCY`.
  - `GstBinClass::handle_message` → reacts to `GST_MESSAGE_LATENCY`.
  - `GstElementClass::change_state` → recalculates latency on `PAUSED->PLAYING` and `PLAYING->PLAYING`.
- `gst_rtsp_latency_bin_recalculate_latency()`: queries child latency, sends `gst_event_new_latency(min_latency)` to child.

### Dependencies
- Core GStreamer object/pad/bin APIs (`gst_bin_add`, ghost pads, query/event/message/state hooks).
- Relies on wrapped element having a static `"sink"` pad.

### Integration role
Used as an adapter around problematic/variable-latency elements so RTSP server-level pipeline latency calculations are not globally perturbed, while child element still receives a concrete latency setting.

### Risks
- `gst_rtsp_latency_bin_add_element()` failure paths (e.g., no sink pad / target set failure) do not unwind earlier mutations (element added, ghost pad added), leaving partially configured bin state.
- Assumes child has `"sink"` static pad; dynamic-pad-only elements won’t fit.
- Ignores upstream latency control by design; can hide useful latency propagation in some custom topologies.

### Study notes
This file is about **latency containment semantics** more than generic bin wrapping. Trace calls from RTSP media construction to see where this bin is inserted.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-latency-bin.h`
### Purpose
Public type/API declaration for `GstRTSPLatencyBin`.

### Important symbols/config
- GObject type macros for cast/type checks.
- Public APIs:
  - `gst_rtsp_latency_bin_get_type()`
  - `gst_rtsp_latency_bin_new(GstElement *element)`.

### Dependencies
- Includes `<gst/gst.h>` and `rtsp-server-prelude.h` for export macros.

### Integration role
Provides ABI/API boundary so other RTSP server internals (or external users) can construct the latency-isolating wrapper.

### Risks
- Legacy macro style; standard in this codebase, but less type-safe than newer GLib conveniences.

### Study notes
Header is minimal; behavior is entirely in `rtsp-latency-bin.c`.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-media-factory-uri.c`
### Purpose
Implements `GstRTSPMediaFactoryURI`: builds RTSP media from a URI source (`uridecodebin`) and dynamically payloads discovered streams.

### Important symbols/config
- Private fields:
  - `uri` (+ `GMutex lock`)
  - `use_gstpay` (fallback to `rtpgstpay`)
  - cached plugin feature lists: `demuxers`, `payloaders`, `decoders`
  - raw caps caches (`video/x-raw`, `audio/x-raw`)
- Properties:
  - `uri`
  - `use-gstpay`
- Pipeline creation path:
  - `rtsp_media_factory_uri_create_element()` creates `topbin` + inner `dynpay0` bin + `uridecodebin`.
  - Hooks `autoplug-continue`, `pad-added`, `no-more-pads`.
- Selection logic:
  - `find_payloader()` heuristically decides whether to continue autoplugging (demux/parser/decoder path) or stop and inject RTP payloader.
  - Parser loop-avoidance heuristic using `parsed`/`framed` caps fields.

### Dependencies
- `GstRTSPMediaFactory` subclassing.
- GStreamer registry/feature APIs for runtime discovery and ranking.
- `uridecodebin`, converter elements (`videoconvert`, `audioconvert`), payloaders.

### Integration role
Specialized factory for “serve this URI via RTSP” workflows; auto-discovers stream topology and exposes RTP payloaded pads as RTSP streams (`pay_*` via ghost pads).

### Risks
- Heuristic autoplug decisions can be wrong for unusual caps/plugins; parser-loop avoidance is explicitly “not 100% correct”.
- Plugin availability/ranks directly affect behavior; runtime environment dependent.
- `uri` is mutex-protected in setters/getters, but creation reads `priv->uri` directly during element setup (no lock in shown code path), so concurrent reconfiguration timing could matter.
- Dynamic pad linking paths have several soft-fail exits; missing payloader yields silent stream omission (debug/warning only).

### Study notes
Key mental model: this factory intentionally balances “let decodebin continue” vs “stop and payload now.” Debugging stream absence should start in `find_payloader()` and pad callbacks.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-media-factory-uri.h`
### Purpose
Declares `GstRTSPMediaFactoryURI` API/type.

### Important symbols/config
- Subclass of `GstRTSPMediaFactory`.
- Public APIs:
  - `gst_rtsp_media_factory_uri_new()`
  - `gst_rtsp_media_factory_uri_set_uri()`
  - `gst_rtsp_media_factory_uri_get_uri()`.
- Includes autoptr cleanup macro.

### Dependencies
- Depends on base factory header `rtsp-media-factory.h`.

### Integration role
Public entry point for URI-based RTSP serving without manual launch-line assembly.

### Risks
- API is intentionally narrow (URI + object-level config); advanced behavior requires subclassing or plugin ecosystem tuning.

### Study notes
Use this when you want automatic URI ingestion and dynamic payloader exposure, not fixed hand-written pipeline graphs.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-media-factory.c`
### Purpose
Core/base implementation of `GstRTSPMediaFactory`: configuration store + media construction/caching lifecycle for RTSP streams.

### Important symbols/config
- `GstRTSPMediaFactoryPrivate`:
  - runtime policy knobs (`shared`, `suspend_mode`, `profiles`, `protocols`, `latency`, `enable_rtcp`, DSCP, multicast settings, retransmission, keyunit options, etc.)
  - auth/network resources (`permissions`, `address_pool`, multicast iface)
  - caching structures (`medias` hash + `medias_lock`)
  - customization (`media_gtype`, `clock`, `publish_clock_mode`)
- Class vfunc defaults:
  - `gen_key`, `create_element`, `construct`, `configure`, `create_pipeline`.
- Signals:
  - `media-constructed`
  - `media-configure`.
- Default element creation:
  - parses `launch` string with `gst_parse_launch_full(...GST_PARSE_FLAG_PLACE_IN_BIN...)`.
- Shared-media cache:
  - key from URL (`port + abspath + query`)
  - reuse path checks `gst_rtsp_media_can_be_shared()`
  - non-reusable media eviction via `unprepared` signal + weak-ref callback.
- `default_configure()` copies factory settings into each media instance.

### Dependencies
- GLib object system, locks/hash table/weak refs.
- Broad RTSP server internals: `GstRTSPMedia`, permissions, address pool, transport/profile enums.
- GStreamer parse/pipeline APIs.

### Integration role
Central policy/control layer between RTSP URL requests and actual media pipelines. Subclasses (e.g., URI factory) override creation while reusing cache/configure semantics.

### Risks
- Concurrency complexity:
  - many fields are lock-protected, but shown code has some unlocked reads (`priv->do_retransmission` in `default_configure`, `factory->priv->transport_mode` in `default_construct` object creation), which can race with setters.
- API typo persists for ABI: `gst_rtsp_media_factory_is_stop_on_disonnect` (misspelling) must remain stable.
- Misconfigured `launch` string fails at runtime; error handling is logging + `NULL` returns.
- Shared-media caching correctness depends on key function and media shareability state transitions.

### Study notes
This is the architectural anchor file. For behavior tracing: `construct()` path + cache branch + `default_configure()` property propagation are the highest-value read points.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-media-factory.h`
### Purpose
Public API contract for `GstRTSPMediaFactory` base class and subclass extension points.

### Important symbols/config
- Type macros and base/class structs.
- Vfunc contract in `GstRTSPMediaFactoryClass`:
  - `gen_key`, `create_element`, `construct`, `create_pipeline`, `configure`.
- Signals in class struct:
  - `media_constructed`, `media_configure`.
- Large public configuration API surface for transport, multicast, qos, latency, keyunit, retransmission, clock, permissions, etc.
- Construction APIs:
  - `gst_rtsp_media_factory_construct()`
  - `gst_rtsp_media_factory_create_element()`.

### Dependencies
- Depends on `rtsp-media.h`, `rtsp-permissions.h`, `rtsp-address-pool.h`, RTSP URL types.

### Integration role
Defines the extensibility and runtime control surface that all RTSP media factories (default and specialized subclasses) must follow.

### Risks
- Very broad mutable API means many interactions; callers must understand property interplay (sharing, suspend mode, transport/profile restrictions, etc.).
- Misspelled public symbol `is_stop_on_disonnect` is part of API surface and can confuse users.

### Study notes
Use header as capability map; use `rtsp-media-factory.c` to confirm exact runtime semantics and locking guarantees.

