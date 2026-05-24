# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camconditionalaccess.c

Source group: `group-024562-2af78820aca1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/AUTHORS`
- **Purpose:** Attribution for original DVB/CAM contributors.
- **Important symbols/config:** None.
- **Dependencies:** None.
- **Integration role:** Project metadata only.
- **Risks / study notes:** Keep in sync with historical ownership; no runtime impact.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/cam.c`
- **Purpose:** Initializes a shared GStreamer debug category for CAM code (`dvbcam`).
- **Important symbols/config:** `cam_debug_cat`, `cam_init()`.
- **Dependencies:** `gst/gst.h` via `cam.h`.
- **Integration role:** Must run before CAM-layer logging.
- **Risks / study notes:** Minimal; only logging bootstrap.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/cam.h`
- **Purpose:** Common CAM debug/category header.
- **Important symbols/config:** `GST_DEBUG_CATEGORY_EXTERN(cam_debug_cat)`, `cam_init()`.
- **Dependencies:** GStreamer core headers.
- **Integration role:** Included by all CAM stack units for shared logging.
- **Risks / study notes:** No state other than debug category symbol.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camapplication.c`
- **Purpose:** EN50221 Application Layer router between session layer and resource applications.
- **Important symbols/config:** `CamAL`, `CamALApplication`, resource-id hash/version handling, APDU tags, callback bridge (`open_session_request_cb`, `session_data_cb`, etc.).
- **Dependencies:** GLib containers, session layer (`CamSL`), cam length-field utils.
- **Integration role:** Central dispatch for Resource Manager / Application Info / Conditional Access apps.
- **Risks / study notes:** APDU length validation looks suspicious (`length != size - 4` ignores variable length-field size); app session list lifecycle is manual and needs careful matching on open/close.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camapplication.h`
- **Purpose:** Public API/types for CAM application layer.
- **Important symbols/config:** Resource ID macros (`CLASS/TYPE/VERSION`), standard IDs (`CAM_AL_RESOURCE_MANAGER_ID`, etc.), app vtable.
- **Dependencies:** `cam.h`, `camsession.h`.
- **Integration role:** Contract for pluggable CAM resources.
- **Risks / study notes:** Public/private resource-id hashing behavior is subtle; version masking affects lookup semantics.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camapplicationinfo.c`
- **Purpose:** Implements EN50221 Application Info resource.
- **Important symbols/config:** Sends `TAG_APPLICATION_INFO_ENQUIRY` on session open; handles `TAG_APPLICATION_INFO_REPLY`.
- **Dependencies:** Application layer helpers and GLib memory routines.
- **Integration role:** Negotiates/menu-info query from CAM module.
- **Risks / study notes:** Reply parser accesses fixed offsets without explicit `length` guards; currently mostly debug/log oriented.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camapplicationinfo.h`
- **Purpose:** Type wrapper for Application Info resource.
- **Important symbols/config:** `CamApplicationInfo` embeds `CamALApplication`.
- **Dependencies:** `camapplication.h`.
- **Integration role:** Instantiated by `cam_device_open()`.
- **Risks / study notes:** Thin wrapper; behavior lives in `.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camconditionalaccess.c`
- **Purpose:** Implements EN50221 Conditional Access (CA) resource and CA_PMT messaging.
- **Important symbols/config:** `cam_conditional_access_set_pmt()`, `send_ca_pmt()`, `ready` flag set after CA info reply.
- **Dependencies:** CAM utils (`cam_build_ca_pmt`), application/session layers, MPEG-TS PMT types.
- **Integration role:** Sends PMT authorization info to all active CAM sessions; receives CA replies.
- **Risks / study notes:** Multiple parsers assume minimally valid payload lengths; write errors per session are logged but overall return is still `CAM_RETURN_OK`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camconditionalaccess.h`
- **Purpose:** Declares CA app type and PMT list-management flags.
- **Important symbols/config:** `CamConditionalAccessPmtFlag` enum (`FIRST/LAST/ONLY/UPDATE`, etc.).
- **Dependencies:** `camapplication.h`.
- **Integration role:** Interface used by `camdevice` and `dvbbasebin`.
- **Risks / study notes:** `ready` is a simple boolean; no richer readiness/error state.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camdevice.c`
- **Purpose:** High-level hardware CAM device orchestration (`/dev/dvb/.../ca0`).
- **Important symbols/config:** `cam_device_open/close/poll/ready/set_pmt`, stack creation order TL→SL→AL→apps.
- **Dependencies:** Linux DVB CA ioctls, CAM transport/session/application/resource modules.
- **Integration role:** Main entrypoint for CAM in `dvbbasebin` task loop.
- **Risks / study notes:** `CA_RESET` ioctl result is ignored; fd cleanup uses truthy checks (`if (fd)`) instead of `>=0`; open path can block/retry.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camdevice.h`
- **Purpose:** Declares `CamDevice` aggregate and public API.
- **Important symbols/config:** `CamDeviceState`, embedded pointers to TL/SL/AL and built-in apps.
- **Dependencies:** All CAM layer headers.
- **Integration role:** Single object exposing CAM lifecycle to upper code.
- **Risks / study notes:** Object keeps many internal pointers public in struct; invariants rely on call discipline.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camresourcemanager.c`
- **Purpose:** Implements EN50221 Resource Manager handshake/profile exchange.
- **Important symbols/config:** `TAG_PROFILE_ENQUIRY/REPLY/CHANGE`, `send_profile_reply()` collects AL resource IDs.
- **Dependencies:** Application layer and GLib list/hash helpers.
- **Integration role:** First-stage capability negotiation among CAM resources.
- **Risks / study notes:** `data_impl()` ignores sub-call return values (commented FIXME); profile parsing is stubbed.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camresourcemanager.h`
- **Purpose:** Type wrapper for Resource Manager app.
- **Important symbols/config:** `CamResourceManager` embedding.
- **Dependencies:** `camapplication.h`.
- **Integration role:** Installed by `cam_device_open()`.
- **Risks / study notes:** Minimal header; behavior concentrated in implementation.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camsession.c`
- **Purpose:** EN50221 Session Layer state machine over transport connections.
- **Important symbols/config:** SPDU tags, `CamSLSessionState`, create/open/close/session-data handlers.
- **Dependencies:** Transport layer and GLib hash tables.
- **Integration role:** Multiplexes resource sessions, forwards APDU payloads to AL.
- **Risks / study notes:** `send_close_session_response()` writes open-session tag constant (likely protocol bug); session creation path and hash registration should be re-checked; several fixed-size SPDU assumptions.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camsession.h`
- **Purpose:** Session layer API/types and callback contract.
- **Important symbols/config:** `CamSL`, `CamSLSession`, resource status enum, write/close/create APIs.
- **Dependencies:** `camtransport.h`, common CAM header.
- **Integration role:** Boundary between TPDU transport and APDU application layer.
- **Risks / study notes:** API typo in prototype (`buffe`) indicates low-level churn; validate callsites carefully.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camswclient.c`
- **Purpose:** Unix-socket softcam client that sends CA_PMT APDUs.
- **Important symbols/config:** `cam_sw_client_open/close`, `cam_sw_client_set_pmt/update_pmt`.
- **Dependencies:** POSIX sockets, CAM utility PMT builder.
- **Integration role:** Alternative to hardware CAM path.
- **Risks / study notes:** Socket fd cleanup also uses truthy check; no reconnect/backoff; write is single-shot with warning only.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camswclient.h`
- **Purpose:** Public API/state struct for softcam client.
- **Important symbols/config:** `CamSwClientState`, socket path/fd fields.
- **Dependencies:** GLib + CAM utils.
- **Integration role:** External hook for software CAM integrations.
- **Risks / study notes:** Struct exposes internals; lifecycle misuse can leak fds.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camtransport.c`
- **Purpose:** EN50221 Transport Layer TPDU framing, connection control, poll/read loop.
- **Important symbols/config:** TPDU tags (`TAG_CREATE_T_C`, `TAG_DATA_LAST`, etc.), `cam_tl_read_all()`, `expected_tpdus`, per-connection polling timer.
- **Dependencies:** POSIX `select/read/write`, GLib hash/list/timer, CAM length-field utils.
- **Integration role:** Bottom CAM protocol layer above `/dev/dvb/.../ca*` fd.
- **Risks / study notes:** Connection `slot` initialization should be reviewed; trailer/`TAG_SB` assumptions are strict; behavior depends heavily on `expected_tpdus` accounting.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camtransport.h`
- **Purpose:** Transport layer structs/callbacks/API.
- **Important symbols/config:** `HOST_BUFFER_SIZE=1024`, `CamTLConnectionState`, read/write/poll entry points.
- **Dependencies:** GStreamer core + CAM utils.
- **Integration role:** Shared contract for session layer and CAM device manager.
- **Risks / study notes:** Fixed host buffer may cap large frames; callbacks are optional and must be wired correctly.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camutils.c`
- **Purpose:** Utility primitives for CAM encoding/decoding and CA_PMT construction from PMT sections.
- **Important symbols/config:** `cam_calc_length_field_size`, `cam_write_length_field`, `cam_read_length_field`, `cam_build_ca_pmt`.
- **Dependencies:** GStreamer MPEG-TS data model, GLib lists/arrays.
- **Integration role:** Shared encoding layer used by transport/session/app and softcam paths.
- **Risks / study notes:** Length-field code deserves deep audit (type widths and short/long form boundaries); CA descriptor packing relies on assumptions about descriptor payload layout.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/camutils.h`
- **Purpose:** CAM utility API + common return-code taxonomy.
- **Important symbols/config:** `CamReturn` enum and `CAM_FAILED(ret)` macro.
- **Dependencies:** GLib/GStreamer/MPEGTS headers.
- **Integration role:** Error propagation contract across all CAM layers.
- **Risks / study notes:** `CAM_FAILED` is `<= CAM_RETURN_ERROR`; ensure no future positive non-OK codes.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/dvbbasebin.c`
- **Purpose:** Composite bin combining `dvbsrc + queue + tsparse`, program/PID management, optional hardware CAM descrambling.
- **Important symbols/config:** property proxying to `dvbsrc`, program/request pads, PAT/PMT callbacks, PMT list sync to CAM, tuning signal proxying.
- **Dependencies:** GStreamer core/bin/task/poll APIs, MPEG-TS sections, CAM device API, `parsechannels`.
- **Integration role:** User-facing high-level element for tuned DVB TS with program selection and CAM integration.
- **Risks / study notes:** Program selection removal is incomplete (FIXME); PMT/PID refcount updates are complex and easy to regress; CAM init may block task thread.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/dvbbasebin.h`
- **Purpose:** Public type/state for `DvbBaseBin`.
- **Important symbols/config:** embedded child elements, stream/program tables, CAM pointers, task/poll/lock, cached `program_numbers`.
- **Dependencies:** GStreamer/GLib and `camdevice.h`.
- **Integration role:** Runtime state shared across bin methods/callbacks.
- **Risks / study notes:** Large mutable state surface; concurrency expectations are implicit.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/gstdvb.c`
- **Purpose:** Plugin entrypoint registering `dvbsrc` and `dvbbasebin`.
- **Important symbols/config:** `plugin_init`, `GST_PLUGIN_DEFINE`.
- **Dependencies:** element registration helpers.
- **Integration role:** Hooks DVB elements into GStreamer plugin loader.
- **Risks / study notes:** Uses `ret |=` pattern; partial registration could still return success.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/gstdvbelement.c`
- **Purpose:** One-time element-level initialization for i18n domain binding.
- **Important symbols/config:** `dvb_element_init()`, `g_once_init_enter/leave`.
- **Dependencies:** GLib once init, gettext when enabled.
- **Integration role:** Shared init invoked by both DVB elements.
- **Risks / study notes:** Low risk; purely process-global setup.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/gstdvbelements.h`
- **Purpose:** Shared declarations for DVB plugin elements and init helper.
- **Important symbols/config:** `GST_ELEMENT_REGISTER_DECLARE(dvbsrc/dvbbasebin)`.
- **Dependencies:** GStreamer core.
- **Integration role:** Common include for plugin and element translation units.
- **Risks / study notes:** None beyond standard header hygiene.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/gstdvbsrc.c`
- **Purpose:** Core DVB source element handling frontend tuning, demux PES filter setup, and TS readout.
- **Important symbols/config:** extensive GObject properties (adapter/frontend/frequency/modulation/delsys/ISDB/DTMB/etc.), tuning signals, delsys autodetection, DiSEqC helpers, FE/DMX ioctl workflow.
- **Dependencies:** Linux DVB API (`frontend.h`, `dmx.h`, `version.h`), GStreamer base/pushsrc/poll/message APIs, GLib.
- **Integration role:** Low-level capture source used standalone or inside `dvbbasebin`; exports adapter capability info and frontend stats as element messages.
- **Risks / study notes:** Complex state machine with many ioctl paths and driver-variant behavior; parameter compatibility checks are partial (some `FIXME`); timeout/locking behavior and filter lifecycle are high-value test areas.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/gstdvbsrc.h`
- **Purpose:** Type/state definition for `GstDvbSrc`.
- **Important symbols/config:** fd fields, PID filter array, tuning parameters, DVB/ISDB/DTMB property backing fields.
- **Dependencies:** GStreamer pushsrc types.
- **Integration role:** Backs large property surface exposed by `gstdvbsrc.c`.
- **Risks / study notes:** Many mutable fields with cross-coupled semantics; correctness relies on disciplined transitions.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/dvb/meson.build`
- **Purpose:** Build wiring for DVB plugin sources/headers and feature gating.
- **Important symbols/config:** `dvb_sources`, `dvb_headers`, API guard (`DVB_API_VERSION >= 5.5`), `-DGST_USE_UNSTABLE_API`, deps (`gstmpegts`, `gstbase`), option gate `dvb`.
- **Dependencies:** Meson, C compiler, Linux DVB headers.
- **Integration role:** Controls whether `gstdvb` plugin is compiled/installed.
- **Risks / study notes:** Build hard-fails if option enabled but headers missing; API check is strict and can block older environments.

