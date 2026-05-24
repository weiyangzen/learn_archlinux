## `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite` (chunk `00011/00012`)

- **Purpose**
  - This chunk is a late portion of a TensorFlow Lite model asset used by Mesa Gallium `teflon` tests.
  - It appears to contain mostly serialized tensor data (weights/biases/params) plus operator/tensor name strings.

- **Important symbols / configuration seen**
  - Repeated graph path prefixes: `center_net_mobile_net_v2fpn_feature_extractor/model_1/...`
  - Layer families present in this chunk:
    - `block_{2..16}_expand/Conv2D`
    - `block_{2..16}_depthwise/depthwise`
    - `block_{2..16}_project/Conv2D`
    - matching `*_BN/FusedBatchNormV3` names
  - Head-related names also appear:
    - `kpt_regress_0/separable_conv2d_5/separable_conv2d`
    - `conv2d_1/Conv2D`, `conv2d_2/Conv2D`, `conv2d_3/Conv2D`
    - `conv2d_{1,2,3}/bias`
  - The filename indicates **PTQ** (`..._ptq.tflite`), but exact quantization dtypes/scales are not derivable from this chunk alone.

- **Dependencies**
  - Runtime dependency on a TFLite-compatible interpreter/delegate stack (in this repo context, likely exercised via `teflon` test harness).
  - Tooling dependency for inspection/debugging: FlatBuffer/TFLite parsers (e.g., Netron, `flatc`, TFLite Python API).

- **Integration role**
  - Acts as a fixed inference fixture/model artifact for backend validation (correctness/perf/regression) rather than source logic.
  - Operator/tensor naming suggests MobileNetV2-FPN backbone plus keypoint regression heads consistent with MoveNet single-pose architecture.

- **Risks**
  - Binary artifact is opaque to code review; easy to accidentally corrupt with text-mode tooling.
  - Large blob in-repo increases churn/noise for diffs and complicates provenance tracking.
  - If runtime/operator support changes, failures may surface as model-load or delegate-compile errors that are hard to localize from this file alone.

- **Study notes**
  - For full understanding, inspect model metadata/subgraphs from the complete file (not this chunk) to confirm:
    - tensor dtypes/quantization params,
    - input/output signatures,
    - op version requirements.
  - Keep integrity checks (hash/size) when updating this asset to catch silent corruption.
