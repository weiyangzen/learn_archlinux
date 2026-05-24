# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gstfacedetectortensordecoder.c

Source group: `group-024500-d217986d1d04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gstclassifiertensordecoder.c`
- **Purpose:** `classifiertensordecoder` (`GstBaseTransform`) decodes classification tensors and writes top-1 class into `GstAnalyticsRelationMeta` as classification metadata.
- **Key symbols/config:** tensor groups/IDs for raw vs softmaxed outputs (`classification-generic-out`, `classification-generic-softmaxed-out`), props `class-confidence-threshold` and `labels-file`, negotiated `do_softmax`, `get_tensor()`, `gst_classifier_tensor_decoder_decode()`.
- **Dependencies/integration:** depends on `GstTensorMeta` negotiation/caps, optional labels file -> `GQuark` labels, emits analytics class metadata for downstream analytics/overlay components.
- **Risks/issues:** threshold property is defined but not applied in decode path; softmax macro is fragile (hardcoded `result` identifier); possible leaks/reallocation issues around `class_quark`/`postproc_result`; some validation ordering is brittle in `set_caps`.
- **Study notes:** important pattern is “decode by negotiated tensor-id” to avoid ambiguity when both softmaxed and non-softmaxed variants exist.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gstclassifiertensordecoder.h`
- **Purpose:** type declaration/state layout for classifier decoder.
- **Key symbols/config:** `GstClassifierTensorDecoder` fields: `threshold`, `labels_file`, `class_quark`, `postproc_result`, `class_count`, `do_softmax`.
- **Dependencies/integration:** inherits `GstBaseTransform`; registered via `GST_ELEMENT_REGISTER_DECLARE`.
- **Risks/issues:** header documents threshold semantics, but C implementation currently does not enforce threshold during class emission.
- **Study notes:** TODO comment hints future extensibility via vmethods (`decode`, `postprocess`, `load_labels`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gstfacedetectortensordecoder.c`
- **Purpose:** decodes Ultra-Light Face Detector tensors (boxes + scores), applies score filter + NMS, emits face OD metadata.
- **Key symbols/config:** tensor IDs/groups for postprocessed and raw-box variants, props `score-threshold`/`iou-threshold`, anchor generation (`generate_anchors`), `hard_nms`, decode path with optional postproc using variances.
- **Dependencies/integration:** consumes `GstTensorMeta`, uses `GstVideoInfo` in `set_caps`, publishes `gst_analytics_relation_meta_add_od_mtd(..., "face", ...)`.
- **Risks/issues:** uses hardcoded anchor feature map config (model-specific assumptions); `g_assert` on map operations can abort process; warning text typo for missing scores; candidate buffer sizing assumes stable tensor shape.
- **Study notes:** dual-path handling (already-postprocessed vs anchor-decoded boxes) is the core compatibility behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gstfacedetectortensordecoder.h`
- **Purpose:** declarations/types for face decoder.
- **Key symbols/config:** `Candidate`, `Anchor`, decoder state fields (`anchors`, `anchor_count`, `sel_candidates`, `selected`, `candidates`, thresholds, `video_info`).
- **Dependencies/integration:** `GstBaseTransform` + `gst/video` types.
- **Risks/issues:** ownership/lifetime of reusable arrays is manual and must stay aligned with runtime tensor sizes.
- **Study notes:** struct layout mirrors decode pipeline stages: raw -> thresholded candidates -> NMS-selected candidates.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gstioutracker.c`
- **Purpose:** simple IoU-based tracker that links OD metadata across frames and emits tracking metadata.
- **Key symbols/config:** props `iou-score-threshold`, `min-frame-count-for-lost-track`; internal `TrackData` history queue; `picked_odmtds` to prevent multi-assignment; prediction when unmatched.
- **Dependencies/integration:** consumes/updates `GstAnalyticsRelationMeta`, uses `gstanalytics_image_util_iou_float`.
- **Risks/issues:** track bbox history queue can grow unbounded; a debug log references `tdata` after free in lost-track path (use-after-free risk); algorithm has known failure on fast motion/low fps (acknowledged in comments).
- **Study notes:** behavior is greedy nearest-IoU matching per track, then new-track creation for unmatched detections.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gstioutracker.h`
- **Purpose:** type/state definition for IoU tracker element.
- **Key symbols/config:** `GstIouTracker` fields for thresholds, active track list, picked-OD hash, incremental track ID.
- **Dependencies/integration:** `GstBaseTransform`-derived object.
- **Risks/issues:** `next_track_id` is `guint` while runtime track IDs in `.c` are handled as 64-bit in `TrackData`.
- **Study notes:** minimal public API; logic complexity is all in `.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gstssdtensordec.c`
- **Purpose:** SSD MobileNet tensor decoder; parses standard SSD tensors and emits OD metadata. Also provides deprecated `ssdobjectdetector` alias type.
- **Key symbols/config:** tensor IDs (`...boxes`, `...scores`, `...classes`, `...count`), props `label-file`, `score-threshold`, `size-threshold`, helper accessors for float/uint32 tensors.
- **Dependencies/integration:** uses `GstTensorMeta`, `GstAnalyticsRelationMeta`, `GstVideoInfo`; optional label mapping via `GQuark`.
- **Risks/issues:** plugin keeps running on missing labels (warning only); mixed tensor dtype handling is permissive but easy to misconfigure; some logs may use class info even when class tensor absent.
- **Study notes:** bounds reduction via `MIN` across tensor dims is a key safety step before iterating detections.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gstssdtensordec.h`
- **Purpose:** SSD decoder type declarations, structs, and deprecated compatibility type.
- **Key symbols/config:** `GstSsdTensorDec` state (`label_file`, `labels`, thresholds, `video_info`), `GstSsdObjectDetector` deprecated subclass.
- **Dependencies/integration:** classic GObject macro style (not `G_DECLARE_FINAL_TYPE` for base type).
- **Risks/issues:** coexistence of old/new type names requires care when evolving ABI.
- **Study notes:** migration path is explicit: use `ssdtensordec`, not `ssdobjectdetector`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gsttensordecodebin.c`
- **Purpose:** dynamic bin that selects/instantiates compatible tensor-decoder elements based on incoming caps.
- **Key symbols/config:** factory filtering by metadata class containing `"Tensordecoder"` and rank threshold, ghost sink/src pads, per-caps rebuild on CAPS events, aggregated caps query support.
- **Dependencies/integration:** heavy use of GStreamer registry/factory APIs, ghost pads, bin child management.
- **Risks/issues:** multiple defensive gaps (e.g., assumes compatible pad template exists in some paths); only supports 1 always sink + 1 always src decoder topology; comments acknowledge inability to handle decoders that alter media/caps semantics.
- **Study notes:** this is orchestration glue, not decoding logic; understanding its factory ranking/filtering is crucial for auto-selection behavior.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gsttensordecodebin.h`
- **Purpose:** `GstTensorDecodeBin` type and internal cached state definition.
- **Key symbols/config:** ghost pads, registry cookie, cached factory list, `last_event_caps`, `aggregated_caps`.
- **Dependencies/integration:** derives from `GstBin`.
- **Risks/issues:** cache invalidation correctness depends on registry cookie handling and lock discipline.
- **Study notes:** fields reflect two concerns: dynamic graph wiring and caps/factory cache coherence.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gsttensordecoders.c`
- **Purpose:** plugin entrypoint registering all tensor decoder/tracker/bin elements.
- **Key symbols/config:** `plugin_init()` registers SSD/classifier/face/IoU/YOLO/YOLO26/YOLO-seg/tensordecodebin.
- **Dependencies/integration:** GStreamer plugin system via `GST_PLUGIN_DEFINE`.
- **Risks/issues:** `ret |= GST_ELEMENT_REGISTER(...)` means success if *any* registration succeeds, not necessarily all.
- **Study notes:** file is the module integration hub; decode element availability is decided here at plugin load.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gstyolo26tensordecoder.c`
- **Purpose:** decoder for YOLO26 end2end output (`[1, max_det, 6]`: x1,y1,x2,y2,score,class).
- **Key symbols/config:** tensor ID `yolo-26-end2end-out`, props `label-file`, `score-threshold`, label quark fallback `yolo26-none`.
- **Dependencies/integration:** `GstTensorMeta` + `GstAnalyticsRelationMeta` OD emission.
- **Risks/issues:** expects absolute pixel coordinates directly; malformed tensor size/shape assumptions rely mostly on caps/type checks and could still be fragile.
- **Study notes:** unlike YOLOv8 decoder, no NMS here because model output is already end2end post-NMS.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gstyolo26tensordecoder.h`
- **Purpose:** YOLO26 decoder type/state declaration.
- **Key symbols/config:** threshold, `video_info`, optional label file + parsed labels.
- **Dependencies/integration:** `GstBaseTransform` final type.
- **Risks/issues:** state is minimal; decode correctness depends mostly on tensor contract from caps/upstream model.
- **Study notes:** clean, focused API compared to more complex YOLOv8 path.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gstyolosegtensordecoder.c`
- **Purpose:** segmentation decoder built on YOLO detector base class; combines detection candidates with prototype logits to emit instance segmentation metadata.
- **Key symbols/config:** tensor IDs `...out-detections` and `...out-protos`, buffer pool for generated masks, ROI/gain mapping from frame coords to mask coords, overridden `object_found` vmethod.
- **Dependencies/integration:** subclass of `GstYoloTensorDecoder`, uses analytics OD + segmentation metadata and inter-meta relations.
- **Risks/issues:** coordinate transform assumes specific preprocessing/padding behavior (commented TODO); manual mask/meta handling is complex and easy to desync; pool/meta lifecycle correctness is critical.
- **Study notes:** key extension point is vmethod override: base class does candidate/NMS, subclass adds per-object mask reconstruction.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gstyolosegtensordecoder.h`
- **Purpose:** segmentation decoder state declaration extending YOLO detector base.
- **Key symbols/config:** mask dimensions/length, bbox-to-mask gain, ROI, mask buffer pool, temporary logits map state.
- **Dependencies/integration:** includes `gstyolotensordecoder.h`; inheritance-based design.
- **Risks/issues:** temporary fields (`logits_tensor`, `map_info_logits`) are valid only during decode call window.
- **Study notes:** clearly separates persistent config from per-frame transient mapping context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gstyolotensordecoder.c`
- **Purpose:** base YOLO v8+ object detection decoder (also parent for segmentation variant).
- **Key symbols/config:** props `box-confidence-threshold`, `class-confidence-threshold`, `iou-threshold`, `max-detections`, `label-file`; tensor ID `yolo-v8-out`; NMS pipeline via `sel_candidates` and `selected`.
- **Dependencies/integration:** consumes col-major YOLO tensor layout, emits OD metadata through analytics; exposes reusable `gst_yolo_tensor_decoder_decode_f32()`.
- **Risks/issues:** `box-confidence-threshold` property is defined but not materially used in decode selection; class-agnostic NMS can suppress overlapping boxes across different classes; heavy reliance on exact tensor memory layout.
- **Study notes:** this is the core reusable detector logic; segmentation decoder hooks into `object_found` callback to augment outputs.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/gstyolotensordecoder.h`
- **Purpose:** YOLO decoder base type, shared bbox struct, and decode function declaration.
- **Key symbols/config:** `GstYoloTensorDecoder` fields for thresholds, detection buffers, labels, `video_info`; class vmethod `object_found`.
- **Dependencies/integration:** exposes extensibility contract used by `GstYoloSegTensorDecoder`.
- **Risks/issues:** older manual type macros and virtual API imply ABI sensitivity for future refactors.
- **Study notes:** the vmethod is the architectural seam enabling detection-only vs segmentation behavior reuse.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/tensordecoders/meson.build`
- **Purpose:** build integration for `gsttensordecoders` plugin library.
- **Key symbols/config:** source/header lists, doc source aggregation, plugin metadata injection, feature option gate `get_option('tensordecoders')`, library dependencies (`gstbase`, `gstvideo`, `gstanalytics`, `gio`, `libm`).
- **Dependencies/integration:** produces installable plugin library `gsttensordecoders` in standard plugin install dir.
- **Risks/issues:** build list must stay in sync with actual files/registrations to avoid missing element symbols at runtime.
- **Study notes:** this file defines composition boundaries of the plugin module; adding/removing decoders requires updates here plus plugin registration file.

