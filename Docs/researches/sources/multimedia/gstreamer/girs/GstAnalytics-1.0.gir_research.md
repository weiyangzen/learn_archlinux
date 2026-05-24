# Research: sources/multimedia/gstreamer/girs/GstAnalytics-1.0.gir

Source group: `group-023712-96821c637d7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/girs/GstAnalytics-1.0.gir`

- **Purpose:** GI-introspection schema for `GstAnalytics` (package `gstreamer-analytics-1.0`, shared lib `libgstanalytics-1.0.so.0`), auto-generated from C headers/sources in `gst-plugins-bad`. It exposes analytics metadata APIs to language bindings.
- **Primary role:** Defines a graph-style analytics metadata model on top of `GstBuffer`/`GstMeta`, plus tensor/modelinfo utilities used by inference and post-processing elements.

- **Core symbols (relation graph):**
- `RelationMeta` is the central container for analytics entities and their relations.
- `Mtd`/`MtdType` are generic handles/type IDs for all analytics metadata instances.
- Relation ops: `add_*_mtd`, `get_*_mtd`, `iterate`, `set_relation`, `get_relation`, `exist`, `get_direct_related`.
- Relation flags: `RelTypes` (`IS_PART_OF`, `CONTAIN`, `RELATE_TO`, `N_TO_N`, `ANY`), plus `INF_RELATION_SPAN=-1`.

- **Major metadata families exposed:**
- Detection/tracking/classification: `ODMtd`, `TrackingMtd`, `ClsMtd`.
- Segmentation: `SegmentationMtd` + `SegmentationType` (semantic/instance), region-id/index mapping APIs.
- Keypoints/groups (1.30): `KeypointMtd`, `GroupMtd`, `KeypointDimensions`, `KeypointVisibility`.
- Tensor-as-analytics: `TensorMtd`.
- Batching (1.28): `BatchMeta`, `BatchStream`, and caps feature `meta:GstAnalyticsBatchMeta`.

- **Tensor subsystem:**
- `Tensor` struct + constructors (`alloc`, `new_simple`), validators (`check_type`), mutators (`set_simple`), and descriptors (`TensorDataType`, `TensorDimOrder`, `TensorLayout`).
- `TensorMeta` attaches multiple tensors directly to buffers (`buffer_add/get_tensor_meta`, `get_typed_tensor`, `get_by_id`).

- **Model metadata subsystem (1.28):**
- `ModelInfo` loads `.modelinfo` sidecar files and resolves tensor naming/matching, IDs/group IDs, dims order, and normalization ranges.
- Version/config constants: `MODELINFO_SECTION_NAME`, `MODELINFO_VERSION_{MAJOR,MINOR,STR}`.
- Important methods: `load`, `find_tensor_name`, `get_target_ranges`, `get_input_scales_offsets`, `get_id`/`get_group_id` (+ quark variants).

- **Dependencies and external types:**
- GIR includes `Gst`, `GstBase`, `GstVideo`; extensive use of `GstBuffer`, `GstMeta`, `GstCaps`, `GstEvent`, `GstSegment`.
- GLib primitives (`GQuark`, `GType`, arrays/pointers, ownership annotations) are central to API semantics.

- **Integration role in pipeline design:**
- Enables analytics elements to attach structured results to frames/batches, relate entities across tasks (e.g., segmentation ↔ classification, keypoint skeleton links), and preserve model/tensor provenance across multi-model flows.

- **Risks / sharp edges:**
- Ownership is mixed (`transfer full/none`); misuse can leak or double-free.
- Many handles are stack-style wrappers (`id` + `meta`); invalid if parent meta/buffer lifetime ends.
- Some APIs are `introspectable="0"`/macros, so not uniformly available in higher-level bindings.
- Version-gated additions (1.24/1.26/1.28/1.30) require runtime compatibility checks.
- `add_cls_mtd` requires `class_quarks` lifetime to outlive metadata instance.
- Segmentation requires mask buffer with `GstVideoMeta`.
- `ModelInfo` matching is strict (name/index/dims/type logic); mismatch returns `NULL`/`FALSE`.

- **Study notes:**
- Learn the “attach via `buffer_add_*_meta` -> add typed mtd -> relate/query” flow first.
- Distinguish `TensorMeta` (direct tensor list on buffer) vs `TensorMtd` (tensor inside relation graph).
- For keypoint workflows, use `GroupMtd` + semantic tags + `RELATE_TO` skeleton edges.
- For deployment/debugging, track API availability by the `version` attribute in this GIR.

