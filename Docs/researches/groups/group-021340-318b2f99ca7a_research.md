### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/090.tflite`

- **Purpose:** YOLOX op-level test artifact for one graph slice, likely a quantized conv+add+relu stage pairing.
- **Important symbols/config:** `TFL3`, `MLIR Converted.`, `serving_default`; op names include  
  `model_6/tf.nn.relu_67/...convolution_70...Const_63` and  
  `model_6/tf.nn.relu_63/...convolution_66...Const_65`; pseudo quant consts: `tfl.pseudo_qconst58`, `tfl.pseudo_qconst59`.
- **Dependencies:** TensorFlow Lite FlatBuffer runtime path; consumed by `test_teflon.cpp` model loader (`TEFLON_TEST_DATA/models/...`).
- **Integration role:** Discovered by recursive `.tflite` scan in `TEST_MODELS`; test name becomes `Models.Op/yolox_090` via `yolox_090 -> yolox/090.tflite`.
- **Risks:** Binary-only fixture (no inline schema/shape comments); quantization constants are opaque; backend/compiler changes can regress this specific fused subgraph behavior.
- **Study notes:** Confirm tensor shapes/quant params with `flatc`/Netron; run isolated case via gtest filter; use `TEFLON_DUMP_OUTPUT=1` to inspect CPU vs NPU mismatch.

---

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/091.tflite`

- **Purpose:** Another YOLOX op-level slice, larger than 090, likely exercising a later conv/add/relu pair.
- **Important symbols/config:** `TFL3`, `MLIR Converted.`, `serving_default`; op names include  
  `relu_68/...convolution_74...Const_59` and  
  `relu_67/...convolution_70...Const_63`; pseudo quant consts: `tfl.pseudo_qconst56`, `tfl.pseudo_qconst57`.
- **Dependencies:** Same TFLite model execution path through teflon test executor.
- **Integration role:** Enumerated as `Models.Op/yolox_091`; CI signal exists: listed as fail on `rocket-rk3588` (`Models.Op/yolox_091,Fail`).
- **Risks:** High complexity/size vs neighbors increases regression surface; known CI failure on at least one target implies backend sensitivity.
- **Study notes:** Compare with 090 (shared `relu_67` branch) to localize incremental failure cause; inspect operator partitioning/delegation decisions.

---

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/092.tflite`

- **Purpose:** YOLOX slice that introduces concatenation (`tf.concat_12`) with a conv/add/relu input branch.
- **Important symbols/config:** `TFL3`, `MLIR Converted.`, `serving_default`; symbols include  
  `model_6/tf.nn.relu_64/...convolution_67...Const_60` and `model_6/tf.concat_12/concat`; pseudo quant consts: `tfl.pseudo_qconst54`, `tfl.pseudo_qconst55`.
- **Dependencies:** TFLite runtime + teflon CPU/NPU comparison harness.
- **Integration role:** Enumerated as `Models.Op/yolox_092`; CI signal exists: `rocket-rk3588-fails.txt` contains `Models.Op/yolox_092,Fail`.
- **Risks:** Concat adds shape/alignment constraints across inputs; if producer quant/shape metadata diverges, concat-stage mismatches can occur.
- **Study notes:** Inspect concat input tensor metadata first (rank/axis/scale/zero-point consistency), then upstream producer outputs.

---

### FILE: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/093.tflite`

- **Purpose:** Very small YOLOX glue model focused on `tf.concat_14`, combining two upstream relu branches.
- **Important symbols/config:** `TFL3`, `MLIR Converted.`, `serving_default`; symbols include  
  `model_6/tf.concat_14/concat`, plus references to upstream branches  
  `relu_64/...convolution_67...Const_60` and `relu_68/...convolution_74...Const_59`.
- **Dependencies:** Same teflon model execution pipeline; no pseudo-qconst strings were visible in extracted text.
- **Integration role:** Enumerated as `Models.Op/yolox_093` by the generic models test scanner.
- **Risks:** As a concat-only/near-concat node (inferred from symbols and tiny size), failures are likely metadata/shape routing issues rather than arithmetic kernel issues.
- **Study notes:** Use this file as a minimal repro for concat behavior independent of heavier conv subgraphs; compare behavior against 092/094 neighbors for boundary-stage debugging.
