### `036.tflite`
- **Purpose:** Quantized InceptionV1 `Mixed_4c/Branch_3/Conv2d_0b_1x1` stage (post-pool projection).
- **Important symbols/config:** `TFL3`, `MLIR Converted`, subgraph `main`; names include `.../Conv2d_0b_1x1/Relu`, `.../Conv2D_Fold`, `.../BatchNorm_Fold/bias`, and `weights_quant/FakeQuantWithMinMaxVars`.
- **Dependencies:** Input string references `Mixed_4c/Branch_3/MaxPool_0a_3x3/MaxPool`; relies on folded BN/bias + quantized weight buffers.
- **Integration role:** Produces Branch 3 feature map later consumed by `Mixed_4c/concat` (seen in `037.tflite`).
- **Risks:** Binary-only weight blob is opaque in diff/review; fused naming includes cross-block references (e.g., `Mixed_4e/...`) that can confuse provenance tracking.
- **Study notes:** Treat as one branch-projection artifact; verify tensor shape/channel compatibility against concat inputs.

### `037.tflite`
- **Purpose:** Inception `Mixed_4c/concat` merge node.
- **Important symbols/config:** Output name `InceptionV1/InceptionV1/Mixed_4c/concat`; branch input names include Branch 0/1/2/3 conv outputs.
- **Dependencies:** Requires all four branch outputs from prior per-branch files.
- **Integration role:** Canonical module output feeding next block (`Mixed_4d` branch inputs in `038/039/041/043`).
- **Risks:** Concat correctness depends on strict input ordering and identical spatial dims across branches.
- **Study notes:** Good checkpoint file for validating branch wiring before deeper block execution.

### `038.tflite`
- **Purpose:** Quantized `Mixed_4d/Branch_0/Conv2d_0a_1x1` path.
- **Important symbols/config:** Input string `Mixed_4c/concat`; op names show folded conv + BN bias + fake-quant metadata.
- **Dependencies:** Consumes `Mixed_4c` concat tensor (from `037.tflite`), plus embedded quantized weights/bias.
- **Integration role:** Supplies Branch 0 output for later `Mixed_4d/concat` (`045.tflite`).
- **Risks:** Similar structure to sibling branch files makes accidental mix-ups easy during manual triage.
- **Study notes:** Use this as branch-0 baseline when comparing branch parameterization differences.

### `039.tflite`
- **Purpose:** Quantized `Mixed_4d/Branch_1/Conv2d_0a_1x1` path.
- **Important symbols/config:** Names include `.../Conv2d_0a_1x1/Relu`, `.../Conv2D_Fold`, `.../BatchNorm_Fold/bias`, fake-quant marker.
- **Dependencies:** Input is `Mixed_4c/concat`; uses folded parameter buffers.
- **Integration role:** Branch 1 producer for `Mixed_4d/concat` (`045.tflite`).
- **Risks:** Folded graph obscures original training-time op boundaries, which can hinder debug mapping.
- **Study notes:** Compare with `038` and `041` to isolate branch-specific channel/count differences.

### `041.tflite`
- **Purpose:** Quantized `Mixed_4d/Branch_2/Conv2d_0a_1x1` stage (first step of branch 2).
- **Important symbols/config:** Contains `.../Branch_2/Conv2d_0a_1x1/...` fused/folded names and fake-quant references.
- **Dependencies:** Consumes `Mixed_4c/concat`; emits intermediate branch-2 tensor.
- **Integration role:** Likely upstream of branch-2 3x3 conv stage represented in `042.tflite`.
- **Risks:** Very large embedded buffer; hard to verify integrity without schema decode tooling.
- **Study notes:** Track together with `042` as one logical branch pipeline.

### `042.tflite`
- **Purpose:** Branch-2 refinement around `Mixed_4d/Branch_2/Conv2d_0b_3x3` (and references to prior `0a_1x1` stage).
- **Important symbols/config:** Includes `.../Conv2d_0b_3x3/...` plus another `.../Conv2d_0a_1x1/...` block, suggesting multi-op or bundled stage metadata; has folded BN/bias and fake-quant tags.
- **Dependencies:** Depends on branch-2 intermediate from `0a_1x1` and quantized parameter buffers.
- **Integration role:** Produces final Branch 2 feature map for `Mixed_4d/concat` (`045.tflite`).
- **Risks:** Multi-stage packing can hide where one op ends and next begins; easy to misread as single-op.
- **Study notes:** Decode with flatbuffer schema when exact operator sequence/options are needed.

### `043.tflite`
- **Purpose:** `Mixed_4d/Branch_3/MaxPool_0a_3x3/MaxPool` stage.
- **Important symbols/config:** Minimal model; explicit maxpool op name plus input `Mixed_4c/concat`.
- **Dependencies:** No learned weights; depends only on upstream activation tensor.
- **Integration role:** Feeds Branch 3 conv projection stage (`044.tflite`).
- **Risks:** Pool kernel/stride/padding are not human-readable in raw bytes here.
- **Study notes:** Useful lightweight file for validating non-conv op support in delegate path.

### `044.tflite`
- **Purpose:** Branch-3 projection `Mixed_4d/Branch_3/Conv2d_0b_1x1`, with maxpool path context included.
- **Important symbols/config:** Contains both `.../Branch_3/Conv2d_0b_1x1/...` and `.../Branch_3/MaxPool_0a_3x3/MaxPool` names; folded BN/bias + fake-quant metadata present.
- **Dependencies:** Uses pooled branch-3 activation plus embedded quantized weights.
- **Integration role:** Produces Branch 3 output used by `Mixed_4d/concat` (`045.tflite`).
- **Risks:** Cross-reference naming to other blocks (e.g., `Mixed_4e/...`) may look like wrong dependency though typically from graph folding history.
- **Study notes:** Validate this together with `043` to ensure branch-3 pool→conv chaining is intact.

### `045.tflite`
- **Purpose:** Inception `Mixed_4d/concat` merge of the four branch outputs.
- **Important symbols/config:** Output name `InceptionV1/InceptionV1/Mixed_4d/concat`; inputs reference Branch 0/1/2/3 conv outputs from this block.
- **Dependencies:** Requires outputs from branch files (`038`, `039`, `042`, `044` logical endpoints).
- **Integration role:** Final output tensor for `Mixed_4d`, expected input to subsequent Inception block files.
- **Risks:** Any branch channel mismatch or wrong input order breaks concat semantics while still being syntactically valid.
- **Study notes:** Key handoff boundary file; ideal place for shape/channel assertions in test harnesses.
