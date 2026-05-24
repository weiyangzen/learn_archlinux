## CHUNK Notes: `movenet_single_pose_thunder_ptq.tflite` (offset `7077888-7126768`)

- **What this chunk is**
  - Tail section of a **binary TFLite FlatBuffer** for MoveNet Thunder PTQ.  
  - Contains mostly serialized constants/weights plus late-file metadata tables (tensor/op names, subgraph/signature wiring).

- **Purpose (as seen in this chunk)**
  - Encodes model parameters and graph nodes for the MobileNetV2-FPN style backbone and pose head/postprocess path.
  - Provides named graph endpoints and shape/control tensors used by TFLite runtime execution.

- **Important symbols / configuration visible**
  - Backbone-like nodes:  
    `...block_{1..5}_{expand,depthwise,project}/Conv2D` and `..._BN/FusedBatchNormV3`
  - Additional conv/head nodes:  
    `conv2d_3/Conv2D`, `conv2d_3/bias`, `kpt_regress_0/.../depthwise`
  - Postprocess/control ops:  
    `ArgMax/dimension`, `floordiv/y`, `Reshape_*`, `ExpandDims_*`, `stack_2`, `sub_1/y`, `truediv_1/y`
  - Input signature-like name:  
    `serving_default_input:0`
  - Upsampling path references:  
    `up_sampling2d/mul`, `up_sampling2d_1/mul`, `up_sampling2d_2/mul`

- **Dependencies**
  - Requires a TFLite interpreter/runtime with support for these ops (`Conv2D`, `DepthwiseConv2D`, `Reshape`, `ArgMax`, elementwise math, etc.).
  - BN appears as frozen/fused parameters from training export (`FusedBatchNormV3` names persisted in tensors).

- **Integration role in repo**
  - Acts as a **test model artifact** under Mesa Gallium `teflon` target tests; likely used to validate inference/operator coverage/perf on that path.

- **Risks / caveats**
  - Binary-only artifact: hard to review in diffs, hard to audit semantic changes.
  - Runtime compatibility risk if backend lacks full op/quantization support expected by this model.
  - Provenance/licensing/version drift risk if source checkpoint/export pipeline is not tracked nearby.

- **Study notes (next useful steps)**
  - Inspect full graph with `netron` or `flatc --raw-binary --json` to recover exact tensor shapes, quant params, and I/O specs (not fully recoverable from this chunk alone).
  - Cross-check this model’s required op set against teflon backend supported kernels to preempt runtime failures.
