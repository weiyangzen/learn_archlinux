Notes are based on string-level inspection of each FlatBuffer fragment (no full schema decode), so tensor shapes/scales are inferred only when explicitly visible.

## 000.tflite
- Purpose: input adapter fragment; applies initial pad to model input.
- Important symbols/config: `serving_default_images:0`, `model_6/tf.compat.v1.pad/Pad`, `arith.constant`, `MLIR Converted`.
- Dependencies: external serving input only.
- Integration role: entry point for the shard chain; output is consumed by `001`.
- Risks/study notes: pad mode/axis values are not decoded here; verify exact padding semantics in full JSON/schema dump.

## 001.tflite
- Purpose: first conv-style block (`conv + add + relu`) after initial pad.
- Important symbols/config: `model_6/tf.nn.relu/Relu;...convolution...;Const_181`, input `...pad/Pad`, `tfl.pseudo_qconst170`, `tfl.pseudo_qconst171`.
- Dependencies: output of `000`.
- Integration role: starts backbone feature extraction; feeds `002`.
- Risks/study notes: quantized constants are embedded; operator-level accuracy is sensitive to per-tensor scales not shown in this excerpt.

## 002.tflite
- Purpose: next conv/add/relu block (`...relu_1...Const_179`).
- Important symbols/config: input `...Const_181`, outputs `...Const_179`, qconsts `168/169`.
- Dependencies: `001`.
- Integration role: extends main trunk; feeds both direct continuation and later branch preparation (`003`).
- Risks/study notes: large embedded weight blob; confirm memory/compile behavior on target NPU.

## 003.tflite
- Purpose: second pad stage (`tf.compat.v1.pad_1/Pad`).
- Important symbols/config: input `...relu_1...Const_179`, `arith.constant`.
- Dependencies: `002`.
- Integration role: prepares spatial alignment/stride transition for `004`.
- Risks/study notes: padding choice can affect branch merge compatibility later.

## 004.tflite
- Purpose: conv/add/relu block (`...relu_2...Const_176`) from padded feature.
- Important symbols/config: input `...pad_1/Pad`, qconsts `166/167`.
- Dependencies: `003`.
- Integration role: trunk node that later fans into multiple paths (`005`, `009`).
- Risks/study notes: this is a structural fan-out point; shape drift here cascades downstream.

## 005.tflite
- Purpose: conv/add/relu block (`...relu_3...Const_174`).
- Important symbols/config: input `...relu_2...Const_176`, qconsts `164/165`.
- Dependencies: `004`.
- Integration role: one side of residual-like pair later merged in `008`.
- Risks/study notes: ensure activation/range compatibility with `007` path before add.

## 006.tflite
- Purpose: deeper conv/add/relu block (`...relu_5...Const_172`).
- Important symbols/config: input `...relu_3...Const_174`, qconsts `162/163`.
- Dependencies: `005`.
- Integration role: intermediate on the long branch to `007`.
- Risks/study notes: naming skip (`relu_4` absent here) indicates parallel path exists elsewhere; keep graph-level ordering explicit in tooling.

## 007.tflite
- Purpose: conv/add/relu block (`...relu_6...Const_169`).
- Important symbols/config: input `...relu_5...Const_172`, qconsts `160/161`.
- Dependencies: `006`.
- Integration role: produces second input to merge op `008`.
- Risks/study notes: heavy quantized payload; likely one of the more performance-relevant kernels in this early stage.

## 008.tflite
- Purpose: elementwise merge `tf.math.add_8/Add`.
- Important symbols/config: inputs `...relu_3...Const_174` and `...relu_6...Const_169`.
- Dependencies: `005` and `007`.
- Integration role: residual-style fusion; one input to later concat in `010`.
- Risks/study notes: add requires aligned quantization parameters; mismatch is a common delegate fallback cause.

## 009.tflite
- Purpose: parallel conv/add/relu block (`...relu_4...Const_168`) from `relu_2`.
- Important symbols/config: input `...relu_2...Const_176`, qconsts `158/159`.
- Dependencies: `004`.
- Integration role: sibling branch that joins `008` via concat `010`.
- Risks/study notes: branch parity (shape/layout) with `008` is critical for concat success.

## 010.tflite
- Purpose: channel/feature concat `tf.concat/concat`.
- Important symbols/config: inputs `...relu_4...Const_168` and `tf.math.add_8/Add`.
- Dependencies: `009` and `008`.
- Integration role: branch recombination before next stage block `011`.
- Risks/study notes: concat axis is not shown; verify exact axis in schema dump.

## 011.tflite
- Purpose: conv/add/relu block (`...relu_7...Const_166`) after concat.
- Important symbols/config: input `tf.concat/concat`, qconsts `156/157`.
- Dependencies: `010`.
- Integration role: starts next stage trunk; feeds `012`.
- Risks/study notes: post-concat quant behavior should be checked for saturation/clipping.

## 012.tflite
- Purpose: third pad stage (`tf.compat.v1.pad_2/Pad`).
- Important symbols/config: input `...relu_7...Const_166`, `arith.constant`.
- Dependencies: `011`.
- Integration role: alignment step for `013`.
- Risks/study notes: consistent pad policy across `003/012/027` should be validated.

## 013.tflite
- Purpose: large conv/add/relu block (`...relu_8...Const_163`).
- Important symbols/config: input `...pad_2/Pad`, qconsts `154/155`.
- Dependencies: `012`.
- Integration role: major stage transition; fans to `014` and `015`.
- Risks/study notes: very large constant payload suggests high compute/memory pressure.

## 014.tflite
- Purpose: branch conv/add/relu (`...relu_10...Const_147`).
- Important symbols/config: input `...relu_8...Const_163`, qconsts `152/153`.
- Dependencies: `013`.
- Integration role: one side that later reaches concat `025`.
- Risks/study notes: branch output must remain compatible with `024` for concat.

## 015.tflite
- Purpose: sibling conv/add/relu (`...relu_9...Const_161`) from `relu_8`.
- Important symbols/config: input `...relu_8...Const_163`, qconsts `150/151`.
- Dependencies: `013`.
- Integration role: trunk path to `016` and then residual merge chain.
- Risks/study notes: this split is structurally important; graph tooling should mark as fork node.

## 016.tflite
- Purpose: conv/add/relu (`...relu_11...Const_159`).
- Important symbols/config: input `...relu_9...Const_161`, qconsts `148/149`.
- Dependencies: `015`.
- Integration role: feeds `017`.
- Risks/study notes: quantized conv chain depth increases cumulative rounding error risk.

## 017.tflite
- Purpose: conv/add/relu (`...relu_12...Const_157`).
- Important symbols/config: input `...relu_11...Const_159`, qconsts `146/147`.
- Dependencies: `016`.
- Integration role: second input to merge `018`.
- Risks/study notes: merge compatibility with `relu_9` path should be checked (shape + quant).

## 018.tflite
- Purpose: elementwise merge `tf.math.add_16/Add`.
- Important symbols/config: inputs `...relu_9...Const_161` and `...relu_12...Const_157`.
- Dependencies: `015` and `017`.
- Integration role: residual fusion feeding `019` and later reused in `021`.
- Risks/study notes: reused tensor in later skip path increases sensitivity to quant scale correctness.

## 019.tflite
- Purpose: conv/add/relu (`...relu_13...Const_155`) after `add_16`.
- Important symbols/config: input `tf.math.add_16/Add`, qconsts `144/145`.
- Dependencies: `018`.
- Integration role: trunk continuation to `020`.
- Risks/study notes: heavy parameter block; likely key NPU throughput point.

## 020.tflite
- Purpose: conv/add/relu (`...relu_14...Const_153`).
- Important symbols/config: input `...relu_13...Const_155`, qconsts `142/143`.
- Dependencies: `019`.
- Integration role: feeds skip-merge `021`.
- Risks/study notes: incorrect output scale here can break `add_20`.

## 021.tflite
- Purpose: elementwise merge `tf.math.add_20/Add`.
- Important symbols/config: inputs `tf.math.add_16/Add` and `...relu_14...Const_153`.
- Dependencies: `018` and `020`.
- Integration role: residual fusion feeding `022` and reused by `024`.
- Risks/study notes: multi-use skip tensor; good candidate for focused numerical parity tests.

## 022.tflite
- Purpose: conv/add/relu (`...relu_15...Const_151`) from `add_20`.
- Important symbols/config: qconsts `140/141`.
- Dependencies: `021`.
- Integration role: continuation to `023`.
- Risks/study notes: large kernel payload; ensure compile-time memory budgeting on low-RAM targets.

## 023.tflite
- Purpose: conv/add/relu (`...relu_16...Const_148`).
- Important symbols/config: input `...relu_15...Const_151`, qconsts `138/139`.
- Dependencies: `022`.
- Integration role: feeds `024`.
- Risks/study notes: another deep quant stage; monitor cumulative activation narrowing.

## 024.tflite
- Purpose: elementwise merge `tf.math.add_24/Add`.
- Important symbols/config: inputs `tf.math.add_20/Add` and `...relu_16...Const_148`.
- Dependencies: `021` and `023`.
- Integration role: fused feature feeding concat `025`.
- Risks/study notes: repeated residual pattern confirms this shard set is testing skip-heavy backbone behavior.

## 025.tflite
- Purpose: concat stage `tf.concat_1/concat`.
- Important symbols/config: inputs `...relu_10...Const_147` and `tf.math.add_24/Add`.
- Dependencies: `014` and `024`.
- Integration role: recombines two long branches before heavy blocks (`026+`).
- Risks/study notes: concat axis/shape must be validated; branch drift here causes hard failure.

## 026.tflite
- Purpose: large conv/add/relu (`...relu_17...Const_145`) after concat.
- Important symbols/config: input `tf.concat_1/concat`, qconsts `136/137`.
- Dependencies: `025`.
- Integration role: stage transition to padding and later high-cost convs.
- Risks/study notes: very large weight blob; likely stress case for delegate memory + kernel tiling.

## 027.tflite
- Purpose: fourth pad stage (`tf.compat.v1.pad_3/Pad`).
- Important symbols/config: input `...relu_17...Const_145`, `arith.constant`.
- Dependencies: `026`.
- Integration role: alignment for `028`.
- Risks/study notes: consistency with earlier pad stages should be validated in model-generation scripts.

## 028.tflite
- Purpose: very large conv/add/relu (`...relu_18...Const_142`) from `pad_3`.
- Important symbols/config: input `...pad_3/Pad`, qconsts `134/135`.
- Dependencies: `027`.
- Integration role: feeds `029`.
- Risks/study notes: this fragment appears to be one of the largest; prime candidate for perf regressions.

## 029.tflite
- Purpose: conv/add/relu (`...relu_19...Const_140`).
- Important symbols/config: input `...relu_18...Const_142`, qconsts `132/133`.
- Dependencies: `028`.
- Integration role: shared input for both `030` path and later merge `032`.
- Risks/study notes: tensor reuse means any mismatch propagates to multiple downstream checks.

## 030.tflite
- Purpose: conv/add/relu (`...relu_21...Const_138`) from `relu_19`.
- Important symbols/config: qconsts `130/131`.
- Dependencies: `029`.
- Integration role: branch continuation to `031`.
- Risks/study notes: note missing `relu_20` naming in this slice; maintain explicit op-index mapping in documentation.

## 031.tflite
- Purpose: conv/add/relu (`...relu_22...Const_136`) from `relu_21`.
- Important symbols/config: qconsts `128/129`.
- Dependencies: `030`.
- Integration role: produces second input for merge `032`.
- Risks/study notes: deep chain end; useful for checking cumulative quant error against CPU reference.

## 032.tflite
- Purpose: elementwise merge `tf.math.add_32/Add`.
- Important symbols/config: inputs `...relu_19...Const_140` and `...relu_22...Const_136`.
- Dependencies: `029` and `031`.
- Integration role: residual fusion feeding `033`.
- Risks/study notes: another add on reused tensors; verify add-specific quant patching behavior in teflon tests.

## 033.tflite
- Purpose: conv/add/relu (`...relu_23...Const_134`) from `add_32`.
- Important symbols/config: input `tf.math.add_32/Add`, qconsts `126/127`.
- Dependencies: `032`.
- Integration role: continuation of late backbone stage; likely consumed by later shard(s) beyond this work item.
- Risks/study notes: not terminal for whole YOLOX graph in repo (full suite goes further); keep cross-file dependency map open-ended.
