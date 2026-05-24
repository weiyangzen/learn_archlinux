# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/rtsp/gstrtsptransport.h

Source group: `group-024772-8df87c362a2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/.../rtsp/gstrtspmessage.c`
- **Purpose:** Core implementation of `GstRTSPMessage` lifecycle, header/body storage, serialization helpers, debug dump, and auth-header parsing.
- **Important symbols/config:**
  - Message constructors/parsers: `gst_rtsp_message_new_*`, `gst_rtsp_message_init_*`, `gst_rtsp_message_parse_*`.
  - Memory/state management: `gst_rtsp_message_unset`, `gst_rtsp_message_free`, `gst_rtsp_message_copy`.
  - Header APIs: `*_add_header*`, `*_take_header*`, `*_get_header*`, `*_remove_header*`, including custom-name variants.
  - Body dual-representation: raw bytes (`body`/`body_size`) vs `GstBuffer` (`body_buffer`) with conversion/steal APIs.
  - Auth parsing: `gst_rtsp_message_parse_auth_credentials`, boxed types for `GstRTSPAuthCredential` and `GstRTSPAuthParam`.
- **Dependencies:** GLib containers/strings (`GArray`, `GPtrArray`, `GString`), GStreamer buffer/utils (`GstBuffer`, `gst_util_dump_*`), RTSP defs/helpers (`gst_rtsp_*_as_text`, header lookup, status text).
- **Integration role:** Central RTSP message object used by connection/protocol code for request/response/data framing and header/body manipulation.
- **Risks/edge cases:**
  - `gst_rtsp_message_get_body()` mutates a `const` message (lazy buffer-to-bytes extraction), so API is not logically const/thread-safe.
  - `gst_rtsp_message_has_body_buffer()` uses `g_return_val_if_fail(..., GST_RTSP_EINVAL)` in a `gboolean` function; invalid input may return non-boolean semantic value.
  - `gst_rtsp_message_remove_header()` frees `value` but not `custom_key` for removed entries, unlike by-name remover; potential leak for custom-key entries.
  - Auth parser is permissive and partial (basic/digest only), so unknown schemes are silently skipped.
- **Study notes:** Ownership conventions are mixed (`add` copies, `take` steals). Most callers must pair parse/get calls with message lifetime assumptions carefully.

### `sources/.../rtsp/gstrtspmessage.h`
- **Purpose:** Public API and data layout for RTSP messages and auth credential parsing.
- **Important symbols/config:**
  - `GstRTSPMsgType` and `GstRTSPMessage` union layout.
  - Full API surface for create/init/parse/copy/free, headers, body bytes/buffer, dump.
  - Auth structs: `GstRTSPAuthCredential`, `GstRTSPAuthParam`, plus boxed-type accessors.
- **Dependencies:** `gst/gst.h`, `gstrtspdefs.h`, RTSP export macros (`GST_RTSP_API`).
- **Integration role:** ABI contract consumed by RTSP clients/servers and introspection bindings.
- **Risks:** Struct is public; external direct field access can bypass invariants expected by C helpers.
- **Study notes:** `_gst_reserved` padding shows ABI-forward-compat intent.

### `sources/.../rtsp/gstrtsprange.c`
- **Purpose:** Parse/format/convert RTSP `Range` values (`npt`, `clock`, `smpte*`) and map to/from `GstClockTime`.
- **Important symbols/config:**
  - Parsing pipeline: `gst_rtsp_range_parse` dispatches to `parse_npt_range`, `parse_utc_range`, `parse_smpte_range`.
  - Serialization: `gst_rtsp_range_to_string`, `time_to_string`, `range_to_string`.
  - Conversion: `gst_rtsp_range_get_times`, `gst_rtsp_range_convert_units`, internal `get_time`/`set_time`.
- **Dependencies:** GLib (`GDateTime`, strings), GStreamer utils (`gst_util_double_to_fraction`, scaling helpers), math (`pow`).
- **Integration role:** Normalizes time-range headers for seek/play windows and unit conversion across protocol/media timing.
- **Risks/edge cases:**
  - `parse_npt_time` uses `%2d` for hours in hh:mm:ss branch, stricter than spec’s unbounded-hour grammar.
  - Floating-point rounding corrections are hand-tuned; conversion round-trips may drift at boundaries.
  - `NOW` ranges cannot be unit-converted by design (`convert_units` returns `FALSE`).
- **Study notes:** UTC is represented as nanoseconds since year 1900 base internally for conversion API.

### `sources/.../rtsp/gstrtsprange.h`
- **Purpose:** Public definitions for RTSP time/range units and range API.
- **Important symbols/config:**
  - Enums: `GstRTSPRangeUnit`, `GstRTSPTimeType`.
  - Structs: `GstRTSPTime`, `GstRTSPTime2`, `GstRTSPTimeRange`.
  - APIs: parse/string/free/get_times/convert_units.
- **Dependencies:** GLib + GStreamer core + RTSP defs.
- **Integration role:** Shared type contract for parsing and manipulating `Range` header values.
- **Risks:** Public structs allow caller-side inconsistent combinations (`type` vs extra fields) unless validated through APIs.
- **Study notes:** `GstRTSPTime2` fields are meaningful only for specific `GstRTSPTimeType`s.

### `sources/.../rtsp/gstrtsptransport.c`
- **Purpose:** Parse and generate RTSP `Transport` header values; map transport/profile/lower-transport to media metadata.
- **Important symbols/config:**
  - Static maps: `transports[]`, `profiles[]`, `ltrans[]`.
  - Parser/serializer: `gst_rtsp_transport_parse`, `gst_rtsp_transport_as_text`.
  - Helpers: `gst_rtsp_transport_get_media_type`, `gst_rtsp_transport_get_manager`, deprecated `get_mime`.
  - Uniqueness enforcement macro: `RTSP_TRANSPORT_PARAMETER_IS_UNIQUE`.
- **Dependencies:** GLib string parsing utilities, GStreamer RTSP enums/types.
- **Integration role:** Negotiation bridge between textual RTSP transport parameters and structured runtime transport config.
- **Risks/edge cases:**
  - Parser lowercases entire input first; values like `destination=`/`source=` lose case.
  - `parse_mode` uses substring matching (`strstr`), so malformed tokens containing `play`/`record` substrings can pass.
  - Unknown parameters are only warned and ignored, potentially hiding interop issues.
- **Study notes:** Serialization preserves RFC-2326 parameter order intentionally for client compatibility quirks.

### `sources/.../rtsp/gstrtsptransport.h`
- **Purpose:** Public transport enums/struct and API for parsing/serializing transport specs.
- **Important symbols/config:**
  - Enums: `GstRTSPTransMode`, `GstRTSPProfile`, `GstRTSPLowerTrans` (flag-like values).
  - Structs: `GstRTSPRange`, `GstRTSPTransport`.
  - API: new/init/parse/as_text/get_manager/get_media_type/free.
- **Dependencies:** RTSP defs, generated enum types, export/deprecation macros.
- **Integration role:** Consumer-facing RTSP setup/session transport contract.
- **Risks:** Flag-style enums used as quasi-enums; easy for callers to create invalid combinations.
- **Study notes:** Header comments already mark profile enum design as a future cleanup candidate.

### `sources/.../rtsp/gstrtspurl.c`
- **Purpose:** Parse, copy, free, and reconstruct RTSP URLs; decode path components.
- **Important symbols/config:**
  - Scheme-to-transport map `rtsp_schemes_map` (`rtsp`, `rtspu`, `rtspt`, `rtsph`, `rtsps*` variants).
  - Core APIs: `gst_rtsp_url_parse`, `gst_rtsp_url_get_request_uri`, `gst_rtsp_url_get_request_uri_with_control`.
  - Utility: `gst_rtsp_url_decode_path_components` with percent-decoding helper.
- **Dependencies:** GLib URI helpers (`g_uri_unescape_segment`), string utilities, `gst_uri_join_strings`.
- **Integration role:** Converts external RTSP URL text into structured endpoint/auth/path info used across connection/message setup.
- **Risks/edge cases:**
  - Host/port parsing uses manual delimiters; malformed edge cases depend on strict character placement.
  - Request URI generation chooses `rtsps` if TLS bit set, but does not preserve original `rtspu/rtspt/rtsph` flavor.
  - Percent-decoder intentionally does not decode `%00`; callers must not assume full arbitrary-byte restoration.
- **Study notes:** IPv6 handling is explicit (`[addr]` required), with family set accordingly.

### `sources/.../rtsp/gstrtspurl.h`
- **Purpose:** Public RTSP URL struct/API declarations.
- **Important symbols/config:**
  - `GST_RTSP_DEFAULT_PORT` (554).
  - `GstRTSPUrl` fields: transports/family/user/pass/host/port/path/query.
  - API for parse/copy/free/URI reconstruction/path decode/port getters-setters.
  - `G_DEFINE_AUTOPTR_CLEANUP_FUNC` for RAII-style cleanup.
- **Dependencies:** GLib/GObject + RTSP defs/transport types.
- **Integration role:** Stable URL contract for RTSP clients and helpers.
- **Risks:** Public mutable struct allows bypassing parser assumptions.
- **Study notes:** `get_port` abstracts default-port fallback when stored port is `0`.

### `sources/.../rtsp/meson.build`
- **Purpose:** Build definition for `gstreamer-rtsp-1.0` library, headers, enum generation, pkg-config, GIR.
- **Important symbols/config:**
  - Source/header lists include message/range/transport/url plus connection/defs/extension.
  - `gnome.mkenums_simple` generates `gstrtsp-enumtypes.[ch]`.
  - Library flags include `-DBUILDING_GST_RTSP` and `G_LOG_DOMAIN`.
  - Dependencies: `gst_base_dep`, `gst_dep`, `gio_dep`, `libm`, plus `ws2_32` on Windows.
  - Optional introspection block (`build_gir`) sets namespace `GstRtsp`.
- **Dependencies:** Meson, GObject-introspection tooling, platform socket library on Windows.
- **Integration role:** Defines install/export surface (`install_headers`, `pkgconfig.generate`, `meson.override_dependency`).
- **Risks:** Enum generation depends on headers; API macro/export consistency must match generated outputs.
- **Study notes:** `libs_sources` aggregation suggests docs/source indexing integration in larger project build.

### `sources/.../rtsp/rtsp-prelude.h`
- **Purpose:** Export/deprecation macro prelude for the RTSP library.
- **Important symbols/config:**
  - `GST_RTSP_API` switches import/export based on `BUILDING_GST_RTSP`.
  - `GST_RTSP_DEPRECATED` / `GST_RTSP_DEPRECATED_FOR` conditionalized on `GST_DISABLE_DEPRECATED`.
- **Dependencies:** `gst/gst.h` for base visibility macros.
- **Integration role:** Shared ABI-visibility layer included by public RTSP headers and generated enum headers.
- **Risks:** Wrong compile definition (`BUILDING_GST_RTSP`) would break symbol visibility.
- **Study notes:** Keeps deprecation attributes controllable for downstream builds.

### `sources/.../rtsp/rtsp.h`
- **Purpose:** Single umbrella include for RTSP library consumers.
- **Important symbols/config:** Includes prelude + all major RTSP public headers (`gstrtsp*`, enumtypes).
- **Dependencies:** Entire RTSP public API set.
- **Integration role:** Simplifies consumer includes and ensures consistent API exposure.
- **Risks:** None in logic; primarily aggregation.
- **Study notes:** Entry-point header for external users linking against `gstreamer-rtsp-1.0`.

