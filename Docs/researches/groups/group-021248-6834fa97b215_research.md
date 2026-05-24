### `056.tflite`
- **Purpose/role:** Large EfficientDet block snapshot; appears to cover `efficientnet-lite0/blocks_15` depthwise+BN+ReLU path and still carries detector export tail markers.
- **Key symbols/config:** `TFL3`, `MLIR Converted`, `TFLite_Detection_PostProcess`, `efficientnet-lite0/blocks_15/{depthwise_conv2d,tpu_batch_normalization,Relu6,conv2d}`.
- **Dependencies/risks/study notes:** Depends on TFLite runtime + custom postprocess op handling; very weight-heavy binary, so mismatch risk is mostly quantization tensor ordering and custom-op availability.

### `058.tflite`
- **Purpose/role:** FPN resample/conv branch around `cell_0/fnode1/resample_0_2_6` plus downstream EfficientNet bridge tensors.
- **Key symbols/config:** `.../bn/FusedBatchNormV3`, `.../conv2d/BiasAdd`, `.../conv2d/Conv2D`, `class_net/.../depthwise`, `efficientnet-lite0/blocks_15/.../conv2d_1/Conv2D1`.
- **Dependencies/risks/study notes:** Uses BN-folded conv naming; verify shape compatibility at `resample_0_2_6` junction and postprocess custom op support.

### `059.tflite`
- **Purpose/role:** Same pattern as 058 but for `cell_0/fnode5/resample_0_2_10`.
- **Key symbols/config:** `fnode5/resample_0_2_10/{bn,conv2d/bias,BiasAdd,Conv2D}` with shared `class_net/.../depthwise`.
- **Dependencies/risks/study notes:** Integration risk is incorrect FPN level routing (pyramid index mismatch) rather than operator absence.

### `060.tflite`
- **Purpose/role:** `fnode2/resample_0_1_7` branch plus linkage to `efficientnet-lite0/blocks_10/Add`.
- **Key symbols/config:** `.../bn/FusedBatchNormV3`, `.../conv2d/Conv2D`; explicit `blocks_10/Add`.
- **Dependencies/risks/study notes:** Check additive merge precision/scale near `blocks_10/Add`; custom postprocess still present.

### `061.tflite`
- **Purpose/role:** `fnode4/resample_0_1_9` analog of 060.
- **Key symbols/config:** `fnode4/resample_0_1_9/{bn,bias,BiasAdd,Conv2D}` + `efficientnet-lite0/blocks_10/Add`.
- **Dependencies/risks/study notes:** Same FPN merge sensitivity; verify tensor rank/stride consistency in resample edge.

### `062.tflite`
- **Purpose/role:** `fnode3/resample_0_0_8` and explicit `resample_p6` conv branch.
- **Key symbols/config:** `resample_p6/{bn,conv2d/bias,BiasAdd,Conv2D}` + `fnode3/resample_0_0_8/...`.
- **Dependencies/risks/study notes:** Important for P6 generation path; pooling-vs-conv route consistency is the main validation target.

### `063.tflite`
- **Purpose/role:** `fnode0/op_after_combine5` depthwise+ReLU/add stage.
- **Key symbols/config:** `op_after_combine5/conv/separable_conv2d/depthwise`, `op_after_combine5/Relu6`, `add_n/add`.
- **Dependencies/risks/study notes:** Depthwise kernel layout is critical; inspect channel multiplier assumptions in backend.

### `064.tflite`
- **Purpose/role:** Minimal slice for `resample_p6/max_pooling2d/MaxPool` and companion `resample_p6` conv block.
- **Key symbols/config:** `resample_p6/max_pooling2d/MaxPool`, `resample_p6/conv2d/...`.
- **Dependencies/risks/study notes:** Good sanity target for pooling correctness and boundary padding behavior.

### `065.tflite`
- **Purpose/role:** Pure pooling handoff between `resample_p7/max_pooling2d_1` and `resample_p6/max_pooling2d`.
- **Key symbols/config:** Two `MaxPool` ops, no heavy conv payload.
- **Dependencies/risks/study notes:** Backend pooling kernel and stride/pad semantics are the only meaningful risk surface.

### `066.tflite`
- **Purpose/role:** Resize path test for `cell_0/fnode0/resample_1_4_5` + `resample_p7/max_pooling2d_1`.
- **Key symbols/config:** `ResizeNearestNeighbor` and explicit `.../ResizeNearestNeighbor/size` tensor.
- **Dependencies/risks/study notes:** Nearest-neighbor coordinate mode and integer size tensor handling are key.

### `067.tflite`
- **Purpose/role:** `fnode0/op_after_combine5` add+ReLU slice with upstream resize and p6 maxpool.
- **Key symbols/config:** `op_after_combine5/Relu6`, `add_n/add`, `resample_1_4_5/ResizeNearestNeighbor`.
- **Dependencies/risks/study notes:** Merge ordering and activation placement should be verified against expected graph topology.

### `068.tflite`
- **Purpose/role:** `fnode0/op_after_combine5` depthwise conv focus file.
- **Key symbols/config:** `.../conv/separable_conv2d/depthwise1`, `class_net/.../depthwise63`, plus `Relu6`/`add`.
- **Dependencies/risks/study notes:** Depthwise weight packing/version compatibility is the main backend risk.

### `069.tflite`
- **Purpose/role:** BN/pointwise conv portion of `fnode0/op_after_combine5`.
- **Key symbols/config:** `.../bn/FusedBatchNormV3`, `.../conv/bias`, `.../conv/BiasAdd`, `.../conv/separable_conv2d`.
- **Dependencies/risks/study notes:** BN folding numerics and bias application order should be checked.

### `070.tflite`
- **Purpose/role:** `fnode1/resample_1_5_6` resize + carryover of `fnode0/op_after_combine5` conv block.
- **Key symbols/config:** `ResizeNearestNeighbor/size` tensor and `op_after_combine5` BN/conv names.
- **Dependencies/risks/study notes:** Cross-level feature handoff correctness (fnode0→fnode1) is the likely integration pitfall.

### `071.tflite`
- **Purpose/role:** `fnode1/op_after_combine6` add+ReLU stage plus resample sources.
- **Key symbols/config:** `op_after_combine6/Relu6`, `add_n/add`, `resample_0_2_6` BN/conv path.
- **Dependencies/risks/study notes:** Validate that both resize and conv-resample inputs are fused in intended order.

### `072.tflite`
- **Purpose/role:** Depthwise portion of `fnode1/op_after_combine6`.
- **Key symbols/config:** `.../conv/separable_conv2d/depthwise1`, `class_net/.../depthwise62`, `Relu6/add`.
- **Dependencies/risks/study notes:** Same depthwise kernel-format checks as 068, but at fnode1 feature scale.

### `073.tflite`
- **Purpose/role:** BN/conv trunk for `fnode1/op_after_combine6`.
- **Key symbols/config:** `.../bn/FusedBatchNormV3`, `.../conv/BiasAdd`, `.../conv/separable_conv2d`.
- **Dependencies/risks/study notes:** Numeric drift risk is mostly BN+bias fold and precision mode differences.

### `074.tflite`
- **Purpose/role:** `fnode2/resample_1_6_7` resize helper + `fnode1/op_after_combine6` conv references.
- **Key symbols/config:** `ResizeNearestNeighbor` with `size` tensor; reuse of fnode1 conv block symbols.
- **Dependencies/risks/study notes:** Coordinate mapping for resize at this pyramid level is critical.

### `075.tflite`
- **Purpose/role:** `fnode2/op_after_combine7` add+ReLU with incoming `resample_1_6_7` and `resample_0_1_7`.
- **Key symbols/config:** `op_after_combine7/Relu6`, `add_n/add`, `resample_0_1_7/.../Conv2D`.
- **Dependencies/risks/study notes:** Multi-input combine node wiring is primary verification point.

### `076.tflite`
- **Purpose/role:** Depthwise stage for `fnode2/op_after_combine7`.
- **Key symbols/config:** `.../separable_conv2d/depthwise1`, `class_net/.../depthwise61`.
- **Dependencies/risks/study notes:** Confirm depthwise channel alignment and activation post-order.

### `077.tflite`
- **Purpose/role:** BN/conv stage for `fnode2/op_after_combine7`.
- **Key symbols/config:** `.../bn`, `.../conv/bias`, `.../conv/BiasAdd`, `.../separable_conv2d`.
- **Dependencies/risks/study notes:** Same BN-fold/back-end precision concerns; good candidate for numeric regression check.

### `078.tflite`
- **Purpose/role:** `fnode3/resample_1_7_8` resize setup plus `fnode2/op_after_combine7` conv context.
- **Key symbols/config:** `ResizeNearestNeighbor/size` and reused fnode2 op symbols.
- **Dependencies/risks/study notes:** Resize shape tensor correctness is key when moving to higher pyramid levels.

### `079.tflite`
- **Purpose/role:** `fnode3/op_after_combine8` add+ReLU with `resample_0_0_8` source.
- **Key symbols/config:** `op_after_combine8/Relu6`, `add_n/add`, `resample_0_0_8/.../Conv2D`.
- **Dependencies/risks/study notes:** Input path selection (resample vs direct) should be validated in graph trace.

### `080.tflite`
- **Purpose/role:** Depthwise stage for `fnode3/op_after_combine8`.
- **Key symbols/config:** `.../depthwise1`, `class_net/.../depthwise60`.
- **Dependencies/risks/study notes:** Depthwise kernel backend parity test similar to 068/072/076.

### `081.tflite`
- **Purpose/role:** BN/conv stage for `fnode3/op_after_combine8`.
- **Key symbols/config:** `.../bn/FusedBatchNormV3`, `.../conv/BiasAdd`, `.../separable_conv2d`.
- **Dependencies/risks/study notes:** Bias-add ordering and quant scale propagation are likely failure points.

### `082.tflite`
- **Purpose/role:** `fnode4/resample_2_8_9/max_pooling2d_2` plus fnode3 conv block references.
- **Key symbols/config:** `max_pooling2d_2/MaxPool`, `fnode3/op_after_combine8/...`.
- **Dependencies/risks/study notes:** Pooling transition to next level should be checked for stride/pad exactness.

### `083.tflite`
- **Purpose/role:** `fnode4/add_n/add` merge file plus inputs from `fnode2/op_after_combine7` and `fnode4/resample_0_1_9`.
- **Key symbols/config:** `fnode4/add_n/add`, `resample_0_1_9/.../Conv2D`.
- **Dependencies/risks/study notes:** Multi-branch merge consistency across distant nodes is the key integration risk.

### `084.tflite`
- **Purpose/role:** `fnode4/op_after_combine9` ReLU+add_1 stage with maxpool/add helper ops.
- **Key symbols/config:** `op_after_combine9/Relu6`, `add_n/add_1`, `max_pooling2d_2/MaxPool`, `add_n/add`.
- **Dependencies/risks/study notes:** Distinguish `add` vs `add_1` semantics in test assertions.

### `085.tflite`
- **Purpose/role:** Depthwise stage for `fnode4/op_after_combine9`.
- **Key symbols/config:** `.../depthwise1`, `class_net/.../depthwise59`, plus `Relu6/add_1`.
- **Dependencies/risks/study notes:** Same depthwise backend sensitivity; use for per-level kernel correctness checks.

### `086.tflite`
- **Purpose/role:** BN/conv stage for `fnode4/op_after_combine9`.
- **Key symbols/config:** `.../bn`, `.../conv/bias`, `.../conv/separable_conv2d`.
- **Dependencies/risks/study notes:** Numeric regression likely from BN/bias fusion at this scale.

### `087.tflite`
- **Purpose/role:** `fnode5/resample_2_9_10/max_pooling2d_3` helper + fnode4 conv context.
- **Key symbols/config:** `max_pooling2d_3/MaxPool` and reused fnode4 op symbols.
- **Dependencies/risks/study notes:** Primarily pooling op conformance and correct pyramid downsampling ratio.

### `088.tflite`
- **Purpose/role:** `fnode5/add_n/add` merge with inputs from `fnode1/op_after_combine6` and `fnode5/resample_0_2_10`.
- **Key symbols/config:** `fnode5/add_n/add`, `resample_0_2_10/.../Conv2D`.
- **Dependencies/risks/study notes:** Cross-node branch merge is the central integration check.

### `089.tflite`
- **Purpose/role:** `fnode5/op_after_combine10` ReLU+add_1 plus maxpool/add helper chain.
- **Key symbols/config:** `op_after_combine10/Relu6`, `add_n/add_1`, `max_pooling2d_3/MaxPool`, `add_n/add`.
- **Dependencies/risks/study notes:** Ensure add-node indexing and activation placement are preserved.

### `090.tflite`
- **Purpose/role:** Depthwise stage for `fnode5/op_after_combine10`.
- **Key symbols/config:** `.../depthwise1`, `class_net/.../depthwise58`.
- **Dependencies/risks/study notes:** Backend depthwise path validation at deeper FPN level.

### `091.tflite`
- **Purpose/role:** BN/conv stage for `fnode5/op_after_combine10`.
- **Key symbols/config:** `.../bn/FusedBatchNormV3`, `.../conv/BiasAdd`, `.../separable_conv2d`.
- **Dependencies/risks/study notes:** BN-folding precision and bias-add correctness remain primary risks.

### `092.tflite`
- **Purpose/role:** `fnode6/resample_2_10_11/max_pooling2d_4` helper + fnode5 conv context.
- **Key symbols/config:** `max_pooling2d_4/MaxPool`, reused fnode5 `op_after_combine10` symbols.
- **Dependencies/risks/study notes:** Pooling edge handling at low-resolution maps is key to verify.

### `093.tflite`
- **Purpose/role:** `fnode6/add_n/add` merge, plus references to `fnode0/op_after_combine5` and `resample_p6/max_pooling2d`.
- **Key symbols/config:** `fnode6/add_n/add`, `resample_p6/max_pooling2d/MaxPool`.
- **Dependencies/risks/study notes:** Mixes distant branches; graph wiring and tensor shape agreement are main concerns.

### `094.tflite`
- **Purpose/role:** `fnode6/op_after_combine11` ReLU+add_1, with maxpool/add helper ops.
- **Key symbols/config:** `op_after_combine11/Relu6`, `add_n/add_1`, `max_pooling2d_4/MaxPool`, `add_n/add`.
- **Dependencies/risks/study notes:** Good checkpoint for verifying combine-stage sequencing.

### `095.tflite`
- **Purpose/role:** Depthwise stage for `fnode6/op_after_combine11`.
- **Key symbols/config:** `.../depthwise1`, `class_net/.../depthwise57`.
- **Dependencies/risks/study notes:** Same depthwise kernel packing/stride assumptions apply.

### `096.tflite`
- **Purpose/role:** BN/conv stage for `fnode6/op_after_combine11`.
- **Key symbols/config:** `.../bn`, `.../conv/bias`, `.../conv/separable_conv2d`.
- **Dependencies/risks/study notes:** BN+bias fold verification needed; postprocess custom op still present in export footer.

### `097.tflite`
- **Purpose/role:** `fnode7/resample_1_11_12/max_pooling2d_5` plus fnode6 conv context.
- **Key symbols/config:** `max_pooling2d_5/MaxPool`, reused `fnode6/op_after_combine11`.
- **Dependencies/risks/study notes:** Final pyramid downsample path; sensitive to pooling/kernel config mismatches.

### `098.tflite`
- **Purpose/role:** `fnode7/op_after_combine12` ReLU+add with `resample_p7/max_pooling2d_1` lineage.
- **Key symbols/config:** `op_after_combine12/Relu6`, `add_n/add`, `resample_p7/max_pooling2d_1/MaxPool`.
- **Dependencies/risks/study notes:** Final combine node behavior should be compared against expected FPN top-level outputs.

### `099.tflite`
- **Purpose/role:** Depthwise stage for `fnode7/op_after_combine12`.
- **Key symbols/config:** `.../depthwise1`, `class_net/.../depthwise56`.
- **Dependencies/risks/study notes:** Depthwise correctness at smallest spatial map is a common backend stress point.

### `100.tflite`
- **Purpose/role:** BN/conv stage for `fnode7/op_after_combine12`.
- **Key symbols/config:** `.../bn/FusedBatchNormV3`, `.../conv/BiasAdd`, `.../separable_conv2d`.
- **Dependencies/risks/study notes:** Same numeric risks; validates final FPN head pre-output conv path.

### `101.tflite`
- **Purpose/role:** `cell_1/fnode0/resample_1_4_5/ResizeNearestNeighbor` plus carryover from `fnode7/op_after_combine12`.
- **Key symbols/config:** resize op with explicit `size` tensor and fnode7 BN/conv symbols.
- **Dependencies/risks/study notes:** Confirms inter-cell handoff from cell_0 to cell_1 with nearest-neighbor resize.

### `102.tflite`
- **Purpose/role:** `cell_1/fnode0/op_after_combine5` ReLU+add stage with `cell_1/fnode0/resample_1_4_5` and `fnode6` conv inputs.
- **Key symbols/config:** `cell_1/fnode0/op_after_combine5/{Relu6,add_n/add}`, `resample_1_4_5/ResizeNearestNeighbor`, `fnode6/op_after_combine11/...`.
- **Dependencies/risks/study notes:** First clear cell_1 combine checkpoint; validate cross-cell tensor naming/path resolution and combine arithmetic.


