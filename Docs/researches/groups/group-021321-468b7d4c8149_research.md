### `070.tflite`
- **Purpose:** Appears to be an early feature-extractor conv block shard (large weight blob, `conv2d/BiasAdd`, `Conv2D`, depthwise references, `out_relu/Relu6` lineage).
- **Key symbols/integration:** `serving_default`; upstream MobileNetV2-FPN stem names; likely feeds later resize/add/separable blocks.
- **Risks/study notes:** Very large embedded constants; hard to diff semantically without FlatBuffer tooling (`flatc`/Netron).

### `071.tflite`
- **Purpose:** `up_sampling2d/resize/ResizeBilinear` + `up_sampling2d/mul` stage.
- **Key symbols/integration:** Consumes prior conv feature map (`conv2d/.../bias1` lineage) and produces upsampled feature for fusion.
- **Risks/study notes:** Resize semantics (align corners/half-pixel) are backend-sensitive.

### `072.tflite`
- **Purpose:** Residual/fusion add (`tf.__operators__.add/AddV2`) plus `conv2d_1` branch references.
- **Key symbols/integration:** Inputs include `ResizeBilinear` output and `conv2d_1/.../BiasAdd`; likely FPN merge.
- **Risks/study notes:** Quantization scale consistency across add inputs is critical.

### `073.tflite`
- **Purpose:** `separable_conv2d/.../depthwise2` stage with additive fusion (`AddV2`) linkage.
- **Key symbols/integration:** Depthwise kernel tensors + prior add branch names.
- **Risks/study notes:** Depthwise channel multiplier/layout mismatches are common backend failure points.

### `074.tflite`
- **Purpose:** Full separable block shard (`re_lu`, `FusedBatchNormV3`, `separable_conv2d/BiasAdd`, depthwise refs).
- **Key symbols/integration:** Acts as a feature-transform stage after earlier merge path.
- **Risks/study notes:** BN folding assumptions and fused bias handling should be verified in teflon path.

### `075.tflite`
- **Purpose:** Second upsample path (`up_sampling2d_1/ResizeBilinear`, `.../mul`).
- **Key symbols/integration:** Consumes outputs of the preceding separable block (`re_lu...separable_conv2d...` lineage).
- **Risks/study notes:** Same resize-mode sensitivity as `071`.

### `076.tflite`
- **Purpose:** Another fusion add (`add_1/AddV2`) with `conv2d_2` branch.
- **Key symbols/integration:** Joins `up_sampling2d_1` path and `conv2d_2` path.
- **Risks/study notes:** Input tensor quant params must match or requantize correctly.

### `077.tflite`
- **Purpose:** `separable_conv2d_1/.../depthwise2` stage after `add_1`.
- **Key symbols/integration:** Continuation of backbone/FPN refinement.
- **Risks/study notes:** Depthwise op support/packing remains a key backend conformance check.

### `078.tflite`
- **Purpose:** Separable block with `re_lu_1`, `batch_normalization_1`, and `separable_conv2d_1` symbols.
- **Key symbols/integration:** Introduces shared names linking toward regression branch (`kpt_regress_0/...depthwise` appears in symbol chain).
- **Risks/study notes:** Multi-branch naming suggests graph slicing complexity; map tensors carefully.

### `079.tflite`
- **Purpose:** Third upsample path (`up_sampling2d_2/ResizeBilinear`, `mul`).
- **Key symbols/integration:** Takes `re_lu_1...separable_conv2d_1` output lineage.
- **Risks/study notes:** Potential precision drift across repeated upsample+fuse cycles.

### `080.tflite`
- **Purpose:** Fusion add (`add_2/AddV2`) with `conv2d_3` branch.
- **Key symbols/integration:** Combines upsampled features and `conv2d_3` features.
- **Risks/study notes:** Add saturation/clamping under int8 is worth validating.

### `081.tflite`
- **Purpose:** `separable_conv2d_2/.../depthwise1` shard tied to `add_2`.
- **Key symbols/integration:** Refinement stage before branching into task heads.
- **Risks/study notes:** Depthwise stride/padding exactness affects keypoint localization quality.

### `082.tflite`
- **Purpose:** Separable block (`re_lu_2`, `batch_normalization_2`, `separable_conv2d_2`) with depthwise refs.
- **Key symbols/integration:** Likely final shared trunk before center/heatmap/regression heads.
- **Risks/study notes:** Check fused activation ranges against quant scales.

### `083.tflite`
- **Purpose:** `center_0/separable_conv2d_3/.../depthwise1` head-specific depthwise stage.
- **Key symbols/integration:** Consumes shared trunk outputs (`re_lu_2...` chain).
- **Risks/study notes:** Head-specific slicing means tensor routing errors are easy to introduce.

### `084.tflite`
- **Purpose:** Full `center_0/separable_conv2d_3` block (`re_lu_3`, bias/add, separable conv).
- **Key symbols/integration:** Center head feature production.
- **Risks/study notes:** Large constants indicate learned head filters; verify per-head quant params.

### `085.tflite`
- **Purpose:** `center_0/conv2d_4` projection (`Conv2D`, `BiasAdd`).
- **Key symbols/integration:** Converts center features to logits/map precursor.
- **Risks/study notes:** Final projection channels must match downstream post-processing expectations.

### `086.tflite`
- **Purpose:** `Sigmoid_1` activation over `center_0/conv2d_4` output.
- **Key symbols/integration:** Produces normalized center probabilities.
- **Risks/study notes:** Sigmoid LUT/approximation precision affects peak confidence.

### `087.tflite`
- **Purpose:** `truediv_2;add_11` arithmetic stage on sigmoid-derived tensor(s).
- **Key symbols/integration:** Early post-processing transform before reshape/argmax chain.
- **Risks/study notes:** Embedded lookup-like data suggests quantized math tables; check exact constants.

### `088.tflite`
- **Purpose:** `Reshape_2` of `truediv_2;add_11`.
- **Key symbols/integration:** Prepares tensor rank/layout for `ArgMax`.
- **Risks/study notes:** Shape metadata errors cascade into all subsequent coordinate decode ops.

### `089.tflite`
- **Purpose:** `ArgMax` over `Reshape_2`.
- **Key symbols/integration:** Picks peak index location(s) from center heatmap-like tensor.
- **Risks/study notes:** Axis config (`ArgMax/dimension`) must match expected flattened layout.

### `090.tflite`
- **Purpose:** `floordiv` on argmax indices.
- **Key symbols/integration:** Converts flattened index into coordinate component.
- **Risks/study notes:** Integer division behavior/sign handling should be backend-checked.

### `091.tflite`
- **Purpose:** `Cast_4` from `floordiv`.
- **Key symbols/integration:** Type alignment for subsequent quantize/arith.
- **Risks/study notes:** Cast saturation/rounding semantics can differ on some accelerators.

### `092.tflite`
- **Purpose:** `tfl.quantize1` on `Cast_4`.
- **Key symbols/integration:** Re-quantizes coordinate component for later ops.
- **Risks/study notes:** Scale/zero-point correctness is essential for decoded coordinate accuracy.

### `093.tflite`
- **Purpose:** `Reshape_4` from `floordiv`.
- **Key symbols/integration:** Parallel shape path used in stack/coordinate assembly.
- **Risks/study notes:** Keep shape branch consistent with cast/quant branch.

### `094.tflite`
- **Purpose:** `mul` with `floordiv` and constant.
- **Key symbols/integration:** Likely recovers row/column decomposition factor.
- **Risks/study notes:** Constant interpretation (stride/width) should be verified.

### `095.tflite`
- **Purpose:** `sub_4` combining argmax and multiplied term.
- **Key symbols/integration:** Computes complementary coordinate component.
- **Risks/study notes:** Off-by-one/index-origin mistakes are a common failure mode.

### `096.tflite`
- **Purpose:** `Cast_5` from `sub_4`.
- **Key symbols/integration:** Type adaptation before quantize.
- **Risks/study notes:** Same cast semantic caveats as `091`.

### `097.tflite`
- **Purpose:** `tfl.quantize2` on `Cast_5`.
- **Key symbols/integration:** Quantized coordinate branch 2.
- **Risks/study notes:** Match scale with corresponding add/sub postprocess branches.

### `098.tflite`
- **Purpose:** `Reshape_5` from `sub_4`.
- **Key symbols/integration:** Shape-compatible path for stack assembly.
- **Risks/study notes:** Shape mismatch with `Reshape_4` breaks coordinate pairing.

### `099.tflite`
- **Purpose:** `stack` combines `Reshape_5` and `Reshape_4` (producing `Reshape_3` lineage).
- **Key symbols/integration:** Builds coordinate tuples.
- **Risks/study notes:** Stack axis/order determines `(x,y)` vs `(y,x)` interpretation.

### `100.tflite`
- **Purpose:** `kpt_heatmap_0/separable_conv2d_4/.../depthwise1` head depthwise stage.
- **Key symbols/integration:** Starts keypoint heatmap head from shared trunk.
- **Risks/study notes:** Head split must preserve tensor alignment with center/regress paths.

### `101.tflite`
- **Purpose:** Full `kpt_heatmap_0/separable_conv2d_4` block (`re_lu_4`, bias/add, separable conv).
- **Key symbols/integration:** Produces task-specific feature map for heatmaps.
- **Risks/study notes:** Head-specific quant tuning may differ from shared trunk.

### `102.tflite`
- **Purpose:** `kpt_heatmap_0/conv2d_5` projection (`Conv2D`,`BiasAdd`).
- **Key symbols/integration:** Generates heatmap logits channels.
- **Risks/study notes:** Output channel count must match keypoint count expectation.

### `103.tflite`
- **Purpose:** `Sigmoid` on heatmap logits.
- **Key symbols/integration:** Converts heatmap logits to probabilities.
- **Risks/study notes:** Numeric precision around peaks impacts keypoint pick quality.

### `104.tflite`
- **Purpose:** `Sigmoid1` (likely pass-through/secondary alias from sigmoid path).
- **Key symbols/integration:** Feeds later GatherNd-based keypoint value extraction.
- **Risks/study notes:** Redundant activation nodes can confuse graph slicing if names collide.

### `105.tflite`
- **Purpose:** `Sigmoid2` branch output.
- **Key symbols/integration:** Appears reused in later normalization/division path (`truediv_3`).
- **Risks/study notes:** Confirm branch identity vs distinct tensor when validating outputs.

### `106.tflite`
- **Purpose:** `kpt_offset_0/separable_conv2d_6/.../depthwise1` head depthwise stage.
- **Key symbols/integration:** Starts offset head from shared trunk.
- **Risks/study notes:** Offset head scale is sensitive; minor quant errors shift keypoints.

### `107.tflite`
- **Purpose:** Full `kpt_offset_0/separable_conv2d_6` block (`re_lu_6`, bias/add, separable conv).
- **Key symbols/integration:** Produces offset features.
- **Risks/study notes:** Large constant blocks imply substantial head parameters to verify.

### `108.tflite`
- **Purpose:** `kpt_offset_0/conv2d_7` projection.
- **Key symbols/integration:** Emits offset logits/values.
- **Risks/study notes:** Mixed symbol chain includes regress conv naming; ensure expected wiring.

### `109.tflite`
- **Purpose:** `kpt_regress_0/separable_conv2d_5/.../depthwise21` head depthwise stage.
- **Key symbols/integration:** Starts regression head.
- **Risks/study notes:** Variant suffixes (`depthwise21`) indicate possible duplicated/renamed layers; map carefully.

### `110.tflite`
- **Purpose:** Full `kpt_regress_0/separable_conv2d_5` block (`re_lu_5`, bias/add, separable conv).
- **Key symbols/integration:** Regression feature extractor for keypoint refinement.
- **Risks/study notes:** Dense constants + branch depth increase debugging complexity.

### `111.tflite`
- **Purpose:** `kpt_regress_0/conv2d_6` projection (`Conv2D`,`BiasAdd`).
- **Key symbols/integration:** Produces regression map used by later `GatherNd`.
- **Risks/study notes:** Output shape/channel assumptions must match gather indices.

### `112.tflite`
- **Purpose:** `GatherNd` using regression map and `stack`.
- **Key symbols/integration:** Samples regression values at selected coordinates.
- **Risks/study notes:** Index dtype/range validation is essential to avoid OOB semantics differences.

### `113.tflite`
- **Purpose:** `Reshape_6` on gathered regression values.
- **Key symbols/integration:** Repackages sampled offsets for arithmetic pipeline.
- **Risks/study notes:** Shape metadata should match expected number of keypoints.

### `114.tflite`
- **Purpose:** `unstack`/`unstack1` split from `Reshape_6`.
- **Key symbols/integration:** Separates coordinate components.
- **Risks/study notes:** Axis/order errors directly swap x/y or batch/keypoint dims.

### `115.tflite`
- **Purpose:** `add_2` combining unstack component and `tfl.quantize1`.
- **Key symbols/integration:** Merges sampled offset with base coordinate component.
- **Risks/study notes:** Mixed quantized arithmetic may introduce bias if scales differ.

### `116.tflite`
- **Purpose:** `sub_5` (with large constant table-like data) on `add_2`.
- **Key symbols/integration:** Normalization/centering step in decode pipeline.
- **Risks/study notes:** Table/constant interpretation is opaque from dump; inspect via Netron for certainty.

### `117.tflite`
- **Purpose:** `pow_2` from `sub_5` and `pow/y`.
- **Key symbols/integration:** Squaring one residual component.
- **Risks/study notes:** Quantized pow implementations can diverge subtly across backends.

### `118.tflite`
- **Purpose:** `add_3` combining second unstack component and `tfl.quantize2`.
- **Key symbols/integration:** Parallel component merge to `115`.
- **Risks/study notes:** Keep branch symmetry with `add_2` path for consistent decode.

### `119.tflite`
- **Purpose:** `sub_6` on `add_3` (another lookup-heavy shard).
- **Key symbols/integration:** Companion normalization branch to `sub_5`.
- **Risks/study notes:** Same table/constant opacity risk.

### `120.tflite`
- **Purpose:** `pow_3` from `sub_6`.
- **Key symbols/integration:** Squares second residual component.
- **Risks/study notes:** Confirm exponent constant (`pow/y`) equals expected `2`.

### `121.tflite`
- **Purpose:** `add_4` combining `pow_3` and `pow_2`.
- **Key symbols/integration:** Forms squared-distance sum.
- **Risks/study notes:** Overflow/saturation risk in low-precision accumulation.

### `122.tflite`
- **Purpose:** `tfl.dequantize` on `add_4`.
- **Key symbols/integration:** Converts to float domain for sqrt.
- **Risks/study notes:** Dequant scale accuracy directly affects final confidence/radius values.

### `123.tflite`
- **Purpose:** `Sqrt_1` on dequantized distance.
- **Key symbols/integration:** Distance magnitude computation.
- **Risks/study notes:** Sqrt edge cases near zero should be validated.

### `124.tflite`
- **Purpose:** `tfl.quantize3` on `Sqrt_1`.
- **Key symbols/integration:** Returns magnitude to quantized path.
- **Risks/study notes:** Quantization granularity may clip small-distance precision.

### `125.tflite`
- **Purpose:** `add_5` combining `tfl.quantize3` and constant (`add_1/y`).
- **Key symbols/integration:** Offset/epsilon adjustment before dequant/division.
- **Risks/study notes:** Constant must match training-time decode math.

### `126.tflite`
- **Purpose:** `tfl.dequantize1` on `add_5`.
- **Key symbols/integration:** Float restore for division with sigmoid branch.
- **Risks/study notes:** Extra quantize/dequant steps can accumulate error.

### `127.tflite`
- **Purpose:** `truediv_3` of `Sigmoid2` by `tfl.dequantize1`.
- **Key symbols/integration:** Normalized score/radius-style computation.
- **Risks/study notes:** Division-by-near-zero protection should be checked.

### `128.tflite`
- **Purpose:** `tfl.quantize4` on `truediv_3`.
- **Key symbols/integration:** Re-quantized normalized value.
- **Risks/study notes:** Output dynamic range depends heavily on divisor scaling.

### `129.tflite`
- **Purpose:** `Reshape_7` from `tfl.quantize4`.
- **Key symbols/integration:** Prepares tensor for second argmax/decode chain.
- **Risks/study notes:** Shape mismatch here breaks all downstream coordinate decode.

### `130.tflite`
- **Purpose:** `ArgMax_1` on `Reshape_7`.
- **Key symbols/integration:** Selects best index in normalized map.
- **Risks/study notes:** Axis must remain consistent with `089` path.

### `131.tflite`
- **Purpose:** `floordiv_1` on `ArgMax_1`.
- **Key symbols/integration:** Converts flattened index to one coordinate component.
- **Risks/study notes:** Verify divisor constant (`floordiv/y`) correctness.

### `132.tflite`
- **Purpose:** `Cast_6` from `floordiv_1`.
- **Key symbols/integration:** Type adaptation for quantization path.
- **Risks/study notes:** Cast precision/rounding behavior can shift decoded coords.

### `133.tflite`
- **Purpose:** `tfl.quantize5` on `Cast_6`.
- **Key symbols/integration:** Quantized coordinate branch for later add.
- **Risks/study notes:** Scale should match branch used in `add_6`.

### `134.tflite`
- **Purpose:** `Reshape_9` from `floordiv_1`.
- **Key symbols/integration:** Shape path used in `stack_1`.
- **Risks/study notes:** Coordinate tuple assembly depends on this exact shape.

### `135.tflite`
- **Purpose:** `mul_1` from `floordiv_1`.
- **Key symbols/integration:** Supports computation of complementary index component.
- **Risks/study notes:** Constant multiplier semantics should be confirmed.

### `136.tflite`
- **Purpose:** `sub_7` combining `ArgMax_1` and `mul_1`.
- **Key symbols/integration:** Derives second coordinate component.
- **Risks/study notes:** Off-by-one/index-origin bugs remain possible.

### `137.tflite`
- **Purpose:** `Cast_7` from `sub_7`.
- **Key symbols/integration:** Type alignment for quantize.
- **Risks/study notes:** Same cast caveats as earlier decode path.

### `138.tflite`
- **Purpose:** `tfl.quantize6` on `Cast_7`.
- **Key symbols/integration:** Quantized coordinate branch for `add_7`.
- **Risks/study notes:** Ensure compatible quant params with `ExpandDims_31` math.

### `139.tflite`
- **Purpose:** `Reshape_10` from `sub_7`.
- **Key symbols/integration:** Shape branch used in `stack_1`.
- **Risks/study notes:** Must stay aligned with `Reshape_9` ordering.

### `140.tflite`
- **Purpose:** `stack_1` combining `Reshape_10` and `Reshape_9`.
- **Key symbols/integration:** Builds coordinate index tensor for `GatherNd_1`.
- **Risks/study notes:** Axis/order determines gather correctness.

### `141.tflite`
- **Purpose:** `GatherNd_1` using `conv2d_7` output and `stack_1` indices.
- **Key symbols/integration:** Samples offset head at selected locations.
- **Risks/study notes:** Index bounds and layout assumptions are critical.

### `142.tflite`
- **Purpose:** `Reshape_11` from `GatherNd_1`.
- **Key symbols/integration:** Repackages sampled values for second gather path.
- **Risks/study notes:** Shape metadata should match subsequent `GatherNd_2` expectations.

### `143.tflite`
- **Purpose:** `GatherNd_2` from `Reshape_11` and `stack_2`.
- **Key symbols/integration:** Additional sampling/reindexing step.
- **Risks/study notes:** Multiple gather stages increase index-coordinate bookkeeping complexity.

### `144.tflite`
- **Purpose:** `unstack_1` + `unstack_11` split from `GatherNd_2`.
- **Key symbols/integration:** Produces two scalar/vector components for later expand/add.
- **Risks/study notes:** Axis confusion can silently corrupt output ordering.

### `145.tflite`
- **Purpose:** `ExpandDims_2` from `unstack_1;unstack_11`.
- **Key symbols/integration:** Dimension alignment for `add_6`.
- **Risks/study notes:** Expand axis mismatch causes broadcasting errors.

### `146.tflite`
- **Purpose:** `add_6` combining `ExpandDims_2` and `tfl.quantize5`.
- **Key symbols/integration:** Merges sampled value with decoded coordinate branch.
- **Risks/study notes:** Mixed quant branch arithmetic needs consistent scaling.

### `147.tflite`
- **Purpose:** `ExpandDims_31` from `unstack_1;unstack_111`.
- **Key symbols/integration:** Companion expand path for second coordinate component.
- **Risks/study notes:** Name variants (`...111`) can hide wiring mistakes.

### `148.tflite`
- **Purpose:** `add_7` combining `ExpandDims_31` and `tfl.quantize6`.
- **Key symbols/integration:** Final coordinate-component merge (second branch).
- **Risks/study notes:** Same quant consistency concern as `146`.

### `149.tflite`
- **Purpose:** `stack_3` combines `add_7` and `add_6`.
- **Key symbols/integration:** Reconstructs `(x,y)` pair tensor.
- **Risks/study notes:** Coordinate order and shape (seen via `Reshape_13` linkage) should be verified.

### `150.tflite`
- **Purpose:** `ExpandDims_41` from `stack_3`.
- **Key symbols/integration:** Adds axis for broadcast with confidence/scale branch.
- **Risks/study notes:** Expand axis must match `mul_2` expectations.

### `151.tflite`
- **Purpose:** `concat` combining `stack_1` and `ExpandDims_5`-like input references.
- **Key symbols/integration:** Aggregates index/aux data for subsequent gather.
- **Risks/study notes:** Concat axis correctness is essential to downstream indexing semantics.

### `152.tflite`
- **Purpose:** `GatherNd_3` using `Sigmoid1` and `concat`.
- **Key symbols/integration:** Samples heatmap probabilities at selected points.
- **Risks/study notes:** This is a high-value correctness point for final keypoint scores.

### `153.tflite`
- **Purpose:** `ExpandDims_81` from `GatherNd_3`.
- **Key symbols/integration:** Shape alignment before final fusion.
- **Risks/study notes:** Axis mismatch here propagates into output tensor layout.

### `154.tflite`
- **Purpose:** `mul_2` combining `ExpandDims_41` with scale-like constants (`Reshape_13` shown).
- **Key symbols/integration:** Applies coordinate scaling/normalization before final output.
- **Risks/study notes:** Constant interpretation (pixel scale vs normalized scale) should be confirmed.

### `155.tflite`
- **Purpose:** `StatefulPartitionedCall:01` final fusion of `mul_2` and `ExpandDims_81`.
- **Key symbols/integration:** Near-terminal assembled output payload.
- **Risks/study notes:** Opaque naming indicates exported wrapper node; use graph viewer for explicit output mapping.

### `156.tflite`
- **Purpose:** `StatefulPartitionedCall:0` output wrapper/identity endpoint.
- **Key symbols/integration:** Final model output tensor in this shard chain.
- **Risks/study notes:** Verify this node is the artifact consumed by teflon tests (naming can vary by export toolchain).

---

### Cross-file study notes (for this group)
- The files look like **operator-level sharded TFLite FlatBuffers** of MoveNet Thunder post-backbone/head decode flow, not standalone full models.
- Repeated pattern: **quantize/dequantize + reshape/argmax/floordiv/cast + gather/stack/unstack + sigmoid/pow/sqrt** decode math.
- For reliable reverse-engineering, use: `flatc --json --raw-binary` + Netron + small script to map tensor IDs across shards.
