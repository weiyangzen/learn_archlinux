**Context**
These files look like per-op/per-stage TFLite FlatBuffer test models for MoveNet Lightning in Mesa Teflon tests. Common metadata across almost all files: `TFL3` header, `serving_default` signature, and `MLIR Converted.` marker.

### `070.tflite`
- Purpose: Early backbone feature-extractor conv stage with large embedded weights.
- Important symbols/config: `conv2d/BiasAdd`, `separable_conv2d/.../depthwise`, `conv2d/Conv2D`, `model/out_relu/Relu6`, `Conv_1_bn/FusedBatchNormV3`.
- Dependencies/integration: Feeds later upsampling/add fusion blocks (`071+`).
- Risks/study notes: Very large binary payload; high sensitivity to quantization params and tensor layout compatibility.

### `071.tflite`
- Purpose: Upsampling stage.
- Important symbols/config: `up_sampling2d/resize/ResizeBilinear`, `up_sampling2d/mul`.
- Dependencies/integration: Consumes backbone output (`conv2d/bias1` path) and prepares feature-map alignment for later adds.
- Risks/study notes: Resize coordinate mode/shape handling is a common backend mismatch point.

### `072.tflite`
- Purpose: Feature fusion add.
- Important symbols/config: `tf.__operators__.add/AddV2`, input from `conv2d_1/...` and `up_sampling2d/resize`.
- Dependencies/integration: Merges skip and upsample paths before next depthwise block.
- Risks/study notes: Requires exact broadcast/shape agreement.

### `073.tflite`
- Purpose: Depthwise branch step after fusion.
- Important symbols/config: `separable_conv2d/.../depthwise2`, `tf.__operators__.add/AddV2`.
- Dependencies/integration: Continues fused feature refinement chain.
- Risks/study notes: Depthwise kernel layout and per-channel quantization are key.

### `074.tflite`
- Purpose: Separable conv + BN + ReLU block.
- Important symbols/config: `re_lu/Relu`, `batch_normalization/FusedBatchNormV3`, `separable_conv2d/BiasAdd`, `.../depthwise2`.
- Dependencies/integration: Produces refined activation for next upsample stack.
- Risks/study notes: BN folding/precision behavior can change numeric parity.

### `075.tflite`
- Purpose: Second upsampling stage.
- Important symbols/config: `up_sampling2d_1/resize/ResizeBilinear`, `up_sampling2d_1/mul`.
- Dependencies/integration: Uses separable-conv output from `074`.
- Risks/study notes: Same resize semantics risk as `071`.

### `076.tflite`
- Purpose: Second fusion add.
- Important symbols/config: `tf.__operators__.add_1/AddV2`, `conv2d_2/...`, `up_sampling2d_1/resize`.
- Dependencies/integration: Skip + upsample merge for next separable block.
- Risks/study notes: Shape/broadcast parity required.

### `077.tflite`
- Purpose: Next depthwise stage.
- Important symbols/config: `separable_conv2d_1/.../depthwise2`, `add_1`.
- Dependencies/integration: Continues feature pyramid decoding.
- Risks/study notes: Per-channel quant scales likely critical.

### `078.tflite`
- Purpose: Separable block feeding keypoint-regression path.
- Important symbols/config: `re_lu_1/Relu`, `batch_normalization_1/FusedBatchNormV3`, `separable_conv2d_1/BiasAdd`, `kpt_regress_0/.../depthwise`.
- Dependencies/integration: Junction from shared backbone to regression head prep.
- Risks/study notes: Branch split correctness matters for head parity.

### `079.tflite`
- Purpose: Third upsampling stage.
- Important symbols/config: `up_sampling2d_2/resize/ResizeBilinear`, `up_sampling2d_2/mul`.
- Dependencies/integration: Uses prior shared features for final-resolution fusion.
- Risks/study notes: Resize output shape must match `080` add input.

### `080.tflite`
- Purpose: Third fusion add.
- Important symbols/config: `tf.__operators__.add_2/AddV2`, `conv2d_3/...`, `up_sampling2d_2/resize`.
- Dependencies/integration: Final merged tensor before later separable stacks.
- Risks/study notes: Broadcast and quant scale alignment.

### `081.tflite`
- Purpose: Separable conv 2 depthwise stage.
- Important symbols/config: `separable_conv2d_2/.../depthwise1`, `add_2`.
- Dependencies/integration: Shared feature refinement.
- Risks/study notes: Depthwise op correctness is central.

### `082.tflite`
- Purpose: Separable conv 2 block with BN/ReLU and branch source.
- Important symbols/config: `re_lu_2/Relu`, `batch_normalization_2/FusedBatchNormV3`, `separable_conv2d_2/BiasAdd`.
- Dependencies/integration: Major branch point used by center/heatmap/offset/regress heads.
- Risks/study notes: Numeric drift here propagates to all heads.

### `083.tflite`
- Purpose: Center head depthwise stage.
- Important symbols/config: `center_0/separable_conv2d_3/.../depthwise1`.
- Dependencies/integration: Starts center head from shared `082` features.
- Risks/study notes: Head-specific quantization parameters.

### `084.tflite`
- Purpose: Center head separable block + ReLU.
- Important symbols/config: `center_0/re_lu_3/Relu`, `center_0/separable_conv2d_3/BiasAdd`, `separable_conv2d_3/bias`.
- Dependencies/integration: Produces center-head intermediate for conv output.
- Risks/study notes: Large embedded constants; verify per-channel behavior.

### `085.tflite`
- Purpose: Center head pointwise conv output.
- Important symbols/config: `center_0/conv2d_4/BiasAdd`, `center_0/conv2d_4/Conv2D`.
- Dependencies/integration: Feeds center sigmoid/postprocess chain.
- Risks/study notes: Output-channel ordering must match downstream decode.

### `086.tflite`
- Purpose: Center confidence activation.
- Important symbols/config: `Sigmoid_1`.
- Dependencies/integration: Converts center logits to probabilities.
- Risks/study notes: Sigmoid precision/saturation effects.

### `087.tflite`
- Purpose: Center decoding arithmetic pre-step.
- Important symbols/config: `truediv_2;add_11`, input `Sigmoid_1`.
- Dependencies/integration: Normalization/shift before argmax path.
- Risks/study notes: Constant interpretation (scale/offset) must match exporter.

### `088.tflite`
- Purpose: Shape prep for center argmax.
- Important symbols/config: `Reshape_2`.
- Dependencies/integration: Makes tensor layout suitable for `ArgMax`.
- Risks/study notes: Dimension order assumptions.

### `089.tflite`
- Purpose: Center index selection.
- Important symbols/config: `ArgMax`.
- Dependencies/integration: Picks max center location.
- Risks/study notes: Tie behavior/backend determinism.

### `090.tflite`
- Purpose: Index-to-coordinate arithmetic.
- Important symbols/config: `floordiv`.
- Dependencies/integration: Converts flat index to one axis.
- Risks/study notes: Integer division semantics.

### `091.tflite`
- Purpose: Type conversion.
- Important symbols/config: `Cast_4`.
- Dependencies/integration: Casts floordiv result for later quantized math.
- Risks/study notes: Signedness/width mismatch risk.

### `092.tflite`
- Purpose: Re-quantization.
- Important symbols/config: `tfl.quantize1`.
- Dependencies/integration: Feeds coordinate refinement steps.
- Risks/study notes: Scale/zero-point must be preserved exactly.

### `093.tflite`
- Purpose: Coordinate reshaping path.
- Important symbols/config: `Reshape_4`.
- Dependencies/integration: One coordinate branch for stacking.
- Risks/study notes: Rank/shape consistency with sibling branch.

### `094.tflite`
- Purpose: Coordinate arithmetic.
- Important symbols/config: `mul`.
- Dependencies/integration: Works with `floordiv` to recover coordinate component.
- Risks/study notes: Fixed-point multiply overflow/rounding.

### `095.tflite`
- Purpose: Coordinate correction.
- Important symbols/config: `sub_4` (uses `mul` and `ArgMax` path).
- Dependencies/integration: Completes other coordinate component.
- Risks/study notes: Off-by-one style decode errors possible.

### `096.tflite`
- Purpose: Type conversion for second coordinate.
- Important symbols/config: `Cast_5`.
- Dependencies/integration: Prepares for quantization.
- Risks/study notes: Conversion parity with `Cast_4`.

### `097.tflite`
- Purpose: Re-quantization for second coordinate.
- Important symbols/config: `tfl.quantize2`.
- Dependencies/integration: Feeds later additive refinement.
- Risks/study notes: Independent quant params from `tfl.quantize1`.

### `098.tflite`
- Purpose: Reshape sibling coordinate branch.
- Important symbols/config: `Reshape_5`.
- Dependencies/integration: Partner to `Reshape_4`.
- Risks/study notes: Shape mismatch breaks `stack`.

### `099.tflite`
- Purpose: Coordinate pairing.
- Important symbols/config: `stack` from `Reshape_5` + `Reshape_4`.
- Dependencies/integration: Builds center index pair tensor.
- Risks/study notes: Axis order (`x,y` vs `y,x`) is critical.

### `100.tflite`
- Purpose: Heatmap head depthwise stage.
- Important symbols/config: `kpt_heatmap_0/.../depthwise1`.
- Dependencies/integration: Begins heatmap head from shared trunk.
- Risks/study notes: Head-specific quantization.

### `101.tflite`
- Purpose: Heatmap separable block + ReLU.
- Important symbols/config: `kpt_heatmap_0/re_lu_4/Relu`, `.../separable_conv2d_4/BiasAdd`.
- Dependencies/integration: Prepares heatmap logits.
- Risks/study notes: Channel parity with later conv.

### `102.tflite`
- Purpose: Heatmap output conv.
- Important symbols/config: `kpt_heatmap_0/conv2d_5/BiasAdd`, `.../Conv2D`.
- Dependencies/integration: Produces keypoint heatmap logits.
- Risks/study notes: Channel count/order defines keypoint index mapping.

### `103.tflite`
- Purpose: Heatmap sigmoid.
- Important symbols/config: `Sigmoid`.
- Dependencies/integration: Probability conversion for keypoint scoring.
- Risks/study notes: Numerical stability near extremes.

### `104.tflite`
- Purpose: Additional sigmoid transform.
- Important symbols/config: `Sigmoid1`.
- Dependencies/integration: Feeds later `GatherNd_3` path.
- Risks/study notes: Redundant/nonlinear stacking may amplify precision differences.

### `105.tflite`
- Purpose: Additional sigmoid transform.
- Important symbols/config: `Sigmoid2`.
- Dependencies/integration: Used in offset normalization path (`127`).
- Risks/study notes: Same activation parity concerns.

### `106.tflite`
- Purpose: Offset head depthwise stage.
- Important symbols/config: `kpt_offset_0/.../depthwise1`.
- Dependencies/integration: Starts offset head from shared feature map.
- Risks/study notes: Offset quality sensitive to per-channel quant.

### `107.tflite`
- Purpose: Offset separable block + ReLU.
- Important symbols/config: `kpt_offset_0/re_lu_6/Relu`, `.../separable_conv2d_6/BiasAdd`.
- Dependencies/integration: Prepares offset head conv input.
- Risks/study notes: Large constants; verify kernel layout.

### `108.tflite`
- Purpose: Offset output conv.
- Important symbols/config: `kpt_offset_0/conv2d_7/BiasAdd`, `.../Conv2D`.
- Dependencies/integration: Produces offset logits/tensors used by `GatherNd_1`.
- Risks/study notes: Output channel semantics must match decoder.

### `109.tflite`
- Purpose: Regression head depthwise stage.
- Important symbols/config: `kpt_regress_0/.../depthwise21`.
- Dependencies/integration: Continues regression head stream.
- Risks/study notes: Unusual suffix (`depthwise21`) suggests exported node naming quirks.

### `110.tflite`
- Purpose: Regression separable block + ReLU.
- Important symbols/config: `kpt_regress_0/re_lu_5/Relu`, `.../separable_conv2d_5/BiasAdd`, `separable_conv2d_5/bias`.
- Dependencies/integration: Prepares regression conv output.
- Risks/study notes: This block is numerically critical for final keypoint coordinates.

### `111.tflite`
- Purpose: Regression output conv.
- Important symbols/config: `kpt_regress_0/conv2d_6/BiasAdd`, `.../Conv2D`.
- Dependencies/integration: Source tensor for `GatherNd` extraction.
- Risks/study notes: Decode pipeline assumes stable channel ordering.

### `112.tflite`
- Purpose: Gather regression values at center/selected indices.
- Important symbols/config: `GatherNd`, input from `conv2d_6` and `stack`.
- Dependencies/integration: Pulls per-location regression vectors.
- Risks/study notes: Index tensor shape/order must align exactly.

### `113.tflite`
- Purpose: Regression reshape.
- Important symbols/config: `Reshape_6`.
- Dependencies/integration: Preps gathered values for unstack.
- Risks/study notes: Rank assumptions are strict.

### `114.tflite`
- Purpose: Split reshaped regression tuple.
- Important symbols/config: `unstack;unstack11`, `unstack;unstack1`.
- Dependencies/integration: Creates two scalar/vector branches.
- Risks/study notes: Branch order swap would silently corrupt decode.

### `115.tflite`
- Purpose: First refinement add.
- Important symbols/config: `add_2` + `tfl.quantize1`.
- Dependencies/integration: Combines unstack branch with center coordinate quant path.
- Risks/study notes: Mixed-branch quant compatibility.

### `116.tflite`
- Purpose: First refinement subtraction.
- Important symbols/config: `sub_5`.
- Dependencies/integration: Subsequent geometric transform stage.
- Risks/study notes: Contains large literal table; constant interpretation matters.

### `117.tflite`
- Purpose: Square/energy component.
- Important symbols/config: `pow_2;pow/y`.
- Dependencies/integration: Operates on `sub_5` output.
- Risks/study notes: Pow exponent constant handling.

### `118.tflite`
- Purpose: Second refinement add.
- Important symbols/config: `add_3` with `unstack;unstack11` and `tfl.quantize2`.
- Dependencies/integration: Companion branch to `115`.
- Risks/study notes: Branch synchronization with first refinement path.

### `119.tflite`
- Purpose: Second refinement subtraction.
- Important symbols/config: `sub_6`.
- Dependencies/integration: Feeds second pow stage.
- Risks/study notes: Similar table-driven-constant sensitivity as `116`.

### `120.tflite`
- Purpose: Square/energy second component.
- Important symbols/config: `pow_3;pow/y`.
- Dependencies/integration: Runs on `sub_6`.
- Risks/study notes: Pow precision on quantized path.

### `121.tflite`
- Purpose: Sum of squared components.
- Important symbols/config: `add_4` combining `pow_3` and `pow_2`.
- Dependencies/integration: Builds magnitude-like term before sqrt.
- Risks/study notes: Overflow/scale balancing.

### `122.tflite`
- Purpose: Dequantize before sqrt.
- Important symbols/config: `tfl.dequantize`.
- Dependencies/integration: Bridges quantized accumulators to float domain.
- Risks/study notes: Wrong scale directly breaks distance computation.

### `123.tflite`
- Purpose: Magnitude extraction.
- Important symbols/config: `Sqrt_1`.
- Dependencies/integration: Converts squared sum to norm-like distance.
- Risks/study notes: Non-negative assumption and sqrt backend parity.

### `124.tflite`
- Purpose: Re-quantize norm term.
- Important symbols/config: `tfl.quantize3`.
- Dependencies/integration: Returns to quantized arithmetic for following add/div.
- Risks/study notes: Precision loss can affect final coordinate correction.

### `125.tflite`
- Purpose: Offset normalization prep add.
- Important symbols/config: `add_5`, includes `add_1/y` constant.
- Dependencies/integration: Combines quantized norm with bias/epsilon.
- Risks/study notes: Constant likely avoids divide-by-zero; must be exact.

### `126.tflite`
- Purpose: Dequantize normalization denominator.
- Important symbols/config: `tfl.dequantize1`.
- Dependencies/integration: Prepares for true division.
- Risks/study notes: Scale mismatch cascades into `truediv_3`.

### `127.tflite`
- Purpose: Normalize with confidence.
- Important symbols/config: `truediv_3`, inputs `tfl.dequantize1` and `Sigmoid2`.
- Dependencies/integration: Links center-confidence and offset magnitude.
- Risks/study notes: Division-by-small-value stability.

### `128.tflite`
- Purpose: Re-quantize normalized term.
- Important symbols/config: `tfl.quantize4`.
- Dependencies/integration: Feeds argmax-based decode branch.
- Risks/study notes: Quant precision impacts downstream index math.

### `129.tflite`
- Purpose: Reshape normalized tensor.
- Important symbols/config: `Reshape_7`.
- Dependencies/integration: Layout prep for `ArgMax_1`.
- Risks/study notes: Shape metadata correctness.

### `130.tflite`
- Purpose: Secondary argmax.
- Important symbols/config: `ArgMax_1`, `ArgMax/dimension`.
- Dependencies/integration: Selects best index in normalized map.
- Risks/study notes: Axis constant must match exporter intent.

### `131.tflite`
- Purpose: Index-to-coordinate (secondary branch).
- Important symbols/config: `floordiv_1`, `floordiv/y`.
- Dependencies/integration: Coordinate decode for second target.
- Risks/study notes: Integer semantics consistency.

### `132.tflite`
- Purpose: Cast decoded coordinate.
- Important symbols/config: `Cast_6`.
- Dependencies/integration: Preps quantized branch.
- Risks/study notes: Type conversion parity.

### `133.tflite`
- Purpose: Quantize cast result.
- Important symbols/config: `tfl.quantize5`.
- Dependencies/integration: Used in additive correction (`146`).
- Risks/study notes: Independent scale from prior quant nodes.

### `134.tflite`
- Purpose: Reshape coordinate branch.
- Important symbols/config: `Reshape_9`.
- Dependencies/integration: One input to `stack_1`.
- Risks/study notes: Axis/order must match sibling branch.

### `135.tflite`
- Purpose: Coordinate multiply branch.
- Important symbols/config: `mul_1`, `floordiv/y`.
- Dependencies/integration: Intermediate for `sub_7`.
- Risks/study notes: Fixed-point multiply parity.

### `136.tflite`
- Purpose: Coordinate subtraction branch.
- Important symbols/config: `sub_7` from `mul_1` and `ArgMax_1`.
- Dependencies/integration: Produces companion coordinate component.
- Risks/study notes: Off-by-one decode risk.

### `137.tflite`
- Purpose: Cast subtraction output.
- Important symbols/config: `Cast_7`.
- Dependencies/integration: Before quantize6.
- Risks/study notes: Consistency with `Cast_6`.

### `138.tflite`
- Purpose: Quantize casted subtraction.
- Important symbols/config: `tfl.quantize6`.
- Dependencies/integration: Used in second correction add (`148`).
- Risks/study notes: Quant parameter drift vs `tfl.quantize5`.

### `139.tflite`
- Purpose: Reshape subtraction branch.
- Important symbols/config: `Reshape_10`.
- Dependencies/integration: Input to `stack_1`.
- Risks/study notes: Must align with `Reshape_9`.

### `140.tflite`
- Purpose: Stack coordinate pair.
- Important symbols/config: `stack_1` from `Reshape_10` + `Reshape_9`.
- Dependencies/integration: Index tensor for `GatherNd_1`.
- Risks/study notes: Coordinate ordering is critical.

### `141.tflite`
- Purpose: Gather offset-head values using stacked indices.
- Important symbols/config: `GatherNd_1`, inputs from `stack_1` and `conv2d_7`.
- Dependencies/integration: Extracts offset vectors at selected positions.
- Risks/study notes: Gather index rank/shape strictness.

### `142.tflite`
- Purpose: Reshape gathered offsets.
- Important symbols/config: `Reshape_11`.
- Dependencies/integration: Prepares for second gather/unstack.
- Risks/study notes: Shape must preserve semantic ordering.

### `143.tflite`
- Purpose: Further gather from reshaped offsets.
- Important symbols/config: `GatherNd_2`, `stack_2`.
- Dependencies/integration: Selects final per-keypoint offset entries.
- Risks/study notes: Hard-coded index list implies fragile ordering contract.

### `144.tflite`
- Purpose: Unstack gathered offsets.
- Important symbols/config: `unstack_1;unstack_11`, `unstack_1;unstack_111`.
- Dependencies/integration: Splits into two coordinate correction branches.
- Risks/study notes: Branch swap would misplace x/y.

### `145.tflite`
- Purpose: Expand first unstack branch.
- Important symbols/config: `ExpandDims_2`.
- Dependencies/integration: Shape-aligns branch for addition.
- Risks/study notes: Added axis position must match consumers.

### `146.tflite`
- Purpose: Add first offset correction.
- Important symbols/config: `add_6` with `ExpandDims_2` and `tfl.quantize5`.
- Dependencies/integration: Produces corrected first coordinate stream.
- Risks/study notes: Mixed quant scales and broadcasting behavior.

### `147.tflite`
- Purpose: Expand second unstack branch.
- Important symbols/config: `ExpandDims_31`.
- Dependencies/integration: Shape-aligns second correction branch.
- Risks/study notes: Must mirror `145` semantics.

### `148.tflite`
- Purpose: Add second offset correction.
- Important symbols/config: `add_7` with `ExpandDims_31` and `tfl.quantize6`.
- Dependencies/integration: Produces corrected second coordinate stream.
- Risks/study notes: Same mixed-scale risk as `146`.

### `149.tflite`
- Purpose: Combine corrected branches.
- Important symbols/config: `stack_3` from `add_7` + `add_6`.
- Dependencies/integration: Rebuilds 2D coordinate pair tensor.
- Risks/study notes: Stack axis defines output semantic layout.

### `150.tflite`
- Purpose: Expand stacked coordinates.
- Important symbols/config: `ExpandDims_41`.
- Dependencies/integration: Prepares tensor for final fusion.
- Risks/study notes: Axis mismatch may break final compose.

### `151.tflite`
- Purpose: Concatenate index/coordinate context.
- Important symbols/config: `concat`, inputs include `stack_1` and `ExpandDims_5`.
- Dependencies/integration: Assembles lookup structure for final gather.
- Risks/study notes: Concatenation axis and component ordering are fragile.

### `152.tflite`
- Purpose: Final gather for confidence/selection coupling.
- Important symbols/config: `GatherNd_3`, uses `concat` and `Sigmoid1`.
- Dependencies/integration: Pulls confidence-weighted entries for output.
- Risks/study notes: Gather contract across heterogeneous tensors.

### `153.tflite`
- Purpose: Expand final gathered values.
- Important symbols/config: `ExpandDims_81`.
- Dependencies/integration: Aligns with coordinate stream for final merge.
- Risks/study notes: Shape rank must match `mul_2` path.

### `154.tflite`
- Purpose: Multiply final coordinate/confidence terms.
- Important symbols/config: `mul_2`, with `ExpandDims_41` and `Reshape_13`-like constant path.
- Dependencies/integration: Final scaling/weighting of predicted coordinates.
- Risks/study notes: Constant scaling factor interpretation is critical.

### `155.tflite`
- Purpose: Produce named final call output tensor.
- Important symbols/config: `StatefulPartitionedCall:01`, inputs include `mul_2` and `ExpandDims_81`.
- Dependencies/integration: Final assembly of one exported output branch.
- Risks/study notes: Output naming/signature compatibility with runtime harness.

### `156.tflite`
- Purpose: Terminal output identity/wrapper.
- Important symbols/config: `StatefulPartitionedCall:0` with dependency on `StatefulPartitionedCall:01`.
- Dependencies/integration: Completes exported multi-output signature.
- Risks/study notes: Final interface-level tensor ordering is the main integration risk.

**Study summary**
The sequence from `070` to `156` appears to implement: shared backbone -> head branches (center/heatmap/offset/regress) -> argmax/index decoding -> gather-based coordinate refinement -> final output packing. The main technical risks are quantization parameter fidelity, reshape/stack axis correctness, and gather index ordering.
