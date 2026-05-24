# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticsobjectdetectionmtd.c

Source group: `group-024367-7ec92bc49caa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/analytics-meta-prelude.h`
- **Purpose:** Shared export/import prelude for the analytics library ABI.
- **Important symbols/config:** `GST_ANALYTICS_META_API` resolves to `GST_API_EXPORT` when `BUILDING_GST_ANALYTICS` is defined, else `GST_API_IMPORT`.
- **Dependencies:** `<gst/gst.h>`.
- **Integration role:** Included by public headers so functions get correct visibility in shared/static builds.
- **Risks/study notes:** Minimal logic; correctness depends on build system defining `BUILDING_GST_ANALYTICS` only for library compilation.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/analytics.h`
- **Purpose:** Umbrella public header for the whole analytics API surface.
- **Important symbols/config:** Pulls all core metadata/tensor/modelinfo APIs into one include.
- **Dependencies:** All analytics module headers + GStreamer core.
- **Integration role:** Primary entry point for downstream users.
- **Risks/study notes:** Any new public analytics header should be added here to keep API discoverable.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalytics_image_util.c`
- **Purpose:** Utility functions for image analytics, currently IoU for int/float boxes.
- **Important symbols/config:** `gst_analytics_image_util_iou_int()`, `gst_analytics_image_util_iou_float()`, internal clipping/intersection helpers.
- **Dependencies:** `gstanalytics_image_util.h`, GLib assertions/types.
- **Integration role:** Shared math helper for detection/tracking post-processing.
- **Risks/study notes:**  
  - Clips only negative origins; does not guard invalid negative/zero widths/heights beyond that path.  
  - `linear_intersection_uint()` returns `0.0f` in `guint` function (harmless but inconsistent).  
  - IoU uses strict `>` overlap (touching edges = 0 intersection).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalytics_image_util.h`
- **Purpose:** Public declarations for IoU helper APIs.
- **Important symbols/config:** Exported `gst_analytics_image_util_iou_int/float`.
- **Dependencies:** GStreamer + `analytics-meta-prelude.h`.
- **Integration role:** Public utility API for plugins/apps.
- **Risks/study notes:** Header comment title appears copied from another file (`gstanalyticssegmentationmtd.h`), likely doc typo only.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticsbatchmeta.c`
- **Purpose:** Implements `GstAnalyticsBatchMeta` as a `GstMeta` carrying multi-stream batched objects/events.
- **Important symbols/config:** `gst_analytics_batch_meta_api_get_type()`, `_get_info()`, add/get helpers, stream sticky-event readers.
- **Dependencies:** GStreamer meta/event/miniobject APIs.
- **Integration role:** Encodes/decode batch context so batched pipelines can reconstruct original streams.
- **Risks/study notes:**  
  - Copy transform refs events/objects correctly.  
  - Free path unrefs `sticky_events[j]` but does **not** free `sticky_events` array itself (probable leak).  
  - Only copy transform supported; other transforms warn/fail.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticsbatchmeta.h`
- **Purpose:** Public type/API for batch metadata.
- **Important symbols/config:** `GstAnalyticsBatchMeta`, `GstAnalyticsBatchStream`, `GST_CAPS_FEATURE_META_GST_ANALYTICS_BATCH_META`.
- **Dependencies:** GStreamer + analytics prelude.
- **Integration role:** Contract for batch-capable elements and caps negotiation semantics.
- **Risks/study notes:** Struct includes padding for ABI growth; consumers must treat arrays as owned by meta lifecycle.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticsclassificationmtd.c`
- **Purpose:** Classification metadata type within `GstAnalyticsRelationMeta`.
- **Important symbols/config:** `cls_impl`, add/get APIs, flexible-array payload storing `(class_quark, confidence)` pairs.
- **Dependencies:** Core relation-meta APIs.
- **Integration role:** Attaches class probabilities to related entities (e.g., detections/regions).
- **Risks/study notes:**  
  - Uses linear search for `get_index_by_quark()`.  
  - API accepts non-const pointers for input arrays though values are copied immediately.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticsclassificationmtd.h`
- **Purpose:** Public classification metadata handle and API.
- **Important symbols/config:** `GstAnalyticsClsMtd` alias, add/get/query functions.
- **Dependencies:** `gstanalyticsmeta.h`.
- **Integration role:** Stable interface for classification producers/consumers.
- **Risks/study notes:** Caller generally stack-allocates handle and passes by pointer.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticsgroupmtd.c`
- **Purpose:** Grouping metadata for ordered collections of other analytics metadata IDs.
- **Important symbols/config:** `group_impl`, add group (dynamic or fixed-size), add member, iterate/get member, transform/clear hooks.
- **Dependencies:** Relation-meta graph APIs + GLib allocation.
- **Integration role:** Composition primitive (e.g., ordered keypoint sets) plus relation edges (`IS_PART_OF` / `CONTAIN`).
- **Risks/study notes:**  
  - Handles buffer reallocation by re-fixing `members` pointer and cloning dynamic arrays on transform.  
  - Growth strategy is +1 each overflow (can be realloc-heavy for large groups).  
  - Return value of `add_member()` reflects last relation set; first relation success could be overwritten by second failure.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticsgroupmtd.h`
- **Purpose:** Public API for group metadata.
- **Important symbols/config:** `GstAnalyticsGroupMtd`, member count/get/iterate, add/get group, add member.
- **Dependencies:** relation-meta + prelude headers.
- **Integration role:** Consumer-facing grouping abstraction across analytics types.
- **Risks/study notes:** Iteration uses opaque `state` convention shared with other analytics iterators.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticskeypointmtd.c`
- **Purpose:** Keypoint metadata type and helper API to build keypoint groups + skeleton relations.
- **Important symbols/config:** `keypoint_impl`, `gst_analytics_relation_meta_add_keypoint_mtd()`, `..._add_keypoints_group()`, transform support for SCALE/MATRIX.
- **Dependencies:** relation-meta, group metadata, video transform meta.
- **Integration role:** Represents 2D/3D points, visibility/confidence, and graph links between points.
- **Risks/study notes:**  
  - MATRIX transform downgrades 3D to 2D (z dropped with warning).  
  - Group creation handles potential meta relocation by updating `group_mtd->meta`.  
  - Skeleton link validation is robust (even length + bounds checks).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticskeypointmtd.h`
- **Purpose:** Public keypoint API/types.
- **Important symbols/config:** `GstAnalyticsKeypointDimensions`, `GstAnalyticsKeypointVisibility`, add/get APIs, group-construction API.
- **Dependencies:** relation-meta + group metadata.
- **Integration role:** Public contract for pose/hand/face pipelines.
- **Risks/study notes:** Visibility enum uses bit flags with gaps (`1`, `1<<2`, `1<<3`), leaving bit `1<<1` unused.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticsmeta.c`
- **Purpose:** Core engine: `GstAnalyticsRelationMeta` storage, type system, relation matrix, iteration/query, transform/copy.
- **Important symbols/config:**  
  - Internal `GstAnalyticsRelatableMtdData` and `GstAnalyticsMtdImpl` dispatch.  
  - Adjacency matrix (`adj_mat`) relation graph and `mtd_data_lookup` offset table.  
  - APIs for add/get mtd, relation set/get/exist, direct-related iteration, semantic tags.
- **Dependencies:** GStreamer meta framework, gst-video transform tags, GLib containers/atomics.
- **Integration role:** Foundation that all specialized metadata types build on.
- **Risks/study notes:**  
  - Complexity/memory: adjacency matrix is O(N²).  
  - IDs are atomic increments, but overall structure is not generally thread-safe for concurrent mutation.  
  - Transform path copies entries then lets per-type hooks adjust/drop entries; dropped entries are marked via `impl=NULL`.  
  - `gst_analytics_relation_meta_get_mtd()` checks `an_meta_id >= meta->length`; sparse-id assumptions rely on monotonic no-delete behavior.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticsmeta.h`
- **Purpose:** Public core relation-meta API and base type declarations.
- **Important symbols/config:** `GstAnalyticsMtd`, `GstAnalyticsMtdType`, relation enums, init params, relation query APIs.
- **Dependencies:** GStreamer core.
- **Integration role:** Shared substrate used by all analytics MTD modules.
- **Risks/study notes:** `GstAnalyticsMtdImpl` is public for extension but documented as static-lifetime internal-style struct; extension authors must keep ABI discipline.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticsobjectdetectionmtd.c`
- **Purpose:** Object detection metadata type (bbox + optional rotation + confidence + class quark).
- **Important symbols/config:** `od_impl`, add/get APIs, transform hook for matrix/scale.
- **Dependencies:** relation-meta + gst-video transforms + `libm` (`sin/cos/round`).
- **Integration role:** Canonical detection primitive for downstream relation graph usage.
- **Risks/study notes:**  
  - Matrix transform only supports diagonal/anti-diagonal transforms; other affine transforms are rejected.  
  - `get_location()` returns axis-aligned enclosing box if rotation exists (loss of exact oriented geometry).  
  - Scale path uses integer arithmetic (rounding/truncation).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticsobjectdetectionmtd.h`
- **Purpose:** Public object detection metadata API.
- **Important symbols/config:** add regular/oriented detection, get location/confidence/type.
- **Dependencies:** core analytics meta.
- **Integration role:** Used by detectors, trackers, overlays, association logic.
- **Risks/study notes:** Include guard lacks `_H__` suffix style consistency but functional.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticsobjecttrackingmtd.c`
- **Purpose:** Tracking metadata type for identity and lifecycle timestamps.
- **Important symbols/config:** `tracking_impl`, add/get/update/set_lost APIs.
- **Dependencies:** relation-meta only.
- **Integration role:** Associates temporal identity with detections via relations.
- **Risks/study notes:** No transform/clear hooks needed (plain POD payload).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticsobjecttrackingmtd.h`
- **Purpose:** Public tracking metadata API.
- **Important symbols/config:** update last-seen, set lost, read tracking info.
- **Dependencies:** relation-meta.
- **Integration role:** External tracker interoperability.
- **Risks/study notes:** Header comment names (`gstobjecttrackingmtd.h`) differ from filename (doc typo).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticssegmentationmtd.c`
- **Purpose:** Segmentation metadata type storing mask buffer + region-ID mapping + mask placement rectangle.
- **Important symbols/config:** `segmentation_impl`, add/get mask/region APIs, transform/clear hooks.
- **Dependencies:** relation-meta, video meta/info checks.
- **Integration role:** Bridges dense pixel masks with relation graph and other per-region metadata (classification, etc.).
- **Risks/study notes:**  
  - `add_segmentation_mtd()` expects mask buffer with `GstVideoMeta` and gray formats (debug checks).  
  - Transform rejects rotations/flips; only scale / certain matrix transforms supported.  
  - `get_mask()` returns a new ref; caller must unref.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticssegmentationmtd.h`
- **Purpose:** Public segmentation metadata API and `GstSegmentationType`.
- **Important symbols/config:** add/get segmentation metadata, region lookup helpers.
- **Dependencies:** video-info + relation-meta.
- **Integration role:** Consumer/producer contract for segmentation pipelines.
- **Risks/study notes:** Region-ID array type in API is `guint*`; implementation stores as `guint32[]` (platform-consistent in practice on GLib targets).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticstensormtd.c`
- **Purpose:** Tensor-as-analytics-metadata wrapper inside relation meta.
- **Important symbols/config:** `tensor_impl`, add tensor (raw/simple), get tensor, transform/clear hooks.
- **Dependencies:** relation-meta + `GstTensor`.
- **Integration role:** Lets tensors participate in relation graph (ancestry, multi-model linking).
- **Risks/study notes:** Transform always refs `tensor->data`; it does not inspect transform type (tensor content assumed opaque to video transforms).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gstanalyticstensormtd.h`
- **Purpose:** Public tensor metadata API for relation-meta path.
- **Important symbols/config:** add raw/simple tensor mtd, get by ID/type handle.
- **Dependencies:** relation-meta + `gsttensor.h`.
- **Integration role:** Interface used by inference/post-processing elements.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gsttensor.c`
- **Purpose:** Core `GstTensor` object implementation (allocation, validation, copy/free, type checks).
- **Important symbols/config:** `G_DEFINE_BOXED_TYPE`, `gst_tensor_set_simple()`, `gst_tensor_check_type()`, `size_for_elements()`.
- **Dependencies:** GStreamer buffer API + GLib memory utilities.
- **Integration role:** Shared tensor representation used by both tensor meta flavors.
- **Risks/study notes:**  
  - `size_for_elements()` and `gst_tensor_set_simple()` only cover data types up to `BFLOAT16`; newer enum values in header are not handled (assert/fail risk).  
  - Dynamic dims (`0`) skip strict size validation in set path by design.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gsttensor.h`
- **Purpose:** Public tensor type/enums/APIs.
- **Important symbols/config:** `GstTensorDataType`, `GstTensorDimOrder`, `GstTensor`, helper functions.
- **Dependencies:** GStreamer core + analytics prelude.
- **Integration role:** Base data model for tensor transport and validation.
- **Risks/study notes:** Enum includes many types beyond current `.c` handling, so API surface and implementation are not fully aligned.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gsttensormeta.c`
- **Purpose:** Standalone `GstTensorMeta` (array of `GstTensor*`) attached directly to `GstBuffer`.
- **Important symbols/config:** meta api/info registration, add/get, set, typed lookup helpers.
- **Dependencies:** GStreamer meta framework + `gsttensor` APIs.
- **Integration role:** Lightweight path to attach tensors without relation graph.
- **Risks/study notes:** Transform supports copy only; other transform types fail with warning.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/gsttensormeta.h`
- **Purpose:** Public `GstTensorMeta` struct/API.
- **Important symbols/config:** `GstTensorMeta` fields, getters/setters, add/get buffer helpers.
- **Dependencies:** analytics prelude + `gsttensor.h`.
- **Integration role:** Consumer API for tensor-carrying buffers.
- **Risks/study notes:** Ownership rules are explicit in API comments (`gst_tensor_meta_set` takes ownership of tensor array).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/meson.build`
- **Purpose:** Build/install/package config for `gstreamer-analytics-1.0` library.
- **Important symbols/config:**  
  - `analytics_sources` / `analytics_headers`.  
  - Library flags include `-DGST_USE_UNSTABLE_API` and `-DBUILDING_GST_ANALYTICS`.  
  - Dependencies: `gstbase_dep`, `gstvideo_dep`, `libm`.  
  - GIR generation for `GstAnalytics` namespace.
- **Dependencies:** Meson, GStreamer subproject build context.
- **Integration role:** Produces shared library, headers, pkg-config, dependency override.
- **Risks/study notes:** Source/header lists are manually curated; new files must be added here or they won’t build/install/doc.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/modelinfo.c`
- **Purpose:** Loads/parses `.modelinfo` INI files and exposes tensor metadata helpers (IDs, ranges, dims order, version).
- **Important symbols/config:** boxed `GstAnalyticsModelInfo` (backed by `GKeyFile`), strict version checks via `[modelinfo]` + `version`, normalization scale/offset calculation.
- **Dependencies:** GLib keyfile API + tensor enums/types.
- **Integration role:** Inference elements use this to map model tensors and normalization behavior.
- **Risks/study notes:**  
  - Rejects files without `[modelinfo]`/`version` (pre-v1 format hard fail).  
  - Placeholder detection warns/errors if unresolved template values remain.  
  - `modelinfo_find_tensor_name_by_index()` appears to increment `j` twice in loop, likely skipping indices.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/analytics/modelinfo.h`
- **Purpose:** Public modelinfo API and format-version constants.
- **Important symbols/config:** `GST_MODELINFO_VERSION_{MAJOR,MINOR,STR}`, `GST_MODELINFO_SECTION_NAME`, direction enum, load/find/query/free APIs.
- **Dependencies:** GLib + `gsttensor.h`.
- **Integration role:** External contract for model metadata consumption.
- **Risks/study notes:** Uses `#pragma once` plus no traditional include guard; acceptable but style differs from other headers.

