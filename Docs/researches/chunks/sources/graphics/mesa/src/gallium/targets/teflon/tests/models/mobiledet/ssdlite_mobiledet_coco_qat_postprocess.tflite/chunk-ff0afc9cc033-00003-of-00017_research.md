### Chunk Research Notes — `ssdlite_mobiledet_coco_qat_postprocess.tflite` (bytes `524288-786432`)

**Purpose (from this chunk only)**
- This window is a mid-file segment of a **quantized TFLite model** asset, mostly packed tensor data plus embedded tensor/op names.
- It appears to be the SSDLite MobileDet COCO model with built-in postprocessing metadata.

**Important symbols / configuration seen**
- Layer/tensor name strings observed:
  - `FeatureExtractor/MobileDetEdgeTPU/FusedConv_*/*/weights_quant/FakeQuantWithMinMaxVars`
  - `.../Conv2D_Fold_bias`
  - `.../SeparableConv2d/.../weights_quant/FakeQuantWithMinMaxVars`
  - `.../depthwise_Fold_bias`
- Postprocess op strings observed:
  - `TFLite_Detection_PostProcess`
  - `TFLite_Detection_PostProcess:2`
  - `TFLite_Detection_PostProcess:3`
- The repeated `FakeQuantWithMinMaxVars` names indicate QAT-exported quantization tensors (int8-style flow with stored scales/zero-points elsewhere in the FlatBuffer).

**Dependencies implied**
- TFLite runtime + FlatBuffer model loader.
- Op support for Conv2D/DepthwiseConv2D and the custom/builtin detection postprocess op (`TFLite_Detection_PostProcess`) at inference time.
- Likely consumed by Mesa/Gallium `teflon` test harness as static model input.

**Integration role in repo**
- Acts as a **binary test model fixture** for graphics/compute inference testing, not source logic.
- Used to validate model execution/postprocess path under the target backend.

**Risks / maintenance concerns**
- Binary blob is hard to diff/review; corruption is hard to detect by eye.
- Runtime failure risk if postprocess op is not registered or quantization assumptions mismatch backend.
- Large binary fixtures can bloat repo/test artifacts.

**Study notes**
- Treat this as a FlatBuffer model; inspect with `netron`, `flatc`, or TFLite schema tools for full graph details.
- `strings` output is useful to map tensor names to known architecture blocks (FusedConv/IBN/C5_*).
- For future debugging, pair this with per-op dump tooling in the teflon test runner to confirm quantized tensor handling and postprocess outputs.
