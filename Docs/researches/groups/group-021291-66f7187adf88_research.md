### `034.tflite`
- **Purpose:** Appears to be a quantized MobileNetV2 shard for `expanded_conv_9` project path, likely used as a backend conformance fixture rather than a full model.
- **Important symbols/config:** `TFL3` header, `TOCO Converted.`, `MobilenetV2/expanded_conv_9/project/add_fold`, `.../project/Conv2D_Fold_bias`, `.../project/weights_quant/FakeQuantWithMinMaxVars`, `.../depthwise/Relu6`.
- **Dependencies:** Consumes a prior `depthwise/Relu6` tensor and folded quantized weights/bias for project conv.
- **Integration role:** Produces `expanded_conv_9/project/add_fold`, which is referenced by later shards.
- **Risks:** Binary-only artifact; if converter/version changes, name and quant params can drift and silently break fixture expectations.
- **Study notes:** Use a TFLite flatbuffer inspector/Netron to confirm exact op list and tensor shapes (not visible in the excerpt).

### `035.tflite`
- **Purpose:** Small residual/add-focused shard around block 9.
- **Important symbols/config:** `MobilenetV2/expanded_conv_9/add`, `MobilenetV2/expanded_conv_8/add`, `MobilenetV2/expanded_conv_9/project/add_fold`.
- **Dependencies:** Links previous residual path (`expanded_conv_8/add`) with block-9 project output.
- **Integration role:** Likely validates elementwise add path wiring and quantized add behavior between consecutive blocks.
- **Risks:** Add-node quant scales/zero-points must align; mismatch causes accuracy loss or saturation.
- **Study notes:** Confirm whether this shard isolates only ADD ops or includes re-quantization nodes.

### `036.tflite`
- **Purpose:** `expanded_conv_10` **expand** stage shard.
- **Important symbols/config:** `MobilenetV2/expanded_conv_10/expand/Relu6`, `.../expand/Conv2D_Fold_bias`, `.../expand/weights_quant/FakeQuantWithMinMaxVars`, input reference to `MobilenetV2/expanded_conv_9/add`.
- **Dependencies:** Takes block-9 output as input and applies quantized expand conv + ReLU6.
- **Integration role:** Starts block-10 pipeline and feeds depthwise stage in later file.
- **Risks:** Folded bias/weight quantization coupling is fragile across converter/toolchain revisions.
- **Study notes:** Inspect tensor scales for `expand` output to ensure compatibility with following depthwise shard.

### `037.tflite`
- **Purpose:** `expanded_conv_10` **depthwise** stage shard.
- **Important symbols/config:** `MobilenetV2/expanded_conv_10/depthwise/Relu6`, `.../depthwise/depthwise_Fold_bias`, `.../depthwise/weights_quant/FakeQuantWithMinMaxVars`, and `.../expand/Relu6`.
- **Dependencies:** Consumes `expanded_conv_10/expand/Relu6`.
- **Integration role:** Middle stage of block-10; bridges expand and project paths.
- **Risks:** Depthwise kernel layout/stride/padding interpretation differences can cause backend-specific errors.
- **Study notes:** Verify depthwise op attributes directly from flatbuffer metadata (not shown in snippet).

### `038.tflite`
- **Purpose:** `expanded_conv_10` **project** stage shard with folded add endpoint.
- **Important symbols/config:** `MobilenetV2/expanded_conv_10/project/add_fold`, `.../project/Conv2D_Fold_bias`, `.../project/weights_quant/FakeQuantWithMinMaxVars`, dependency on `.../depthwise/Relu6`.
- **Dependencies:** Uses block-10 depthwise output and quantized project conv params.
- **Integration role:** Produces block-10 project tensor that feeds subsequent block-11 expand.
- **Risks:** Project output quantization must match next shard input assumptions.
- **Study notes:** Compare output tensor metadata against `039.tflite` input expectations.

### `039.tflite`
- **Purpose:** `expanded_conv_11` **expand** stage shard.
- **Important symbols/config:** `MobilenetV2/expanded_conv_11/expand/Relu6`, `.../expand/Conv2D_Fold_bias`, `.../expand/weights_quant/FakeQuantWithMinMaxVars`, and dependency `MobilenetV2/expanded_conv_10/project/add_fold`.
- **Dependencies:** Starts block-11 from block-10 project output.
- **Integration role:** First step of next block in the chained fixture sequence.
- **Risks:** Cross-file tensor-name coupling (`.../project/add_fold`) is brittle if naming conventions change.
- **Study notes:** Confirm whether this shard is single-op or includes dequant/requant helper ops.

### `040.tflite`
- **Purpose:** `expanded_conv_11` **depthwise** stage shard.
- **Important symbols/config:** `MobilenetV2/expanded_conv_11/depthwise/Relu6`, `.../depthwise/depthwise_Fold_bias`, `.../depthwise/weights_quant/FakeQuantWithMinMaxVars`, plus `.../expand/Relu6`.
- **Dependencies:** Consumes block-11 expand output.
- **Integration role:** Middle stage feeding project/add path.
- **Risks:** Backend depthwise implementation differences (especially quantized accumulators) can create subtle divergences.
- **Study notes:** Validate accumulator type/range handling during backend execution tests.

### `041.tflite`
- **Purpose:** `expanded_conv_11` **project** stage shard.
- **Important symbols/config:** `MobilenetV2/expanded_conv_11/project/add_fold`, `.../project/Conv2D_Fold_bias`, `.../project/weights_quant/FakeQuantWithMinMaxVars`, and `.../depthwise/Relu6`.
- **Dependencies:** Uses block-11 depthwise result; emits folded project tensor.
- **Integration role:** Provides one operand for final residual add in next shard.
- **Risks:** If project output scale differs from residual branch scale, add path becomes error-prone.
- **Study notes:** Pair with `042.tflite` to inspect add-operand quant compatibility.

### `042.tflite`
- **Purpose:** Small residual/add shard for block 11 endpoint.
- **Important symbols/config:** `MobilenetV2/expanded_conv_11/add`, `MobilenetV2/expanded_conv_10/project/add_fold`, `MobilenetV2/expanded_conv_11/project/add_fold`.
- **Dependencies:** Combines previous block project output with current block project output.
- **Integration role:** Likely validates residual connection merge and closes this fixture chain.
- **Risks:** Add op sensitivity to scale/zero-point mismatch; easy to regress when changing quantization tooling.
- **Study notes:** This is a good minimal target for debugging quantized ADD correctness in the teflon test path.
