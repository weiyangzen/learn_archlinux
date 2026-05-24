# Research: sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/gstinterpolationcontrolsource.h

Source group: `group-025262-4c7e8fa6fa8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/controller-prelude.h`
- **Purpose:** Export/import and deprecation prelude for `gst-controller` public headers.
- **Key symbols/config:** `GST_CONTROLLER_API` switches between `GST_API_EXPORT` and `GST_API_IMPORT` via `BUILDING_GST_CONTROLLER`; defines `GST_CONTROLLER_DEPRECATED*` macros (Since 1.28 tags).
- **Dependencies/integration:** Includes `<gst/gst.h>` and is included by all controller public headers; central ABI annotation point.
- **Risks/study notes:** Deprecation macro gating is easy to misread (`GST_DISABLE_DEPRECATED` branch changes attribute behavior); verify consistency with broader GStreamer deprecation policy when editing.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/controller.h`
- **Purpose:** Single umbrella include for controller library consumers.
- **Key symbols/config:** Pulls prelude plus all major bindings/sources (`argb`, `direct`, `proxy`, `timed`, `interpolation`, `trigger`, `lfo`).
- **Dependencies/integration:** Public entry point for C API users and GIR tooling (`--c-include=gst/controller/controller.h` in Meson).
- **Risks/study notes:** Keep this list aligned with installed headers and build scripts; missing includes here silently degrade discoverability.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/gstargbcontrolbinding.c`
- **Purpose:** Implements `GstARGBControlBinding`, mapping up to 4 control sources (A/R/G/B) to one `guint` ARGB property.
- **Key symbols/config:** GObject properties `control-source-a/r/g/b`; vfuncs `sync_values`, `get_value`, `get_value_array`, `get_g_value_array`; constructor enforces target property type `G_TYPE_UINT`.
- **Dependencies/integration:** Subclass of `GstControlBinding`; relies on `gst_control_source_get_value*`; used when channel-wise color automation is needed.
- **Risks/study notes:** Channel packing uses truncation (`(guint)(clamped*255)`) not rounding; absent channels default to A=1, RGB=0; per-call heap allocations in array paths may matter in tight loops.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/gstargbcontrolbinding.h`
- **Purpose:** Public type and constructor declaration for ARGB control binding.
- **Key symbols/config:** `GstARGBControlBinding` struct stores channel sources, cached `GValue`, `last_value`; declares `gst_argb_control_binding_new()`.
- **Dependencies/integration:** Depends on `GstControlSource`, `controller-prelude.h`; installed as public API.
- **Risks/study notes:** `GST_ARGB_CONTROL_BINDING_GET_CLASS` uses `GST_TYPE_CONTOL_SOURCE` (spelling appears wrong), a likely macro bug if referenced.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/gstdirectcontrolbinding.c`
- **Purpose:** Implements direct scalar binding from one control source to one property, with optional absolute mode.
- **Key symbols/config:** Properties `control-source` and construct-only `absolute`; conversion function tables (`convert_value`, `convert_g_value`) selected by target base GType.
- **Dependencies/integration:** Subclass of `GstControlBinding`; maps `[0..1]` into property min/max for non-absolute mode; absolute mode writes raw control values.
- **Risks/study notes:** Unsupported property base types disable binding (`pspec = NULL`); change detection is strict float inequality (`src_val != last_value`); sparse NaN samples leave raw array slots untouched in `get_value_array`.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/gstdirectcontrolbinding.h`
- **Purpose:** Public API for direct control binding and conversion callback typedefs.
- **Key symbols/config:** `GstDirectControlBindingConvertValue` / `ConvertGValue`; constructors `gst_direct_control_binding_new()` and `_new_absolute()`.
- **Dependencies/integration:** Bridges `GstControlSource` output to typed property storage.
- **Risks/study notes:** Same apparent typo in `GET_CLASS` macro (`GST_TYPE_CONTOL_SOURCE`); `ABI` union reserves extensibility with `want_absolute`.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/gstinterpolationcontrolsource.c`
- **Purpose:** Implements timed control point interpolation modes: none/step, linear, cubic, monotonic cubic.
- **Key symbols/config:** Mode dispatch table `interpolation_modes[]`; cache builders `_interpolate_cubic_update_cache()` and `_interpolate_cubic_monotonic_update_cache()`; property `mode`.
- **Dependencies/integration:** Subclass of `GstTimedValueControlSource`; sets `GstControlSource` vfunc pointers based on mode; invalidates cache on mode changes.
- **Risks/study notes:** Interpolation internals are math-heavy and cache-sensitive; monotonic cubic coefficient loop/indexing is a high-risk area to audit carefully for boundary correctness and uninitialized/out-of-range access.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/gstinterpolationcontrolsource.h`
- **Purpose:** Public type and enum for interpolation control source.
- **Key symbols/config:** `GstInterpolationMode` enum (NONE, LINEAR, CUBIC, CUBIC_MONOTONIC) and `gst_interpolation_control_source_new()`.
- **Dependencies/integration:** Extends `GstTimedValueControlSource`; consumes enum type generation via `controller-enumtypes`.
- **Risks/study notes:** Enum ordering must remain stable for ABI and serialized property values.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/gstlfocontrolsource.c`
- **Purpose:** Implements procedural periodic control source (sine, square, saw, reverse saw, triangle).
- **Key symbols/config:** Properties `waveform`, `frequency`, `timeshift`, `amplitude`, `offset`; function table `waveforms[]`; per-instance `GMutex`.
- **Dependencies/integration:** Subclass of `GstControlSource`; waveform functions call `gst_object_sync_values()` each sample so LFO params themselves can be controlled over time.
- **Risks/study notes:** `_calculate_pos()` uses loop-based normalization for `timestamp < timeshift`; potentially costly with large offsets; output range can exceed `[0,1]` depending on `amplitude/offset`; frequency guard depends on period not underflowing to 0 ns.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/gstlfocontrolsource.h`
- **Purpose:** Public API/type definitions for LFO control source.
- **Key symbols/config:** `GstLFOWaveform` enum; instance includes private pointer + mutex; constructor `gst_lfo_control_source_new()`.
- **Dependencies/integration:** Used as a generator source for binding to controllable properties, often via `GstDirectControlBinding`.
- **Risks/study notes:** Public enum is mkenums input; changing order/names impacts generated enum type API.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/gstproxycontrolbinding.c`
- **Purpose:** Implements proxy binding forwarding all control operations to another object’s binding.
- **Key symbols/config:** Holds `GWeakRef ref_object` and referenced `property_name`; forwards `sync_values`, `get_value`, `get_value_array`, `get_g_value_array`.
- **Dependencies/integration:** Subclass of `GstControlBinding`; useful for cross-object control coupling without duplicating control source state.
- **Risks/study notes:** Every call does lookup on referenced object/binding; behavior becomes no-op/false when weak ref target disappears.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/gstproxycontrolbinding.h`
- **Purpose:** Public type/constructor declarations for proxy control binding.
- **Key symbols/config:** `gst_proxy_control_binding_new(object, property_name, ref_object, ref_property_name)`.
- **Dependencies/integration:** Connects two `GstObject` properties at control-binding layer.
- **Risks/study notes:** Same apparent `GET_CLASS` macro typo (`GST_TYPE_CONTOL_SOURCE`) as other headers.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/gsttimedvaluecontrolsource.c`
- **Purpose:** Base class for timestamped control-point sources, including storage, mutation, iteration, and signaling.
- **Key symbols/config:** `GSequence *values`, `nvalues`, `valid_cache`, mutex; APIs for set/unset/list/count; signals `value-changed`, `value-added`, `value-removed`; boxed type `GstControlPoint`.
- **Dependencies/integration:** Foundation for interpolation and trigger sources; exposes helper `gst_timed_value_control_source_find_control_point_iter()` used by subclasses.
- **Risks/study notes:** `get_all()` is deprecated and returns container copy with internal point pointers (read-only expectations are important); cache invalidation correctness is central when extending interpolation logic.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/gsttimedvaluecontrolsource.h`
- **Purpose:** Public declarations for timed value control source and `GstControlPoint`.
- **Key symbols/config:** `GstControlPoint` struct includes interpolation caches; lock macros; APIs for set/list/unset/invalidate; deprecated `get_all` marker.
- **Dependencies/integration:** Core contract consumed by interpolation/trigger implementations and external users scheduling control points.
- **Risks/study notes:** `GstControlPoint` layout has “DO NOT CHANGE” note (inherits `GstTimedValue` fields) so ABI-sensitive edits must preserve prefix layout.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/gsttriggercontrolsource.c`
- **Purpose:** Implements trigger-style timed source returning value only near control-point timestamps.
- **Key symbols/config:** Private `tolerance` (ns); `_interpolate_trigger()` returns control value or `NAN`; property `tolerance`.
- **Dependencies/integration:** Subclass of `GstTimedValueControlSource`; provides sparse/impulse-like output for events.
- **Risks/study notes:** Array retrieval path has nuanced iterator/trigger state handling; outputs `NAN` for non-trigger samples, so downstream bindings must handle sparse values correctly.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/gsttriggercontrolsource.h`
- **Purpose:** Public type and constructor declaration for trigger control source.
- **Key symbols/config:** `GstTriggerControlSource` extends timed-value source; constructor `gst_trigger_control_source_new()`.
- **Dependencies/integration:** Works with timed control point APIs to model one-shot events.
- **Risks/study notes:** `GST_TYPE_TRIGGER_WAVEFORM` macro is declared but no waveform enum/type is defined in this file, so provenance should be verified during API cleanup.

### FILE: `sources/multimedia/gstreamer/subprojects/gstreamer/libs/gst/controller/meson.build`
- **Purpose:** Build/install/integration definition for `gstcontroller-<api_version>` library.
- **Key symbols/config:** Source/header sets; `gnome.mkenums_simple('controller-enumtypes', ...)`; compile defs `-DBUILDING_GST_CONTROLLER` and `G_LOG_DOMAIN`; pkg-config package `gstreamer-controller-1.0`; optional GIR generation.
- **Dependencies/integration:** Links against `gst_dep` and `mathlib`; installs headers; exports Meson dependency override and participates in `gst_libraries`.
- **Risks/study notes:** Keep `controller_mkenum_headers` synchronized with enum-bearing headers; divergence between installed headers, doc sources, and GIR sources can break introspection or downstream builds.

