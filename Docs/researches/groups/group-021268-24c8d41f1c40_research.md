### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/077.tflite`
- **Purpose:** InceptionV1 `Mixed_5c` branch shard focused on `Branch_3` path setup before final merge.
- **Important symbols/config:**  
  `MLIR Converted.`;  
  `.../Mixed_5c/Branch_3/MaxPool_0a_3x3/MaxPool`;  
  `.../Branch_3/Conv2d_0b_1x1/.../Conv2D_Fold`;  
  `.../BatchNorm_Fold/bias`;  
  `weights_quant/FakeQuantWithMinMaxVars` (quantized-weight pipeline evidence).
- **Dependencies:** TFLite FlatBuffer model (`TFL3`), compatible with Mesa teflon test reader (`tflite-schema-v2.15.0` generator in build).
- **Integration role:** Loaded via `test_teflon` model sweep (`TEFLON_TEST_DATA/models/**.tflite`), executed on CPU and NPU delegate, compared under tolerance.
- **Risks:** Largest file in this group; binary-only inspection limits visibility into exact tensor dims/op ordering; quantized fold/fake-quant metadata can be fragile across converter/runtime changes.
- **Study notes:** Decode with `flatc` + `tflite-schema-v2.15.0.fbs` to inspect tensors/operators precisely; this shard appears to feed `078.tflite`’s `Mixed_5c/concat`.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/078.tflite`
- **Purpose:** `Mixed_5c` multi-branch merge stage.
- **Important symbols/config:**  
  `.../Mixed_5c/concat`;  
  branch ops for `Branch_0/1/2/3` conv paths (`Conv2d_0a_1x1`, `Conv2d_0b_3x3`, folded BN/bias patterns).
- **Dependencies:** Same TFLite FlatBuffer runtime path; relies on folded quantized conv/bias tensors.
- **Integration role:** Acts as the “inception block output assembly” test case; validates delegate correctness on concat + branch outputs.
- **Risks:** Cross-branch concat is sensitive to tensor shape/channel alignment; subtle converter changes can break concat compatibility.
- **Study notes:** Good target for debugging NPU issues around branch fan-in and concat dimension handling.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/079.tflite`
- **Purpose:** Transition from `Mixed_5c` feature map to logits input via global average pooling.
- **Important symbols/config:**  
  `.../Mixed_5c/concat`;  
  `InceptionV1/Logits/AvgPool_0a_7x7/AvgPool`.
- **Dependencies:** Standard TFLite builtin `AVG_POOL_2D` behavior over quantized tensors.
- **Integration role:** Checks pooling correctness after concat-heavy upstream block.
- **Risks:** Pool kernel/stride/padding semantics mismatches are common delegate divergence sources.
- **Study notes:** Minimal shard, useful as an isolation point between feature extractor and classifier head.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/081.tflite`
- **Purpose:** Logits head projection and squeeze stage.
- **Important symbols/config:**  
  `InceptionV1/Logits/Conv2d_0c_1x1/Conv2D` + `BiasAdd`;  
  `InceptionV1/Logits/SpatialSqueeze` and `SpatialSqueeze1`.
- **Dependencies:** TFLite conv+bias and reshape/squeeze behavior; folded quantization metadata present.
- **Integration role:** Validates classifier head tensor-rank reduction path before softmax.
- **Risks:** Squeeze axis handling and tensor layout assumptions can diverge across backends.
- **Study notes:** Useful for diagnosing output-rank/value mismatches that do not appear in earlier conv-only tests.

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/082.tflite`
- **Purpose:** Final prediction stage.
- **Important symbols/config:**  
  `InceptionV1/Logits/SpatialSqueeze1`;  
  `InceptionV1/Logits/Predictions/Softmax`.
- **Dependencies:** TFLite `SOFTMAX` kernel semantics and quantization/dequantization path.
- **Integration role:** End-of-pipeline correctness check for class-probability output behavior in teflon delegate testing.
- **Risks:** Softmax precision/scale differences can trigger tolerance-edge failures even when earlier ops match.
- **Study notes:** Best shard for validating numerical stability and final-output parity (CPU vs NPU) independent of earlier heavy feature extraction ops.

**Cross-file integration context**
- These files are auto-discovered by `test_teflon.cpp` from `TEFLON_TEST_DATA/models`, named as `inception_077`, `inception_078`, etc., then run through both CPU and NPU paths with cached delegate artifacts under `/var/cache/teflon_tests/`.  
- The sequence here is coherent as a late InceptionV1 pipeline slice: `Branch_3 + Mixed_5c concat -> AvgPool -> logits conv/squeeze -> Softmax`.
