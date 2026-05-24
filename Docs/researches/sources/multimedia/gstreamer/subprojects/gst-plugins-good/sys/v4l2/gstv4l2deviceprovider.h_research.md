# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2deviceprovider.h

Source group: `group-025047-f2aa4fb260f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/README`
- **Purpose:** High-level design note for V4L2 plugin family: one common `v4l2element` base with `v4l2src`/`v4l2sink` children.
- **Important symbols/config:** Conceptual split between compressed/uncompressed modes handled internally via caps negotiation.
- **Dependencies:** V4L2 kernel API docs and `videodev2.h`.
- **Integration role:** Historical architectural contract for this subtree.
- **Risks / study notes:** Explicitly says V4L1 and V4L2 properties are not fully compatible; migration logic must not assume property parity.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2.c`
- **Purpose:** Plugin entrypoint and registration for V4L2 elements/device provider; optional runtime probing of mem2mem codecs.
- **Important symbols/config:** `plugin_init()`, `gst_plugin_add_dependency()` on `/dev/video*`, `GST_V4L2_ENABLE_PROBE`, `gst_v4l2_probe_and_register()`.
- **Dependencies:** GStreamer plugin API, `ext/videodev2.h`, many encoder/decoder registration units.
- **Integration role:** Central registry glue for static (`v4l2src`, `v4l2sink`, `v4l2radio`, provider) and dynamic per-device codec elements.
- **Risks / study notes:** Dynamic probe path relies on driver-reported caps and can skip devices with empty caps; misreporting drivers affect element availability.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2allocator.c`
- **Purpose:** Custom allocator managing V4L2 buffers across MMAP/USERPTR/DMABUF modes.
- **Important symbols/config:** `GstV4l2Memory`, `GstV4l2MemoryGroup`, lifecycle (`start/stop/orphan/flush`), queue ops (`qbuf/dqbuf`), import/export for dmabuf/userptr.
- **Dependencies:** V4L2 ioctls (`REQBUFS/CREATE_BUFS/QUERYBUF/QBUF/DQBUF/EXPBUF`), `gstdmabuf`, atomic queue, `GstV4l2Object`.
- **Integration role:** Memory backend used by V4L2 buffer pool; enforces buffer ownership/state and driver interaction.
- **Risks / study notes:** Heavy driver-bug handling indicates fragile kernel-driver interoperability; orphaned-buffers path is critical for safe teardown/reconfig.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2allocator.h`
- **Purpose:** Public allocator API/types/flags for V4L2 memory handling.
- **Important symbols/config:** allocator flags (`*_REQBUFS`, `*_CREATE_BUFS`, orphan support), `GstV4l2Return`, structs for memory/group/allocator.
- **Dependencies:** `videodev2.h`, GStreamer core and atomic queue.
- **Integration role:** Contract consumed by buffer pool and V4L2 object code.
- **Risks / study notes:** `pending_queue` exists in struct but not used in shown C file (potential legacy/dead field); several macros are bitflag-sensitive and easy to misuse.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2av1codec.c`
- **Purpose:** AV1 codec mapping between V4L2 profile/level controls and caps strings.
- **Important symbols/config:** `v4l2_profile_*`, `v4l2_level_*`, singleton `gst_v4l2_av1_get_codec()`.
- **Dependencies:** `ext/v4l2-controls.h`, generic `GstV4l2Codec`.
- **Integration role:** Plugged into AV1-capable encoder/decoder registration to probe/control profile+level.
- **Risks / study notes:** Apparent mapping bugs: `"2.1"` duplicated where `"2.2"` expected, `"3.2"` duplicated where `"3.3"` expected; can mis-negotiate level controls.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2av1codec.h`
- **Purpose:** Declares AV1 codec descriptor accessor.
- **Important symbols/config:** `gst_v4l2_av1_get_codec()`.
- **Dependencies:** `gstv4l2codec.h`.
- **Integration role:** Lightweight API surface for AV1 control mappings.
- **Risks / study notes:** No extra guards beyond codec singleton; behavior entirely depends on `.c` mapping correctness.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2bufferpool.c`
- **Purpose:** V4L2-specific `GstBufferPool` implementation managing queue/dequeue, streaming state, import/copy paths, and resolution-change handling.
- **Important symbols/config:** buffer state machine (`FREE/OUTSTANDING/QUEUED`), `copy_threshold`, `other_pool`, `streamon/streamoff`, custom flow returns (`LAST_BUFFER`, `CORRUPTED_BUFFER`, `RESOLUTION_CHANGE`).
- **Dependencies:** `gstv4l2allocator`, `gstv4l2object`, video meta/frame APIs, dmabuf allocator, poll/event handling.
- **Integration role:** Core runtime data plane between GStreamer scheduling and V4L2 kernel queues for both capture and output.
- **Risks / study notes:** Complex concurrency/state transitions (atomic flags + object locks + conditions); highest-risk area for deadlocks, leaks, or stale queued buffers during stop/orphan/flush.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2bufferpool.h`
- **Purpose:** Buffer pool type definitions, struct layout, and exported APIs.
- **Important symbols/config:** custom flow codes, pool fields (`num_queued`, `buffer_state[]`, `copy_threshold`, `have_dma_drm_caps`).
- **Dependencies:** `gstv4l2object.h`, `gstv4l2allocator.h`.
- **Integration role:** Shared contract for elements using V4L2 pool operations.
- **Risks / study notes:** Struct is state-dense and not opaque; ABI/field-order sensitivity for internal consumers.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2codec.c`
- **Purpose:** Generic helpers to probe supported profile/level menus through V4L2 controls.
- **Important symbols/config:** `gst_v4l2_codec_probe_profiles()`, `gst_v4l2_codec_probe_levels()`.
- **Dependencies:** `VIDIOC_QUERYCTRL/QUERYMENU`, codec-specific mapping callbacks in `GstV4l2Codec`.
- **Integration role:** Shared probing utility used by codec-specific wrappers (H264/H265/MPEG4/etc.).
- **Risks / study notes:** Level probing assumes contiguous support from min..max once highest level exists; may over-advertise on non-contiguous drivers.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2codec.h`
- **Purpose:** Defines generic codec control mapping interface.
- **Important symbols/config:** `GstV4l2Codec` function pointers (`profile/level to/from string`, optional `calculate_level`).
- **Dependencies:** GLib/GObject and `gst/video/video.h`.
- **Integration role:** Abstraction layer decoupling codec-specific enums from shared V4L2 enc/dec logic.
- **Risks / study notes:** Null function pointers are possible (`calculate_level` optional), so callers must branch safely.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2colorbalance.c`
- **Purpose:** Implements color-balance channel list/get/set against V4L2 attributes.
- **Important symbols/config:** `GstV4l2ColorBalanceChannel`, channel containment check, get/set wrappers.
- **Dependencies:** `gstv4l2object` attribute helpers and `GstColorBalance` API.
- **Integration role:** Provides hardware color controls to elements exposing color-balance interface.
- **Risks / study notes:** Runtime guard relies on channel membership in `v4l2object->colors`; stale channel lists would break control calls.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2colorbalance.h`
- **Purpose:** Declares color-balance channel type and helpers; includes macro to wire interface vfuncs.
- **Important symbols/config:** `GST_IMPLEMENT_V4L2_COLOR_BALANCE_METHODS(...)`.
- **Dependencies:** `gst/video/colorbalance.h`, `gstv4l2object.h`.
- **Integration role:** Reusable glue for elements implementing `GstColorBalance`.
- **Risks / study notes:** Macro-generated code assumes instance field `v4l2object`; type mismatches surface only at compile/use sites.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2deviceprovider.c`
- **Purpose:** Device discovery and (optionally) hotplug monitoring for V4L2 source/sink devices.
- **Important symbols/config:** `gst_v4l2_device_provider_probe_device()`, GUdev thread path (`start/stop`, `uevent_cb`), `GstV4l2Device` class.
- **Dependencies:** `gstv4l2object`, `v4l2-utils`, optional `gudev`.
- **Integration role:** Supplies `GstDevice` objects to application/device-monitor APIs and creates matching `v4l2src`/`v4l2sink` elements.
- **Risks / study notes:** Deliberately excludes touch and mixed capture+output M2M nodes; monitor thread/context lifecycle must stay lock-safe.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2deviceprovider.h`
- **Purpose:** Type declarations for device provider and device wrapper.
- **Important symbols/config:** `GstV4l2DeviceProvider`, `GstV4l2Device`, `GstV4l2DeviceType`.
- **Dependencies:** GStreamer core, optional GUdev.
- **Integration role:** Header contract for provider/device class usage and registration.
- **Risks / study notes:** Casting macro for provider class references `GST_TYPE_DEVICE_PROVIDER` in cast target macro; review for consistency with other type macros.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2element.c`
- **Purpose:** One-time global init for V4L2 debug category and i18n domain.
- **Important symbols/config:** global `GST_DEBUG_CATEGORY (v4l2_debug)`, `v4l2_element_init()`.
- **Dependencies:** GStreamer debug subsystem, optional NLS.
- **Integration role:** Shared initialization used by plugin init/probe paths.
- **Risks / study notes:** Minimal risk; correctness depends on being called before v4l2 debug logging paths.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2elements.h`
- **Purpose:** Declares shared init function and static register declarations for core elements/provider.
- **Important symbols/config:** `GST_ELEMENT_REGISTER_DECLARE(...)`, `GST_DEVICE_PROVIDER_REGISTER_DECLARE(...)`.
- **Dependencies:** GStreamer registration macros.
- **Integration role:** Bridge header used by plugin entrypoint and element modules.
- **Risks / study notes:** Registry wiring errors here would break plugin feature exposure broadly.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2fwhtenc.c`
- **Purpose:** FWHT encoder element class shell and registration/probing helpers.
- **Important symbols/config:** `src_template_caps = video/x-fwht`, `baseclass->codec_name = "FWHT"`, `gst_v4l2_is_fwht_enc()`.
- **Dependencies:** `gstv4l2videoenc` base, generic V4L2 object/caps helpers.
- **Integration role:** Dynamically instantiated hardware FWHT encoder wrapper.
- **Risks / study notes:** Properties are TODO stubs; functionality relies almost entirely on base class behavior and device controls.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2fwhtenc.h`
- **Purpose:** FWHT encoder type/registration declarations.
- **Important symbols/config:** `gst_v4l2_fwht_enc_register()`, `gst_v4l2_is_fwht_enc()`.
- **Dependencies:** `gstv4l2videoenc.h`.
- **Integration role:** Compile-time contract for FWHT encoder module.
- **Risks / study notes:** Macro `GST_IS_V4L2_FWHT_ENC_CLASS` uses `klass` token but macro parameter is `obj` (likely typo).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2h263enc.c`
- **Purpose:** H.263 encoder element shell and registration/probing.
- **Important symbols/config:** `src_template_caps` for `video/x-h263, variant=itu`, `gst_v4l2_is_h263_enc()`.
- **Dependencies:** `gstv4l2videoenc` infrastructure.
- **Integration role:** Adds H.263 V4L2 mem2mem encoder when caps match.
- **Risks / study notes:** Properties/control mapping are TODO; limited codec-specific tuning surfaced.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2h263enc.h`
- **Purpose:** H.263 encoder type and registration declarations.
- **Important symbols/config:** `gst_v4l2_h263_enc_register()`.
- **Dependencies:** `gstv4l2videoenc.h`.
- **Integration role:** Header glue for H.263 encoder module.
- **Risks / study notes:** Same macro typo pattern in `GST_IS_V4L2_H263_ENC_CLASS` (`klass` vs param).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2h264codec.c`
- **Purpose:** H.264 profile/level mapping and optional level auto-calculation by video constraints.
- **Important symbols/config:** extensive `profile/level` string mappings, `v4l2_h264_calculate_level()`, singleton `gst_v4l2_h264_get_codec()`.
- **Dependencies:** `ext/v4l2-controls.h`, `gst_codec_utils_h264_get_level_limits()` from pbutils.
- **Integration role:** Supplies control negotiation for H.264 encoders/decoders.
- **Risks / study notes:** Unknown profiles fallback to warnings; level calculator defaults some unknown profiles to High profile_idc, which may over-approximate.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2h264codec.h`
- **Purpose:** Declares H.264 codec descriptor accessor.
- **Important symbols/config:** `gst_v4l2_h264_get_codec()`.
- **Dependencies:** generic codec API header.
- **Integration role:** Simple API for H.264 control mapping reuse.
- **Risks / study notes:** None beyond `.c` mapping correctness.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2h264enc.c`
- **Purpose:** H.264 encoder element class shell with codec registration hook.
- **Important symbols/config:** src caps `video/x-h264` byte-stream/au, `baseclass->codec_name = "H264"`, register uses `gst_v4l2_h264_get_codec()`.
- **Dependencies:** `gstv4l2videoenc`, H.264 codec mapping unit.
- **Integration role:** Hardware encoder element exposed as dynamic feature per device.
- **Risks / study notes:** Many codec controls listed but TODO; currently thin wrapper.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2h264enc.h`
- **Purpose:** H.264 encoder type and register declarations.
- **Important symbols/config:** register signature includes `video_fd` for control probing.
- **Dependencies:** `gstv4l2videoenc.h`.
- **Integration role:** Cross-module declaration for H.264 encoder integration.
- **Risks / study notes:** Same class-macro token typo pattern (`klass` mismatch).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2h265codec.c`
- **Purpose:** H.265/HEVC profile and level mapping to V4L2 control enums.
- **Important symbols/config:** mapping helpers + singleton `gst_v4l2_h265_get_codec()`.
- **Dependencies:** `ext/v4l2-controls.h`, generic codec abstraction.
- **Integration role:** Control negotiation layer for H.265 codec elements.
- **Risks / study notes:** No level auto-calculation callback here, so negotiation relies on probed menus/defaults only.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2h265codec.h`
- **Purpose:** Declares HEVC codec descriptor accessor.
- **Important symbols/config:** `gst_v4l2_h265_get_codec()`.
- **Dependencies:** `gstv4l2codec.h`.
- **Integration role:** Shared include for HEVC encoder module.
- **Risks / study notes:** Low complexity.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2h265enc.c`
- **Purpose:** H.265 encoder element shell and registration.
- **Important symbols/config:** src caps `video/x-h265` byte-stream/au, codec name `H265`.
- **Dependencies:** `gstv4l2videoenc`, HEVC codec mapping unit.
- **Integration role:** Dynamic hardware HEVC encoder exposure.
- **Risks / study notes:** TODO codec controls; behavior concentrated in shared base class.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2h265enc.h`
- **Purpose:** H.265 encoder type/registration declarations.
- **Important symbols/config:** register function includes `video_fd`.
- **Dependencies:** `gstv4l2videoenc.h`.
- **Integration role:** Build-time interface for H.265 encoder module.
- **Risks / study notes:** Same macro typo risk in `GST_IS_V4L2_H265_ENC_CLASS`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2jpegenc.c`
- **Purpose:** JPEG encoder element shell and probing/registration.
- **Important symbols/config:** `src_template_caps = image/jpeg`, codec name `JPEG`.
- **Dependencies:** `gstv4l2videoenc`.
- **Integration role:** Hardware JPEG encode path for matching mem2mem devices.
- **Risks / study notes:** Properties TODO; limited direct configuration knobs exposed in this file.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2jpegenc.h`
- **Purpose:** JPEG encoder type and registration declarations.
- **Important symbols/config:** `gst_v4l2_jpeg_enc_register()`.
- **Dependencies:** `gstv4l2videoenc.h`.
- **Integration role:** Interface glue for JPEG encoder unit.
- **Risks / study notes:** Same macro typo pattern in class-check macro.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2mpeg2codec.c`
- **Purpose:** MPEG-2 profile/level mapping between strings and V4L2 controls.
- **Important symbols/config:** `gst_v4l2_mpeg2_get_codec()` singleton.
- **Dependencies:** `ext/v4l2-controls.h`, generic codec interface.
- **Integration role:** Reusable control mapping for MPEG-2 capable elements.
- **Risks / study notes:** Straight mapping only; unsupported strings just warn and return `-1`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2mpeg2codec.h`
- **Purpose:** Declares MPEG-2 codec descriptor accessor.
- **Important symbols/config:** `gst_v4l2_mpeg2_get_codec()`.
- **Dependencies:** `gstv4l2codec.h`.
- **Integration role:** Small header-level integration point.
- **Risks / study notes:** None notable.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2mpeg4codec.c`
- **Purpose:** MPEG-4 Part 2 profile/level string<->V4L2 control mapping.
- **Important symbols/config:** `gst_v4l2_mpeg4_get_codec()` singleton and mapping helpers.
- **Dependencies:** `ext/v4l2-controls.h`, codec abstraction.
- **Integration role:** Control negotiation backend for MPEG4 encoder.
- **Risks / study notes:** Mapping-driven; robustness depends on drivers exposing compatible menu indexes.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2mpeg4codec.h`
- **Purpose:** Declares MPEG-4 codec descriptor getter.
- **Important symbols/config:** `gst_v4l2_mpeg4_get_codec()`.
- **Dependencies:** generic codec header.
- **Integration role:** Shared declaration for encoder registration.
- **Risks / study notes:** Minimal.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2mpeg4enc.c`
- **Purpose:** MPEG-4 encoder element shell and registration/probing.
- **Important symbols/config:** src caps `video/mpeg, mpegversion=4`, codec name `MPEG4`, register uses `gst_v4l2_mpeg4_get_codec()`.
- **Dependencies:** `gstv4l2videoenc`, MPEG-4 codec mapping.
- **Integration role:** Dynamic hardware MPEG-4 encoder exposure.
- **Risks / study notes:** Property/control TODOs mean limited element-level tuning here.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/v4l2/gstv4l2mpeg4enc.h`
- **Purpose:** MPEG-4 encoder type and registration declarations.
- **Important symbols/config:** `gst_v4l2_mpeg4_enc_register(...)`.
- **Dependencies:** `gstv4l2videoenc.h`.
- **Integration role:** Cross-file API for MPEG-4 encoder registration.
- **Risks / study notes:** Same class-macro typo pattern (`GST_IS_V4L2_MPEG4_ENC_CLASS` uses `klass` token mismatch).

