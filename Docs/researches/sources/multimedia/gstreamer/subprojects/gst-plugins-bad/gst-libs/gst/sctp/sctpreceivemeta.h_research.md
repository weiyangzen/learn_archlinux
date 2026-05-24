# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/sctp/sctpreceivemeta.h

Source group: `group-024408-9bc0c81623bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/sctp/meson.build`
- **Purpose**: Defines build/install/packaging for the SCTP helper library in `gst-libs`.
- **Important symbols/configuration**:
  - `sctp_sources`: `sctpreceivemeta.c`, `sctpsendmeta.c`
  - `sctp_headers`: public headers including `sctp-prelude.h`
  - Builds shared lib `gstsctp-${api_version}` with `-DBUILDING_GST_SCTP` and `G_LOG_DOMAIN="GStreamer-SCTP"`.
  - Installs headers under `gstreamer-1.0/gst/sctp`.
  - Exposes pkg-config package `gstreamer-sctp-1.0`.
  - `meson.override_dependency(pkg_name, gstsctp_dep)` allows Meson subproject dependency resolution by name.
- **Dependencies**: `gstbase_dep`, `gst_dep`, common include dirs (`configinc`, `libsinc`), version vars (`libversion`, `soversion`).
- **Integration role**: Publishes SCTP metadata helpers as a reusable GStreamer library for in-tree and external consumers.
- **Risks**:
  - ABI/version mismatch risk if `api_version/libversion/soversion` drift.
  - Export visibility depends on `BUILDING_GST_SCTP`; misconfiguration can break symbol export/import.
- **Study notes**: Trace where `gstreamer-sctp-1.0` is consumed to map runtime usage paths.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/sctp/sctp-prelude.h`
- **Purpose**: Central prelude for SCTP library symbol visibility macros.
- **Important symbols/configuration**:
  - Defines `GST_SCTP_API` as `GST_API_EXPORT` when building library, else `GST_API_IMPORT`.
  - Guarded by `BUILDING_GST_SCTP`.
- **Dependencies**: `<gst/gst.h>` for GStreamer base API visibility macros.
- **Integration role**: Included by public headers to ensure correct linkage semantics across shared library boundaries.
- **Risks**:
  - Wrong compile define (`BUILDING_GST_SCTP`) can invert export/import and cause linker errors.
  - Comment says “gst-audiobad library” (likely stale copy text), potential maintenance confusion.
- **Study notes**: Check consistency of visibility pattern with other `gst-libs` preludes.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/sctp/sctpreceivemeta.c`
- **Purpose**: Implements `GstMeta` type for SCTP receive-side metadata (`ppid`).
- **Important symbols/configuration**:
  - `gst_sctp_receive_meta_api_get_type()`: registers API type `GstSctpReceiveMetaAPI`.
  - `gst_sctp_receive_meta_get_info()`: registers concrete meta `GstSctpReceiveMeta`.
  - `gst_sctp_receive_meta_init()`: initializes `ppid = 0`.
  - `gst_sctp_receive_meta_transform()`: copies metadata during buffer transform via `gst_sctp_buffer_add_receive_meta`.
  - `gst_sctp_buffer_add_receive_meta()`: attach helper with buffer validation.
- **Dependencies**: GStreamer meta API (`gst_meta_api_type_register`, `gst_meta_register`, `gst_buffer_add_meta`), GLib one-time init helpers.
- **Integration role**: Carries SCTP PPID from source/transport handling through buffer pipeline operations.
- **Risks**:
  - No explicit free function (fine for POD fields, but easy to miss if struct expands later).
  - Transform callback ignores `type/data`; always clones metadata, which may be too broad for some transform intents.
- **Study notes**: Verify downstream elements actually read `GST_SCTP_RECEIVE_META_API_TYPE` and how `ppid` maps to protocol handling.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/sctp/sctpreceivemeta.h`
- **Purpose**: Public API for receive metadata struct/type/helpers.
- **Important symbols/configuration**:
  - `GstSctpReceiveMeta` struct: `GstMeta` + `guint32 ppid`.
  - Macros: `GST_SCTP_RECEIVE_META_API_TYPE`, `GST_SCTP_RECEIVE_META_INFO`, `gst_sctp_buffer_get_receive_meta(b)`.
  - Exported APIs annotated with `GST_SCTP_API`.
- **Dependencies**: `<gst/gst.h>`, `<gst/sctp/sctp-prelude.h>`.
- **Integration role**: Contract for elements/apps to add/read SCTP receive metadata on `GstBuffer`.
- **Risks**:
  - Getter macro does raw cast from `gst_buffer_get_meta`; callers must null-check.
  - ABI-sensitive public struct layout; changes require care.
- **Study notes**: Track all call sites of `gst_sctp_buffer_add_receive_meta` and getter macro to assess validation practices.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/sctp/sctpsendmeta.c`
- **Purpose**: Implements `GstMeta` type for SCTP send-side metadata (PPID, ordering, partial reliability policy).
- **Important symbols/configuration**:
  - `gst_sctp_send_meta_api_get_type()`: registers `GstSctpSendMetaAPI`.
  - `gst_sctp_send_meta_get_info()`: registers `GstSctpSendMeta`.
  - `gst_sctp_send_meta_init()`: defaults `ppid=0`, `ordered=TRUE`, `pr=NONE`, `pr_param=0`.
  - `gst_sctp_send_meta_transform()`: propagates all send params to transformed buffer.
  - `gst_sctp_buffer_add_send_meta()`: attach helper with validation.
- **Dependencies**: Same GStreamer/GLib meta primitives as receive meta.
- **Integration role**: Encodes SCTP transmission behavior alongside payload buffers.
- **Risks**:
  - No validation of `pr`/`pr_param` combinations in add helper.
  - Always propagating send meta across transforms may be undesirable for some pipeline branches.
- **Study notes**: Check where `pr` is interpreted and whether invalid policy/parameter combos are guarded downstream.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/sctp/sctpsendmeta.h`
- **Purpose**: Public API for send metadata enum/struct/helpers.
- **Important symbols/configuration**:
  - `GstSctpSendMetaPartiallyReliability` enum: `NONE`, `TTL`, `BUF`, `RTX`.
  - `GstSctpSendMeta` fields: `ppid`, `ordered`, `pr`, `pr_param`.
  - Macros: `GST_SCTP_SEND_META_API_TYPE`, `GST_SCTP_SEND_META_INFO`, `gst_sctp_buffer_get_send_meta(b)`.
  - Exported APIs use `GST_SCTP_API`.
- **Dependencies**: `<gst/gst.h>`, `<gst/sctp/sctp-prelude.h>`.
- **Integration role**: Stable interface for producers/filters/sinks to control SCTP send semantics per buffer.
- **Risks**:
  - Enum typo in name (`PartiallyReliability`) is API surface; hard to change later without compatibility impact.
  - Public struct is ABI contract; field changes are constrained.
- **Study notes**: Review how each enum value maps to usrsctp/socket options in actual SCTP transport elements.



