## CHUNK Notes — `efficientdet_tflite_lite0_int8_v1.tflite` (bytes `3932160-4194304`)

- **Purpose in this chunk**
  - This region is model payload/metadata for a quantized TFLite EfficientDet-Lite0 detector (`int8`), not source code.
  - It mostly contains serialized tensor data plus embedded tensor/operator names.

- **Important symbols/configuration observed**
  - Detection heads are heavily represented:
    - `class_net/.../separable_conv2d_4/depthwise`
    - `box_net/.../separable_conv2d_4/depthwise`
    - `box_net/box-predict/bias`, `bias1..bias4`, `BiasAdd_4`
  - FPN pipeline nodes appear repeatedly:
    - `fpn_cells/cell_[0-2]/fnode*/op_after_combine*/conv/...`
    - `resample_p6/.../conv2d/Conv2D`
  - Backbone tail layers appear:
    - `efficientnet-lite0/blocks_14/...`
    - `efficientnet-lite0/blocks_15/...`
  - Repeated `depthwise0..depthwise63` naming suggests many per-channel depthwise-related tensors/constants (consistent with quantized separable conv stacks).

- **Dependencies and integration role**
  - Depends on TFLite FlatBuffer runtime/schema interpretation.
  - In this repo path (`gallium/targets/teflon/tests/models/...`), this file is likely a fixed inference test model used to validate execution in Mesa Gallium Teflon test flows.

- **Risks / maintenance concerns**
  - Binary artifact is opaque in code review; semantic changes are hard to audit with normal diffs.
  - No training/export provenance is visible in this chunk; reproducibility and traceability are weak unless tracked elsewhere.
  - Tensor-name duplication across heads/cells can cause confusion during debugging if tooling does not show full tensor indices.

- **Study notes**
  - Use `flatc` + TFLite schema or Netron to map these names to operator indices and tensor shapes.
  - Focus first on `box_net/class_net` output tensors and `fpn_cells` resample edges to validate detection-head correctness.
  - If debugging quantization drift, inspect per-tensor/per-channel scale/zero-point tables near these depthwise constants.
