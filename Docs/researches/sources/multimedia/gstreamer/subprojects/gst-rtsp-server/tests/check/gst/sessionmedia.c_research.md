# Research: sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/sessionmedia.c

Source group: `group-025158-e9e468b5ee19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/rtspserver.c`
- **Purpose:** End-to-end/unit coverage for `GstRTSPServer` request flow and lifecycle across DESCRIBE/SETUP/PLAY/TEARDOWN, RECORD/ANNOUNCE, session timeout, transport variants (UDP/TCP/multicast), shared media, and multithread behavior.
- **Important symbols/configuration:** `start_server()`, `start_tcp_server()`, `start_record_server()`, `do_request_full()`, `do_describe()`, `do_setup_full()`, `do_test_play_full()`, `receive_rtp()/receive_rtcp()`; pipeline macros (`VIDEO_PIPELINE`, `AUDIO_PIPELINE`, live/non-live); constants like `TEST_MOUNT_POINT`; thread/session hooks (`new-session`, `client-connected`); suite registration in `rtspserver_suite()`.
- **Dependencies:** GStreamer check framework, RTSP server/client/session/media APIs, SDP parser, RTP/RTCP buffer helpers, GLib main loop/thread/sockets (`GSocket`, `GMutex`, `GCond`, `GThread`).
- **Integration role:** Acts as protocol contract validation between RTSP control plane and media/data plane, including socket allocation/address-pool behavior and server concurrency/timeouts.
- **Risks:** Sleep-based timing (`sleep(7)`, `sleep(2)`) can be flaky on slow CI; network/socket assumptions may vary by platform; some behavior is explicitly known-broken (`FIXME` RTCP BYE timing); class-level vfunc mutation in `test_double_play` (`klass->adjust_play_mode = ...`) is global and can leak side effects if isolation changes.
- **Study notes:** Start with helper stack (`do_request_full` + `do_setup_full`) before individual tests; tests are grouped naturally by feature family; `iterate()` usage is essential to flush async main-context work.

## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/sessionmedia.c`
- **Purpose:** Verifies `GstRTSPSessionMedia` behavior for URL matching, transport association, RTSP state transitions, RTP-Info generation, base-time behavior, and interleaved channel allocation.
- **Important symbols/configuration:** `test_setup_url`, `test_rtsp_state`, `test_transports`, `test_time_and_rtpinfo`, `test_allocate_channels`; constants `TEST_PATH`, `SETUP_URL1/2`.
- **Dependencies:** `rtsp-media-factory.h`, `rtsp-session-media.h`, RTSP thread pool/thread for media prepare/unprepare.
- **Integration role:** Covers session-media bookkeeping that RTSP server tests depend on indirectly, especially stream transport mapping and RTP-Info header composition.
- **Risks:** Assumes deterministic stream ordering (`stream=0`, `stream=1`) and certain rtpinfo field presence; locking/unlocking patterns around media lifetime are delicate.
- **Study notes:** Good reference for expected `GstRTSPSessionMedia` state machine (`INIT/READY/SEEKING/PLAYING/RECORDING`) and transport replacement semantics per stream.

## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/sessionpool.c`
- **Purpose:** Validates `GstRTSPSessionPool` CRUD, max-session limits, filter callback semantics (`KEEP/REF/REMOVE`), cleanup, properties, and watch source behavior.
- **Important symbols/configuration:** `Responses` struct, `filter_func`, `test_pool`; property `"max-sessions"` and `gst_rtsp_session_pool_create_watch()`.
- **Dependencies:** `rtsp-session-pool.h`, GLib main context/source, RTSP session timeout API.
- **Integration role:** Ensures session lifecycle infrastructure is correct for server-side timeout and resource-reclamation logic used by higher-level RTSP tests.
- **Risks:** Main-loop watch assertion depends on event timing; filter tests rely on exact pointer identity and order assumptions in controlled setup.
- **Study notes:** Useful compact spec for how pool filtering returns refs versus mutates pool membership.

## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/stream.c`
- **Purpose:** Tests `GstRTSPStream` socket/address allocation and transport attachment for UDP unicast, UDP multicast, TCP mode, IPv4/IPv6, and multicast client address tracking.
- **Important symbols/configuration:** `get_sockets()`, `check_multicast_client_address()`, `add_transports()`, `is_ipv6_supported()`; address-pool ranges for unicast/multicast and client-reserved multicast addresses.
- **Dependencies:** `rtsp-stream.h`, `rtsp-address-pool.h`, `rtpbin`, `rtpgstpay`, GLib sockets.
- **Integration role:** Validates low-level stream transport plumbing that server SETUP/PLAY paths depend on.
- **Risks:** Environment/network capability sensitivity (IPv6, multicast support); uses documentation multicast ranges but still socket behavior can vary by kernel/container setup.
- **Study notes:** Strong file for understanding RTSP stream API contracts: must `join_bin`, allocate sockets, then `complete_stream`; also clarifies behavior when adding/removing same transport multiple times.

## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/threadpool.c`
- **Purpose:** Verifies `GstRTSPThreadPool` thread creation, reuse, max-thread limits (API + property path), and thread miniobject copy behavior.
- **Important symbols/configuration:** `test_pool_get_thread`, `test_pool_get_media_thread`, `test_pool_get_thread_reuse`, `do_test_pool_max_thread`, `test_pool_thread_copy`; teardown calls `gst_rtsp_thread_pool_cleanup()`.
- **Dependencies:** `rtsp-thread-pool.h`, GStreamer miniobject/refcount semantics.
- **Integration role:** Protects shared execution substrate used by server/media/session operations.
- **Risks:** Refcount expectations are precise and could break with internal ownership model changes even if functionality still works.
- **Study notes:** Helpful for expected default `max-threads` behavior and “0 disables acquisition” semantics.

## `sources/multimedia/gstreamer/subprojects/gst-rtsp-server/tests/check/gst/token.c`
- **Purpose:** Tests `GstRTSPToken` creation, permission checks, copy/ref behavior, writable-vs-readonly structure access, and setter/getter convenience APIs.
- **Important symbols/configuration:** `test_token`; fields like `"role"`, `"permission1..4"`; `ASSERT_CRITICAL` around writable access when token is shared.
- **Dependencies:** `rtsp-token.h`, GStreamer miniobject mutability rules, `GstStructure`.
- **Integration role:** Validates auth/authorization token data container semantics used by RTSP auth layers.
- **Risks:** Relies on critical warning behavior for non-writable token mutation path; logging/assert policy changes could affect test outcomes.
- **Study notes:** Good canonical example of token mutability contract: writable only when uniquely referenced, otherwise read-only.

