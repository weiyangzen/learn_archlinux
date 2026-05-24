### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/140.tflite`
- **Purpose:** Large TFLite fixture from the YOLOX test corpus, centered on a transpose path.
- **Important symbols/config:** `TFL3`, `serving_default`, `main`, `model_6/tf.compat.v1.transpose_16/transpose1`, `arith.constant10`, `arith.constant11`, `tfl.pseudo_qconst1`, `MLIR Converted.`  
  Size/hash: `233904` bytes, `sha256 55cfc9e15bca8d32be7cb5683a65f7d2231e97324deecc2c2ae2e005c33ff328`.
- **Dependencies:** TFLite FlatBuffer runtime; support for transpose and constant/quantized-constant materialization.
- **Integration role:** Likely a backend regression fixture for the teflon target’s handling of transpose-heavy YOLOX subgraphs.
- **Risks:** Opaque binary diffability; unusually large vs neighboring fixtures can hide unintended payload changes; tensor shapes/types are not visible from raw strings.
- **Study notes:** Decode with `flatc`/Netron or TFLite interpreter op introspection to verify exact operator list, tensor metadata, and quantization params.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/141.tflite`
- **Purpose:** Minimal fixture introducing scatter-update behavior plus transpose.
- **Important symbols/config:** `TFL3`, `serving_default`, `main`, `model_6/tf.tensor_scatter_nd_update_2/TensorScatterUpdate`, `model_6/tf.compat.v1.transpose_16/transpose1`, `tfl.pseudo_qconst2`, `MLIR Converted.`  
  Size/hash: `1232` bytes, `sha256 827666a920e5b25c4b5b3393b777e8e3d40136019621c7582f10009866b4f206`.
- **Dependencies:** TFLite runtime with TensorScatterUpdate and transpose support.
- **Integration role:** Targeted test artifact for scatter-update op compatibility in this pipeline.
- **Risks:** Small binary but op support/version mismatches can cause runtime failures; limited introspection from strings alone.
- **Study notes:** Confirm builtin/custom op mapping and op versions in the interpreter used by gallium/teflon tests.

### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/142.tflite`
- **Purpose:** Expanded scatter/transpose variant with multiple scatter-update nodes.
- **Important symbols/config:** `TFL3`, `serving_default`, `main`, `TensorScatterUpdate1`, `TensorScatterUpdate`, `model_6/tf.compat.v1.transpose_16/transpose`, `MLIR Converted.`  
  Size/hash: `1328` bytes, `sha256 fee8abe20a65847cec827d42085f7f1945599a53192c721b44766ae8c9ed5c00`.
- **Dependencies:** TFLite runtime support for chained scatter updates and transpose.
- **Integration role:** Likely sequence/ordering coverage where two scatter-update stages are exercised in one subgraph.
- **Risks:** Chained stateful-style updates are sensitive to backend op semantics and buffer handling; no direct visibility into indices/update tensor constraints from this dump.
- **Study notes:** Inspect full flatbuffer graph to verify execution order, tensor aliasing, and whether this fixture is intended to catch backend-specific scatter behavior.
