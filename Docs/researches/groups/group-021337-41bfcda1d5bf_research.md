### `055.tflite`
- **Purpose:** Binary TFLite submodel fixture from YOLOX test assets; appears to run later-stage conv blocks around `convolution_33/34` with ReLU/add fusion naming.
- **Important symbols/config:** `TFL3` FlatBuffer header, `MLIR Converted.`, `serving_default`, tensor/op names like `model_6/tf.nn.relu_33/34`, and quantized constant labels `tfl.pseudo_qconst104/105`.
- **Dependencies:** TensorFlow Lite FlatBuffer schema/runtime; Mesa Gallium `teflon` test harness that loads `.tflite` fixtures.
- **Integration role:** Likely one compute shard in a staged YOLOX pipeline; produces feature tensors used by neighboring model files.
- **Risks:** Opaque binary in repo review, hard to diff/validate; quantization metadata mismatch would silently degrade correctness; schema/runtime version drift risk.
- **Study notes:** Inspect with Netron or `flatc` + TFLite schema to confirm tensor shapes, scales/zero-points, and exact input/output contracts.

### `056.tflite`
- **Purpose:** Another YOLOX TFLite shard, centered on `convolution_30/32` path (from embedded op names).
- **Important symbols/config:** `serving_default`, ops `relu_30`, `relu_32`, and quantized constants `tfl.pseudo_qconst102/103`; marked `MLIR Converted.`.
- **Dependencies:** Same TFLite runtime/schema plus Mesa teflon test loading path.
- **Integration role:** Parallel/adjacent branch to `055.tflite`, likely generating companion feature maps for later merge.
- **Risks:** Binary asset corruption is hard to spot in text diffs; incorrect quantization params can pass load-time checks but fail numerically.
- **Study notes:** Verify whether output tensor dtypes/scales align with consumers (notably concat/next conv stages).

### `057.tflite`
- **Purpose:** Small connector model; clearly exposes `model_6/tf.concat_4/concat`.
- **Important symbols/config:** Two upstream feature names embedded (`relu_32...Const_110` and `relu_34...Const_109`) plus output `tf.concat_4/concat`; `MLIR Converted.`.
- **Dependencies:** TFLite runtime opset including `CONCATENATION`; teflon test harness orchestration.
- **Integration role:** Merge point between branches represented by files like `056` (`relu_32`) and `055` (`relu_34`), producing a combined feature tensor.
- **Risks:** Channel/order mismatch at concat axis can produce structurally valid but semantically wrong tensors.
- **Study notes:** Confirm concat axis and input ordering via schema dump; this file is the key contract boundary between branch outputs and fused downstream compute.

### `058.tflite`
- **Purpose:** Downstream YOLOX shard consuming concat output and running `convolution_35` + `relu_35` path.
- **Important symbols/config:** Contains `model_6/tf.concat_4/concat` plus `model_6/tf.nn.convolution_35/.../Const_107`; quantized constants `tfl.pseudo_qconst100/101`; `MLIR Converted.`.
- **Dependencies:** TFLite runtime with quantized conv support; alignment with producer concat model tensor metadata.
- **Integration role:** Post-concat compute stage, likely continuing feature extraction/head preparation after branch merge.
- **Risks:** Most parameter-heavy binary in this set (large embedded data), so highest chance of unnoticed weight/metadata drift; contract mismatch with `057` is a critical break point.
- **Study notes:** Validate input tensor signature against `057` output (shape, dtype, quantization scale/zero-point) before trusting benchmark/test results.
