# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/basecamerabinsrc/basecamerabinsrc-prelude.h

Source group: `group-024369-6835cf251936`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/basecamerabinsrc/basecamerabinsrc-prelude.h`
- **Purpose:** Shared prelude for the `gstbasecamerabinsrc` library, mainly for symbol visibility/export control.
- **Important symbols/configuration:** `GST_BASE_CAMERA_BIN_SRC_API` resolves to `GST_API_EXPORT` when `BUILDING_GST_BASE_CAMERA_BIN_SRC` is set, else `GST_API_IMPORT`.
- **Dependencies:** `<gst/gst.h>` for GStreamer core API macros/types.
- **Integration role:** Included by public headers so exported functions/classes get correct linkage attributes across shared-library boundaries.
- **Risks:** Build-system define mismatch (`BUILDING_GST_BASE_CAMERA_BIN_SRC`) can break symbol export/import on some platforms.
- **Study notes:** Pure ABI plumbing; no runtime behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/basecamerabinsrc/gstbasecamerasrc.c`
- **Purpose:** Implements `GstBaseCameraSrc`, an abstract `GstBin` base class for camerabin capture sources (image/video/viewfinder).
- **Important symbols/configuration:** GObject properties (`mode`, `zoom`, `max-zoom`, `ready-for-capture`, `post-previews`, `preview-caps`, `preview-filter`, `auto-start`); action signals `start-capture`/`stop-capture`; state-change hook `gst_base_camera_src_change_state`.
- **Dependencies:** `gstbasecamerasrc.h`; preview helpers from `gstcamerabinpreview.*`; GStreamer element/state APIs; GLib threading (`GMutex`).
- **Integration role:** Bridges camerabin control to subclass vfuncs (`construct_pipeline`, `setup_pipeline`, `set_mode`, `set_zoom`, `set_preview`, `start_capture`, `stop_capture`) and manages preview pipeline lifecycle with element state transitions.
- **Risks:** Concurrency-sensitive capture state (`capturing_mutex`); documented deadlock hazard if `start-capture` is triggered from `ready-for-capture` notify callback; preview pipeline creation failure aborts `NULL->READY`; filter change only valid in restrictive states.
- **Study notes:** Subclasses must provide correctly named source pads (`vidsrc`, `imgsrc`, `vfsrc`) and mandatory capture start/stop implementations.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/basecamerabinsrc/gstbasecamerasrc.h`
- **Purpose:** Public unstable API declaration for `GstBaseCameraSrc` type, fields, class vfunc contract, and helper API.
- **Important symbols/configuration:** Type macros (`GST_TYPE_BASE_CAMERA_SRC`, casts/checks), pad-name constants, preview message name (`"preview-image"`), zoom constants (`MIN_ZOOM`, `MAX_ZOOM`), exported methods (`set_mode`, `setup_zoom`, `setup_preview`, `finish_capture`, `post_preview`).
- **Dependencies:** `basecamerabinsrc-prelude.h`, `gstcamerabin-enum.h`, `gstcamerabinpreview.h`, GStreamer bin/core headers.
- **Integration role:** Defines subclass extension points and ABI layout (including `_gst_reserved`) for plugin authors integrating custom camera hardware into camerabin.
- **Risks:** Marked unstable (`GST_USE_UNSTABLE_API` warning); exposed struct fields encourage tight coupling; some macros/constants are noted as insufficiently namespaced.
- **Study notes:** Mandatory class methods are `start_capture` and `stop_capture`; others are optional hooks invoked during property/state transitions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/basecamerabinsrc/gstcamerabin-enum.c`
- **Purpose:** Registers the `GstCameraBinMode` enum as a GType.
- **Important symbols/configuration:** `gst_camerabin_mode_get_type()` with values `MODE_IMAGE` and `MODE_VIDEO`.
- **Dependencies:** `gstcamerabin-enum.h`, GLib type system (`g_enum_register_static`).
- **Integration role:** Enables `mode` property typing/introspection in `GstBaseCameraSrc`.
- **Risks:** Minimal; static lazy init is conventional in this codebase.
- **Study notes:** Type name string is `"GstCameraBin2Mode"` (historic naming).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/basecamerabinsrc/gstcamerabin-enum.h`
- **Purpose:** Declares camerabin mode enum and related type macro/function.
- **Important symbols/configuration:** `GstCameraBinMode` enum (`MODE_IMAGE=1`, `MODE_VIDEO=2`), `GST_TYPE_CAMERABIN_MODE`, default dimension/fps/zoom macros (guarded from GI scanner).
- **Dependencies:** GStreamer core headers, prelude export macro header.
- **Integration role:** Shared mode contract used by camera source class/property APIs.
- **Risks:** Unstable API and namespace FIXME notes; global default macros may collide if reused carelessly.
- **Study notes:** Header still carries legacy naming/comments (“CameraBin2”), indicating compatibility history.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/basecamerabinsrc/gstcamerabinpreview.c`
- **Purpose:** Implements internal preview conversion/posting pipeline used by camerabin/base camera src.
- **Important symbols/configuration:** `GstCameraBinPreviewPipelineData` lifecycle (`create`, `destroy`); posting (`gst_camerabin_preview_pipeline_post`); dynamic caps update (`gst_camerabin_preview_set_caps`); runtime filter swapping (`gst_camerabin_preview_set_filter`); bus error handler and appsink `new_sample` callback.
- **Dependencies:** `gstappsrc`/`gstappsink`; GStreamer bus/message/state APIs; GLib mutex/cond primitives.
- **Integration role:** Converts/passes captured samples into `"preview-image"` element messages posted on owner element’s bus, with optional custom filter insertion.
- **Risks:** Threading complexity (`processing`, cond waits, pending caps); filter replacement only allowed when pipeline is `NULL` state and idle; preview pipeline fatal errors tear down pipeline and may impact subsequent preview/caps operations.
- **Study notes:** Pipeline topology is `appsrc -> [optional filter] -> videoscale -> videoconvert -> appsink`; caps changes can be deferred while processing is in-flight.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/basecamerabinsrc/gstcamerabinpreview.h`
- **Purpose:** Declares preview pipeline data struct and helper API.
- **Important symbols/configuration:** Struct fields for pipeline elements, owner element, pending caps, processing counter, mutex/condition; exported helper prototypes.
- **Dependencies:** GStreamer core and prelude header.
- **Integration role:** Shared internal/public-unstable contract between `gstbasecamerasrc` and preview helper implementation.
- **Risks:** Exposed mutable struct increases ABI/usage fragility; unstable API warning applies.
- **Study notes:** Marked `(skip)` in doc annotation, likely to reduce GI/documentation surface for this raw struct.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/basecamerabinsrc/meson.build`
- **Purpose:** Build/install script for `gstbasecamerabinsrc` library and dependency metadata.
- **Important symbols/configuration:** Source/header lists; shared library target `gstbasecamerabinsrc-${api_version}`; compile defs `GST_USE_UNSTABLE_API`, `BUILDING_GST_BASE_CAMERA_BIN_SRC`; package name `gstreamer-bad-base-camerabinsrc-1.0`; optional GIR generation namespace `GstBadBaseCameraBin`.
- **Dependencies:** `gstapp_dep` mandatory; include dirs `configinc`, `libsinc`; Meson/GNOME GIR tooling.
- **Integration role:** Registers library in `gst_libraries`, installs headers, exports Meson dependency via `meson.override_dependency`.
- **Risks:** GIR only generated for non-static builds; consumers relying on introspection artifacts must match build mode; unstable API define is forced at compile-time.
- **Study notes:** `libs_sources` aggregation suggests this module is also wired into documentation/source indexing infrastructure.

