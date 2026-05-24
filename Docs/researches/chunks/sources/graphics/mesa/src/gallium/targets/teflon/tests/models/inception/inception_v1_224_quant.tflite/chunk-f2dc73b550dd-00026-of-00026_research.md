## CHUNK Notes — `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/inception_v1_224_quant.tflite` (chunk `...00026-of-00026`)

### Purpose
This chunk is the tail of a binary TensorFlow Lite model file. It contains FlatBuffer metadata and embedded assets for a quantized Inception v1 classifier (consistent with filename `inception_v1_224_quant.tflite`).

### Important symbols / configuration seen in this chunk
- Output/logit-related nodes:
  - `InceptionV1/Logits/Predictions/Softmax`
  - `InceptionV1/Logits/SpatialSqueeze`
  - `InceptionV1/Logits/Conv2d_0c_1x1/...`
- Repeated quantization/folding markers:
  - `weights_quant/FakeQuantWithMinMaxVars`
  - `BatchNorm_Fold/bias`
  - `Conv2D_Fold`, `add_fold`
- Inception block graph names present through late network stages:
  - `Mixed_3b` → `Mixed_3c` → `Mixed_4b`/`4c`/`4d`/`4e`/`4f` → `Mixed_5b`/`5c`
  - Multiple branch ops (`Branch_0..3`), `Conv2d_*`, `MaxPool_*`, `concat`
- Embedded metadata asset:
  - ZIP footer/signatures (`PK...`) and `imagenet_labels.txt` payload with ImageNet class names.
- Input symbol present:
  - `input`

### Dependencies
- Requires a TFLite FlatBuffer consumer/interpreter.
- Likely used with a label lookup path reading embedded `imagenet_labels.txt`.
- Depends on tooling/runtime in Mesa Gallium `teflon` test pipeline to load `.tflite` and validate inference.

### Integration role in repository
- Acts as a test model artifact for graphics/ML inference path validation (not executable source).
- Provides a realistic quantized CNN graph with full class labels for end-to-end test behavior (tensor execution + class mapping).

### Risks
- Binary artifact risk: hard to diff/review; corruption is non-obvious.
- Metadata coupling risk: if label extraction/parsing changes, class-output mapping may silently break.
- Quantized graph assumptions (folded BN + fake-quant metadata) may expose backend compatibility gaps.
- Large file in repo increases checkout/storage cost.

### Study notes
- Use Netron or `flatc --raw-binary`/TFLite schema tools to inspect full tensor shapes/scales and operator ordering.
- Verify output tensor used by tests (`Softmax` vs `SpatialSqueeze`) and label indexing alignment with embedded `imagenet_labels.txt`.
- If debugging backend mismatches, focus first on folded conv blocks (`Conv2D_Fold`) and quant params around `Mixed_5*` and `Logits` layers, which are visible in this tail chunk.
