## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/015.tflite`

- **Purpose**
  - TensorFlow Lite (`TFL3`) binary test model fragment for InceptionV1 path(s), likely used by Gallium Teflon tests to validate inference on folded/quantized conv subgraphs.
  - Contains a `main` subgraph and `MLIR Converted.` marker.

- **Important symbols / configuration**
  - Embedded node/tensor names include:
    - `Mixed_3c/Branch_1/Conv2d_0a_1x1/...`
    - `Mixed_3c/Branch_1/Conv2d_0b_3x3/...`
    - `BatchNorm_Fold/bias`
    - `Conv2D_Fold`
    - `weights_quant/FakeQuantWithMinMaxVars`
    - Cross-links to `Mixed_5c/...` branch names in fused op naming.
  - File size: **223,696 bytes** (largest among the two here), consistent with substantial constant weight payload.

- **Dependencies**
  - Requires TensorFlow Lite FlatBuffer loader/runtime support.
  - Consumed by Mesa Gallium Teflon test harness (model asset only; no executable metadata in file).

- **Integration role**
  - Acts as a branch-specific InceptionV1 fixture emphasizing folded Conv+BN and quantization-related tensor state.
  - Likely complements nearby numbered model shards as part of a matrix of op-pattern tests.

- **Risks**
  - Binary-only artifact is hard to review/diff; regressions can be opaque.
  - Converter-coupled (`MLIR Converted`) naming/layout may shift across TF versions.
  - Quantization calibration metadata (`FakeQuantWithMinMaxVars`) can cause backend mismatches if interpreter/backend expectations differ.

- **Study notes**
  - Best decoded with TFLite FlatBuffer schema tools (`flatc`/model analyzer) for exact op/tensor shapes and quant params.
  - Compare with adjacent numbered inception files to map full branch coverage and expected outputs.


## FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/inception/016.tflite`

- **Purpose**
  - Another `TFL3` InceptionV1 test fragment, much smaller, focused on a narrow subgraph around Branch_2 1x1 conv and concat linkage.
  - Also carries `MLIR Converted.` marker and `main` subgraph.

- **Important symbols / configuration**
  - Embedded names include:
    - `Mixed_3c/Branch_2/Conv2d_0a_1x1/...`
    - `BatchNorm_Fold/bias`
    - `Conv2D_Fold`
    - `weights_quant/FakeQuantWithMinMaxVars`
    - `Mixed_3b/concat`
  - File size: **9,760 bytes**, indicating a compact fixture (likely a targeted op slice).

- **Dependencies**
  - Same TFLite runtime/FlatBuffer dependency path.
  - Loaded by Gallium Teflon tests as static model data.

- **Integration role**
  - Appears to specifically exercise Branch_2 folded 1x1 conv path and its concat-related connectivity (`Mixed_3b/concat` naming).
  - Likely paired with larger/sibling shards (e.g., 015) to cover other Inception branches.

- **Risks**
  - Small shard may overfit a narrow graph pattern and miss broader integration behavior.
  - Binary-only updates are non-transparent; naming can drift with converter changes.
  - Quantization/folding assumptions may diverge across backends.

- **Study notes**
  - Use schema-based decoding to confirm exact input/output tensors and op list.
  - Useful as a “minimal repro” candidate when debugging Branch_2/concat backend issues due its small size.
