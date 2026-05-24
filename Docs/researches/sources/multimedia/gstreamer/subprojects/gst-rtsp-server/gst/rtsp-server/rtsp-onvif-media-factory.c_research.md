# Research: sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-onvif-media-factory.c

Source group: `group-025150-47da8f0e0a09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-media.c`
- **Purpose:** Core `GstRTSPMedia` implementation; owns the media pipeline lifecycle, stream objects, SDP hooks, seek/state handling, and runtime bus-message coordination.
- **Important symbols/config:** `GstRTSPMediaPrivate` (large state bag), dual locking (`global_lock`, `lock`, `state_lock`), media status machine (`UNPREPARED`→`PREPARING`→`PREPARED`/`SUSPENDED`/`ERROR`), defaults for transport/profiles/latency/RTCP/retransmission/keyunit-on-start, GObject properties/signals.
- **Dependencies:** Heavy coupling to `GstRTSPStream`, `rtpbin`, SDP helpers (`gst_rtsp_sdp_from_media`), RTSP range utils, `GstRTSPThread`, `GstNetTimeProvider`, appsrc/appsink, RTP/RTCP and video force-keyunit events.
- **Integration role:** Central runtime object used by factories/sessions/clients; collects `pay%d`/`depay%d`/`dynpay%d`, creates/joins streams, manages transport completion, reports range/rates/seekability, and synchronizes transport activation with pipeline state.
- **Risks:** Concurrency is complex (strict lock ordering + async callbacks); prepare/unprepare/refcount edge cases (`prepare_count`, `reused`, `reusable`); 20s status wait timeout forces `ERROR`; dynamic payload type space (96–127) can exhaust; dynamic pad add/remove during transitions is race-sensitive.
- **Study notes:** Start from `gst_rtsp_media_prepare()/unprepare()/set_state()/seek_trickmode()`; then bus path `bus_message()` → `default_handle_message()`; then stream wiring (`collect_streams`, `create_stream`, dynamic pad callbacks).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-media.h`
- **Purpose:** Public API and class contract for `GstRTSPMedia`.
- **Important symbols/config:** Enums `GstRTSPMediaStatus`, `GstRTSPSuspendMode`, `GstRTSPTransportMode`, `GstRTSPPublishClockMode`; vmethods (`prepare`, `unprepare`, `suspend`, `setup_sdp`, etc.); broad control API for sharing/reuse/latency/clock/seek/state.
- **Dependencies:** Exposes types from `rtsp-stream`, thread pool, permissions, address pool, SDP modules.
- **Integration role:** ABI boundary for subclasses (`GstRTSPOnvifMedia`) and for server/client/session code that controls media lifecycle.
- **Risks:** Wide surface area; wrong call ordering (e.g., calling state/clock/range methods before prepare) can fail; many APIs assume caller-side synchronization discipline.
- **Study notes:** Track which methods are lifecycle-sensitive (`prepare`, `set_state`, `get_range_string`, `get_clock`) and which are pure configuration.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-mount-points.c`
- **Purpose:** Path → `GstRTSPMediaFactory` registry with longest-prefix matching.
- **Important symbols/config:** `DataItem` (`path`, `len`, `factory`), `GSequence` store, `dirty` sort flag, `has_prefix()` path boundary logic (`/` special-case, slash delimiter checks).
- **Dependencies:** `GSequence`, `GMutex`, `GstRTSPUrl`, `GstRTSPMediaFactory`.
- **Integration role:** Used by clients to resolve requested URLs to factories (`make_path` then `match`).
- **Risks:** Matching semantics depend on normalized paths and slash boundaries; mutable sequence with lazy sorting requires lock correctness; only path is matched (query/other URL components ignored by default).
- **Study notes:** Focus on `gst_rtsp_mount_points_match()` traversal and `matched` behavior (exact-only when `matched == NULL`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-mount-points.h`
- **Purpose:** Public API/type definitions for mount-point lookup.
- **Important symbols/config:** Class vmethod `make_path`; APIs `add_factory`, `remove_factory`, `match`.
- **Dependencies:** `rtsp-media-factory.h`, `GstRTSPUrl`.
- **Integration role:** Extension point if URL→path normalization must be customized.
- **Risks:** Path format constraints are strict (`/`-prefixed, non-empty).
- **Study notes:** Override `make_path` for non-default routing behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-onvif-client.c`
- **Purpose:** ONVIF-specific `GstRTSPClient` subclass behavior.
- **Important symbols/config:** Overrides `check_requirements`, `adjust_play_mode`, `adjust_play_response`; parses ONVIF requirement tokens, `Frames` header (`intra[/ms]`, `predicted`), and `Rate-Control` (`yes`/`no`).
- **Dependencies:** Mount-point/factory lookup, ONVIF factory capability queries, RTSP message/header APIs.
- **Integration role:** Enforces ONVIF feature negotiation and maps ONVIF play headers to seek/trickmode/rate-control knobs.
- **Risks:** Header parsing is strict; malformed `Frames`/`Rate-Control` yields bad request; capability checks rely on mounted factory type/support flags.
- **Study notes:** Trace from incoming PLAY to `adjust_play_mode` outputs (`flags`, `trickmode_interval`, `enable_rate_control`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-onvif-client.h`
- **Purpose:** ONVIF client type declaration and constructor.
- **Important symbols/config:** `GstRTSPOnvifClient` derives from `GstRTSPClient`; no new public fields.
- **Dependencies:** `rtsp-client.h`.
- **Integration role:** Type hook so ONVIF server can instantiate ONVIF-aware clients.
- **Risks:** Minimal; behavior is in `.c` overrides.
- **Study notes:** Use when ONVIF protocol extensions are required.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-onvif-media-factory.c`
- **Purpose:** ONVIF media-factory subclass with backchannel/replay support and ONVIF media construction.
- **Important symbols/config:** Private state (`backchannel_launch`, `backchannel_bandwidth`, `has_replay_support`), `requires_backchannel()`, overridden `gen_key` (disables sharing for backchannel requests), custom `construct` and `create_element`.
- **Dependencies:** Base `GstRTSPMediaFactory`, `GstRTSPOnvifMedia`, RTSP context/current request headers, GStreamer parse APIs.
- **Integration role:** Builds ONVIF media graphs; optionally injects an `onvif-backchannel` bin and creates corresponding stream before prepare completes.
- **Risks:** Backchannel launch string must be valid and include `depay_backchannel`; parse/format errors hard-fail construction; custom construct duplicates base logic (maintenance divergence risk).
- **Study notes:** Read `construct()` and `create_element()` together; note requirement-driven behavior and non-shareable key policy.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-onvif-media-factory.h`
- **Purpose:** Public ONVIF media-factory API/class extensions.
- **Important symbols/config:** Class hooks `has_backchannel_support`, `create_backchannel_stream` (since 1.26); APIs to set/get backchannel launch, replay support, bandwidth, and request backchannel requirement checks.
- **Dependencies:** `rtsp-media-factory.h`, `rtsp-onvif-media.h`, `GstRTSPContext`.
- **Integration role:** Extension point for custom backchannel stream creation timing/strategy.
- **Risks:** Implementers must ensure backchannel stream exists before media finishes preparing.
- **Study notes:** `create_backchannel_stream` contract is the key subclassing seam.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-onvif-media.c`
- **Purpose:** ONVIF `GstRTSPMedia` subclass adding ONVIF SDP/backchannel behavior.
- **Important symbols/config:** Overrides `setup_sdp` to emit ONVIF attributes (`x-onvif-track`, `sendonly`/`recvonly`, optional bandwidth), manages `backchannel_bandwidth`; `collect_backchannel()` locates/isolates backchannel via `GstRTSPLatencyBin`.
- **Dependencies:** Base media API, SDP helpers, `rtsp-latency-bin`, ONVIF media factory expectations (`onvif-backchannel`, `depay_backchannel` naming).
- **Integration role:** Bridges ONVIF signaling requirements with actual stream topology and avoids backchannel receiver affecting global latency.
- **Risks:** Strict pipeline naming conventions; missing bin/pad/caps causes failure; SDP generation assumes fixed/valid caps for each stream/profile combination.
- **Study notes:** `collect_backchannel()` is operationally important; `setup_sdp()` is protocol-interoperability-critical.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-onvif-media.h`
- **Purpose:** Public type/API for ONVIF media.
- **Important symbols/config:** `gst_rtsp_onvif_media_collect_backchannel`, backchannel bandwidth setters/getters.
- **Dependencies:** Base `rtsp-media.h`.
- **Integration role:** Used by ONVIF factory/server flows to finalize ONVIF-specific media behavior.
- **Risks:** Misuse mostly around calling collect/backchannel setup too late.
- **Study notes:** Small API; behavior concentrated in implementation and factory orchestration.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-onvif-server.c`
- **Purpose:** ONVIF server subclass that creates ONVIF clients.
- **Important symbols/config:** Overrides `create_client`; wires session pool, mount points, auth, and thread pool into each client.
- **Dependencies:** Base `GstRTSPServer`, ONVIF client type, standard server accessors.
- **Integration role:** Entry point enabling ONVIF-aware request handling end-to-end.
- **Risks:** Low; mostly composition/wiring.
- **Study notes:** Contrast with base server client creation to see ONVIF-specific delta.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-onvif-server.h`
- **Purpose:** ONVIF server type declaration and constants.
- **Important symbols/config:** Requirement token macros: `GST_RTSP_ONVIF_BACKCHANNEL_REQUIREMENT`, `GST_RTSP_ONVIF_REPLAY_REQUIREMENT`.
- **Dependencies:** `rtsp-server-object.h`, includes ONVIF client/media/factory headers.
- **Integration role:** Defines public ONVIF protocol identifiers used in requirement negotiation.
- **Risks:** Token mismatch would break ONVIF capability negotiation.
- **Study notes:** These macros are consumed by ONVIF client/factory logic.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-params.c`
- **Purpose:** Placeholder handlers for RTSP `SET_PARAMETER` / `GET_PARAMETER`.
- **Important symbols/config:** Both functions currently return `GST_RTSP_STS_PARAMETER_NOT_UNDERSTOOD`.
- **Dependencies:** `GstRTSPClient`, `GstRTSPContext`, RTSP response init helpers.
- **Integration role:** Keeps method handlers wired but intentionally unimplemented.
- **Risks:** Clients expecting parameter support will fail by design.
- **Study notes:** Clear extension target for vendor-specific parameter control.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-params.h`
- **Purpose:** Header for parameter method handlers.
- **Important symbols/config:** Declares `gst_rtsp_params_set/get`.
- **Dependencies:** RTSP URL/message types, client/session headers.
- **Integration role:** Thin interface; implementation currently stubbed.
- **Risks:** None beyond implementation gap in `.c`.
- **Study notes:** Add MIME parsing/serialization here if implementing.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-permissions.c`
- **Purpose:** Miniobject-based permissions model mapping roles to permission fields (`GstStructure`).
- **Important symbols/config:** `GstRTSPPermissionsImpl` with `roles` array; copy/free handlers; writable checks before mutation; helpers to add/remove/query roles and boolean permission checks.
- **Dependencies:** `GstMiniObject`, `GstStructure`, GLib pointer arrays.
- **Integration role:** Authorization substrate consumed by RTSP auth/token logic; also attached to media via `gst_rtsp_media_set_permissions`.
- **Risks:** Mutations require writable miniobject; callers may forget copy-on-write semantics; role replacement is name-based and removes prior entry.
- **Study notes:** Understand refcount-parenting via `gst_structure_set_parent_refcount` and how it guards structure lifetime.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/gst/rtsp-server/rtsp-permissions.h`
- **Purpose:** Public permissions API and miniobject wrappers.
- **Important symbols/config:** `GstRTSPPermissions` opaque type, ref/unref inline helpers, role/permission manipulation/query functions.
- **Dependencies:** `rtsp-server-prelude.h`, `GstMiniObject`.
- **Integration role:** Stable API for policy setup in server/auth/media code.
- **Risks:** API allows generic fields; semantic consistency depends on auth layer conventions.
- **Study notes:** Core convenience path is `add_permission_for_role` + `is_allowed`; advanced path uses full structures.

