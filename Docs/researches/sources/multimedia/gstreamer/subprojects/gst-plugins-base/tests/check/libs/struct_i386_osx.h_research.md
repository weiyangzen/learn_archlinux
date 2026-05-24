# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/struct_i386_osx.h

Source group: `group-024842-edc2c48b8e68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [rtsp.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/rtsp.c)
- **Purpose:** Unit coverage for RTSP core helpers: URL parsing/formatting, range parsing/conversion, message header APIs, and auth-credential parsing/boxing.
- **Important symbols/config:** `gst_rtsp_url_parse`, `gst_rtsp_url_get_request_uri(_with_control)`, `gst_rtsp_url_decode_path_components`; `gst_rtsp_range_parse/get_times/to_string/convert_units`; `gst_rtsp_message_*header*`; `gst_rtsp_message_parse_auth_credentials`; `GST_CHECK_MAIN(rtsp)`.
- **Dependencies:** `gst/check/gstcheck.h`, `gst/rtsp/rtsp.h`, GLib string/memory helpers.
- **Integration role:** Guards RTSP text protocol compliance and round-trip stability relied on by RTSP client/server code and higher-level streaming elements.
- **Risks:** Tests lock in exact string normalization and some floating-point/timestamp expectations; behavior may shift with parser canonicalization changes.
- **Study notes:** Good edge-case coverage (empty user/pass, `%2F` vs `%00`, mixed auth syntax, case-insensitive header lookup, unit conversion round-trips).

### [rtspconnection.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/rtspconnection.c)
- **Purpose:** Validates `GstRTSPConnection` transport behavior over real sockets, including HTTP tunneling, watch callbacks, send/receive semantics, polling, backlog handling, and content-length limits.
- **Important symbols/config:** `ServiceData`, `create_connection()`, `GstRTSPWatchFuncs watch_funcs`; tunnel callbacks (`tunnel_get/post/lost`, `closed`, `message_sent`); `gst_rtsp_connection_do_tunnel`, `gst_rtsp_watch_set_send_backlog`, `gst_rtsp_connection_set_content_length_limit`.
- **Dependencies:** `gst/rtsp/gstrtspconnection.h`, GIO sockets/services/streams, GLib threading (`GThread`, `GMutex`, `GCond`).
- **Integration role:** Exercises realistic connection lifecycle paths that pure parser tests miss, especially tunnel reconnect and event-driven watch behavior.
- **Risks:** Callback counters are global and assume test isolation by harness behavior; timing/iteration-based waits can be flaky under stressed CI environments.
- **Study notes:** Strong regression coverage for reconnection order (`GET` first vs `POST` first), header preservation, and defensive parsing (`ENOMEM`/`EPARSE` on malformed content length).

### [sdp.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/sdp.c)
- **Purpose:** Tests SDP message/media manipulation and SDP↔caps conversion for RTP-related attributes.
- **Important symbols/config:** Fixture SDP blobs (`sdp`, `h264_sdp`, `sdp_rtcp_fb`, `sdp_extmap`, `sdp_fmtp`); `gst_sdp_media_get_caps_from_media`, `gst_sdp_media_set_media_from_caps`, `gst_sdp_media_attributes_to_caps`; boxed/copy/replace/remove media tests.
- **Dependencies:** `gst/sdp/gstsdpmessage.h`, `gst/pbutils/pbutils.h` (H264 profile/level helpers), GStreamer caps APIs.
- **Integration role:** Protects negotiation correctness for WebRTC/RTP pipelines (rtcp-fb, extmap, rid/simulcast, fmtp/FEC mappings).
- **Risks:** Many assertions depend on exact attribute formatting/order in caps/SDP text; parser normalization changes can trigger brittle failures.
- **Study notes:** Includes explicit bug-regression tests (`const` mutation bug, multiple `rid` handling) and profile-level-id round-trip validation.

### [struct_aarch64.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/struct_aarch64.h)
- **Purpose:** Architecture baseline table for ABI size checks on aarch64.
- **Important symbols/config:** `GstCheckABIStruct list[]` entries of `{type_name, sizeof(type), expected_size}`; optional GL section gated by `TEST_GST_GL_ABI_CHECK` and platform macros.
- **Dependencies:** Compile-time visibility of many public structs across app/audio/video/rtp/rtsp/sdp/tag (and GL optionally).
- **Integration role:** Detects accidental ABI/layout drift in public structs.
- **Risks:** Stale expected sizes after intentional ABI changes or toolchain/packing differences; requires synchronized updates.

### [struct_arm.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/struct_arm.h)
- **Purpose:** ABI size baseline for 32-bit ARM.
- **Important symbols/config:** Same `list[]` schema; includes optional GL block with platform feature guards.
- **Dependencies:** Same broad public-struct surface as other ABI tables.
- **Integration role:** 32-bit ABI regression sentinel where padding/alignment differs materially from 64-bit targets.
- **Risks:** High maintenance overhead; easy to desync from actual struct evolution.

### [struct_i386.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/struct_i386.h)
- **Purpose:** ABI size baseline for Linux/ELF i386.
- **Important symbols/config:** `list[]` with 32-bit expected sizes; optional GL ABI checks enabled under `TEST_GST_GL_ABI_CHECK`.
- **Dependencies:** Same public API struct set.
- **Integration role:** Prevents unnoticed ABI breaks on legacy 32-bit x86 builds.
- **Risks:** Struct-size differences vs other 32-bit targets (e.g., macOS i386) mean copy/paste mistakes are easy.

### [struct_i386_osx.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/struct_i386_osx.h)
- **Purpose:** ABI size baseline for i386 on macOS.
- **Important symbols/config:** `list[]` values differ from generic i386 in multiple classes/instances due to platform ABI; no GL block in this file.
- **Dependencies:** Core public struct definitions.
- **Integration role:** Captures Darwin-specific layout expectations for historical/compatibility builds.
- **Risks:** Platform-specific table can silently rot if rarely exercised in CI.

### [struct_ppc32.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/struct_ppc32.h)
- **Purpose:** ABI size baseline for 32-bit PowerPC.
- **Important symbols/config:** Standard `list[]`; GL checks are explicitly disabled with `#if 0 /* FIXME */`.
- **Dependencies:** Same core struct surface; GL structs present only as commented-out block.
- **Integration role:** Maintains ABI confidence on PPC32 while acknowledging incomplete GL ABI coverage.
- **Risks:** Disabled GL section means potential GL ABI regressions on PPC32 are currently untested.

### [struct_ppc64.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/struct_ppc64.h)
- **Purpose:** ABI size baseline for 64-bit PowerPC.
- **Important symbols/config:** 64-bit `list[]` largely aligned with other 64-bit tables; GL checks disabled via `#if 0 /* FIXME */`.
- **Dependencies:** Core public structs; GL entries retained but inactive.
- **Integration role:** ABI guard for PPC64 core libs, with known gap for GL ABI validation.
- **Risks:** Inactive GL checks can hide PPC64-specific GL layout regressions.

### [struct_x86_64.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/struct_x86_64.h)
- **Purpose:** ABI size baseline for x86_64.
- **Important symbols/config:** `list[]` with expected 64-bit sizes; full optional GL ABI matrix under compile-time feature guards.
- **Dependencies:** Wide public struct set across plugins-base and optional GL stack.
- **Integration role:** Primary ABI canary for mainstream 64-bit Linux targets.
- **Risks:** Any ABI-affecting change requires synchronized table update; otherwise false-positive failures block merges.

### [tag.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/check/libs/tag.c)
- **Purpose:** Comprehensive tests for tag parsing/mapping/serialization across Vorbis comments, ID3v1/v2, XMP, EXIF, language, and license utilities.
- **Important symbols/config:** Assertion macros (`ASSERT_TAG_LIST_HAS_*`), helpers (`parse_id3v2_tag_from_data`, XMP/EXIF round-trip helpers), env/config controls (`GST_ID3V1_TAG_ENCODING`, `GST_TAG_LICENSE_TRANSLATIONS_LANG`, `ENABLE_NLS`, `GST_TEST_FILES_PATH`).
- **Dependencies:** `gst/tag/tag.h`, `gst/base/gstbytewriter.h`, locale/env handling, GStreamer buffer/map/sample/taglist APIs.
- **Integration role:** Verifies metadata interoperability and round-trip fidelity across major standards used by muxers/demuxers and applications.
- **Risks:** Large monolithic suite with locale/env/file dependencies can be brittle; translation-dependent assertions vary with NLS availability.
- **Study notes:** Strong edge-case depth: strict vs non-strict extended comments, ReplayGain locale decimal parsing, ID3 extended headers/UTF-16 BOM, private ID3 frame extraction, XMP footer compatibility, EXIF endian + APP1 + merged flash semantics.

