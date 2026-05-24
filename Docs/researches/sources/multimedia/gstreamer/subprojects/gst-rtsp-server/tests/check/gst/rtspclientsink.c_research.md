# Research: sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/rtspclientsink.c

Source group: `group-025157-28bb6f06f724`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/addresspool.c`

- **Purpose**: Exhaustive unit coverage for `GstRTSPAddressPool` validation, allocation, reservation, and clearing behavior across IPv4/IPv6, multicast/unicast, port parity, and edge/error cases.
- **Important symbols/config**
  - Core test: `test_pool`.
  - APIs exercised: `gst_rtsp_address_pool_add_range`, `acquire_address`, `reserve_address`, `clear`, `has_unicast_addresses`.
  - Flags/results: `GST_RTSP_ADDRESS_FLAG_*`, `GST_RTSP_ADDRESS_POOL_*` result enums.
  - Uses constants like `GST_RTSP_ADDRESS_POOL_ANY_IPV4` to test wildcard semantics.
- **Dependencies**: GStreamer check harness (`gst/check/gstcheck.h`), RTSP server address pool API (`rtsp-address-pool.h`).
- **Integration role**: Guards allocator correctness relied on by multicast setup paths in RTSP client/media tests.
- **Risks / fragile areas**
  - Heavy reliance on exact allocation order (address/port progression); implementation changes could break tests without functional regressions.
  - `ASSERT_CRITICAL` cases depend on GObject critical behavior/logging policy.
  - Wildcard `ANY` address behavior has documented “error case” nuance; easy regression hotspot.
- **Study notes**
  - Useful as a behavior spec for `reserve` vs `acquire`.
  - Explicitly documents interaction of `EVEN_PORT`, family flags, and multicast constraints.

---

## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/client.c`

- **Purpose**: Large protocol-level test suite for `GstRTSPClient`: request parsing, response correctness, session lifecycle, transport negotiation (TCP/unicast/multicast), SDP metadata, PLAY headers, scaling/speed semantics, error mapping, and pre-close cleanup.
- **Important symbols/config**
  - Shared globals: `session_id`, `cseq`, `expected_transport`, `expected_*_header`, fake rate globals.
  - Client builders: `setup_client`, `setup_multicast_client`, `create_connection`.
  - Response validators: `test_response_*`, `test_setup_response_200/461`, `test_response_sdp`, `test_response_play_200`.
  - Complex helpers: `mcast_transport_two_clients`, `mcast_transport_two_clients_teardown_play`, `do_test_scale_and_speed`.
  - Signal hooks: `"check-requirements"`, `"new-session"`, `"pre-closed"`.
- **Dependencies**: Core RTSP server stack (`rtsp-client.h` plus session pool, mount points, media factory, thread pool), GStreamer SDP parsing, GLib regex/signals.
- **Integration role**: End-to-end behavioral contract for server-side RTSP client handling without full network daemon setup; validates many interactions between auth/token context, media factory config, and transport allocation.
- **Risks / fragile areas**
  - Global mutable test state (`cseq`, `session_id`, expected strings) can cause inter-test coupling if a test exits early.
  - Regex-based transport checks may be brittle to benign formatting changes.
  - Asynchronous paths (`pre-closed`, attach/iterate loop) can be timing-sensitive.
  - Platform divergence handled for one multicast bind case (`G_OS_WIN32` skip), indicating OS-specific socket semantics.
- **Study notes**
  - Good map of required RTSP headers and status codes for each method.
  - Multicast sections capture subtle policy behavior: specific transport honoring, shared/non-shared media interaction, TTL max resolution.

---

## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/media.c`

- **Purpose**: Tests `GstRTSPMedia` lifecycle: construction, prepare/unprepare, seekability and trickmode rates, dynamic stream discovery, reusable media behavior, suspend/reset paths, race safety, and pipeline error signaling.
- **Important symbols/config**
  - SDP smoke-check helper: `media_has_sdp`.
  - Seek tests: `test_media_seek`, `test_media_seek_no_sinks`, `media_playback_seek_one_active_stream`.
  - Reuse/prep behavior: `test_prepare_reusable`, `test_media_prepare`, `test_media_reset`.
  - Concurrency test: `test_media_shared_race_test_unsuspend_vs_set_state_null` with `help_thread_main` and sync state machine.
  - Dynamic payloader tests: `test_media_dyn_prepare`, `test_media_multidyn_prepare` using `notify::caps`.
  - Error path: `test_media_pipeline_error` listens to `handle-message::error`.
- **Dependencies**: `rtsp-media-factory.h`, RTSP thread pool, transports/streams, GStreamer elements/plugins (`videotestsrc`, `rtpvrawpay`, optional `avidemux`).
- **Integration role**: Validates media object guarantees consumed by RTSP client/session orchestration, especially around seek/range reporting and reusable/shared lifecycle behavior.
- **Risks / fragile areas**
  - Race test depends on precise thread ordering and condition signaling.
  - Plugin-availability conditional (`avidemux`) changes coverage by environment.
  - Some tests intentionally trigger GST debug errors for incomplete streams; can obscure unrelated failures in logs.
- **Study notes**
  - Clarifies when media becomes seekable (transport-completed stream required).
  - Demonstrates expected `rate` vs `applied_rate` outcomes for trickmode seeks.

---

## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/mediafactory.c`

- **Purpose**: Unit tests for `GstRTSPMediaFactory` behaviors: launch parsing, shared/non-shared construction, address pool propagation, role permissions propagation, suspend mode defaults, multicast TTL limits, and bind-to-multicast-address option propagation.
- **Important symbols/config**
  - Core tests: `test_parse_error`, `test_launch`, `test_launch_construct`, `test_shared`.
  - Config propagation checks: `test_addresspool`, `test_permissions`, `test_reset`, `test_mcast_ttl`, `test_allow_bind_mcast`.
  - Verifies defaults and clamping (`max_mcast_ttl` invalid values => fallback 255).
- **Dependencies**: `rtsp-media-factory.h`, address pool and permissions APIs, stream/media accessor APIs.
- **Integration role**: Ensures factory-level configuration reliably reaches media and stream instances, which client transport tests depend on.
- **Risks / fragile areas**
  - Assumes deterministic stream ordering and first stream address assignment.
  - Parse-error tests expect criticals (`ASSERT_CRITICAL`), tied to logging/assert behavior.
- **Study notes**
  - Good reference for which factory properties are copied into constructed media (`permissions`, `suspend_mode`, TTL, bind-mcast behavior).

---

## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/mountpoints.c`

- **Purpose**: Validates `GstRTSPMountPoints` add/remove/match logic and longest-prefix path matching semantics.
- **Important symbols/config**
  - Path fixture array `paths[]` encodes overlapping prefixes.
  - `test_create` verifies basic lifecycle and removal.
  - `test_match` verifies selected factory and matched-length outputs.
- **Dependencies**: `rtsp-mount-points.h`, media factory objects, RTSP URL parsing.
- **Integration role**: Protects URI routing behavior used by RTSP client request handling (`DESCRIBE/SETUP/PLAY` resource lookup).
- **Risks / fragile areas**
  - Matching behavior tied to exact path normalization assumptions (e.g., slash boundaries).
- **Study notes**
  - `matched` length assertions document intended routing precedence for ambiguous prefixes.

---

## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/onvif.c`

- **Purpose**: Specialized ONVIF replay/trickmode testbed using a custom synthetic source (`TestSrc`) and custom media factory to validate ONVIF RTSP behavior, RTP extension semantics, frame selection modes, reverse playback, and rate-control effects.
- **Important symbols/config**
  - Custom source type: `TestSrc` (`GstPushSrc` subclass) with deterministic GOP pattern `IBBBBPBBBBI`, frame-size encoding by frame type.
  - Custom factory: `TestMediaFactory` overriding `create_element`, inserts `rtpgstpay + rtponviftimestamp + queue`.
  - Parsing helpers: `parse_gstpay_payload`, `read_caps`, `read_event`.
  - Data validator: `test_play_response_200_and_check_data` inspects RTP timestamp progression, clean-point and terminal flags, and RTCP sender info.
  - Test driver: `test_seek` parameterizes `Range/Speed/Scale/Frames/Rate-Control`.
- **Dependencies**: ONVIF-specific RTSP classes (`rtsp-onvif-client/media/factory`), RTP/RTCP/SDP APIs, GLib threading primitives (`check_mutex`, `check_cond`).
- **Integration role**: High-fidelity protocol conformance coverage for ONVIF replay extensions layered on top of gst-rtsp-server.
- **Risks / fragile areas**
  - Timing/concurrency wait on condition variables for terminal RTP+RTCP can deadlock if callbacks regress.
  - Heavily assumes packetization details (`gstpay` inline payload format, extension ID/size).
  - Global state (`session_id`, `cseq`, `terminal_frame`, `received_rtcp`) can cross-contaminate on failure.
- **Study notes**
  - Encodes expected RTP timestamp deltas for many trickmode combinations; useful as executable ONVIF behavior reference.
  - Demonstrates mapping between RTSP trickmode headers and media segment transformations.

---

## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/permissions.c`

- **Purpose**: Focused unit test for `GstRTSPPermissions` role/permission CRUD semantics and copy behavior.
- **Important symbols/config**
  - Single test `test_permissions` covers:
    - role add/remove,
    - overwrite semantics,
    - `gst_mini_object_copy` correctness,
    - per-role single-permission mutation (`add_permission_for_role`),
    - empty-role and structure-based role insertion.
- **Dependencies**: `rtsp-permissions.h`, GLib `GstStructure`.
- **Integration role**: Baseline correctness for authorization metadata used by media factory/client authorization flows.
- **Risks / fragile areas**
  - No negative type-robustness checks (non-boolean permission values); behavior outside boolean expectations untested.
- **Study notes**
  - Confirms “last write wins” semantics for repeated role updates.

---

## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/rtspclientsink.c`

- **Purpose**: Integration tests for `rtspclientsink` in RECORD mode against an in-process `GstRTSPServer`.
- **Important symbols/config**
  - Server lifecycle helpers: `setup`, `teardown`, `start_record_server`, `stop_server`, `iterate`.
  - URI helper: `get_server_uri`.
  - Media hooks: `media_constructed_cb` grabs server `appsink`; `new_state_cb` inspects stream transport to capture server RTCP target port.
  - Tests:
    - `test_record`: send finite audio buffers and verify server receives samples.
    - `test_record_no_data`: ensure clean shutdown while waiting for preroll.
- **Dependencies**: Local test server header `"rtsp-server.h"`, RTSP server/mount/media factory, RTP depay/appsink, main context iteration.
- **Integration role**: End-to-end sink-side publish path validation (client push -> RTSP RECORD -> server depayload sink consumption).
- **Risks / fragile areas**
  - Assumption that each source buffer maps cleanly to one RTP packet/sample may be codec/packetization-sensitive.
  - Event-loop draining via `iterate()` can be timing-dependent under load/slow CI.
- **Study notes**
  - Useful template for embedding RTSP server in unit tests and asserting transport/session side effects.

