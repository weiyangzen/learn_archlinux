## CHUNK Notes: `ssdlite_mobiledet_coco_qat_postprocess.tflite` (offset `4194304-4281768`)

### Purpose (from visible chunk)
This tail chunk appears to contain:
- Quantized tensor payloads (large high-entropy bytes, likely weight/bias buffers).
- FlatBuffer metadata for SSD-Lite MobileDet heads (`BoxPredictor_*` tensors).
- Configuration for TensorFlow Lite custom postprocess op: `TFLite_Detection_PostProcess`.

### Important symbols / configuration observed
- Detection head tensors:
  - `BoxPredictor_4/ClassPredictor/Conv2D_bias`
  - `BoxPredictor_5/BoxEncodingPredictor/Conv2D_bias`
  - `BoxPredictor_5/BoxEncodingPredictor/weights_quant/FakeQuantWithMinMaxVars`
  - `BoxPredictor_5/ClassPredictor/weights_quant/FakeQuantWithMinMaxVars`
  - `Squeeze_shape`
- Postprocess op + parameters:
  - `TFLite_Detection_PostProcess`
  - `nms_iou_threshold`
  - `nms_score_threshold`
  - `max_detections`
  - `detections_per_class`
  - `max_classes_per_detection`
  - `num_classes`
  - `use_regular_nms`
  - `_output_quantized`
  - `_support_output_type_float_in_quantized_op`
  - `x_scale`, `y_scale`, `w_scale`, `h_scale`
- This indicates an SSD-style decode + NMS pipeline embedded in the model graph (not external postprocessing only).

### Dependencies / runtime expectations
- Requires TFLite runtime support for custom op `TFLite_Detection_PostProcess`.
- Uses quantized weights/activations (QAT artifacts like `FakeQuantWithMinMaxVars` names retained).
- Consumer must interpret detection outputs according to postprocess op contract (boxes/classes/scores/count tensors).

### Integration role in Mesa/Gallium teflon tests
- This model is likely a regression/perf test asset for inference backends in `gallium/targets/teflon/tests/models`.
- Presence of built-in postprocess means backend validation can include end-to-end detection outputs, not just raw logits/box encodings.

### Risks / caveats
- Custom op support mismatch is a primary failure mode (model may load but fail invoke).
- Quantization scale mismatches (`x/y/w/h_scale`) can silently degrade box quality.
- This is a partial binary chunk; tensor order/shapes and full subgraph topology are not fully visible here.
- Very large embedded buffers increase repository/storage/test footprint.

### Study notes
- For deeper analysis, parse full `.tflite` with `flatc`/Netron/TFLite schema tools to extract:
  - Exact tensor shapes for `BoxPredictor_4/5`.
  - Postprocess numeric parameter values.
  - Output tensor signatures and types.
- Compare decoded metadata against expected COCO class count and NMS policy to confirm test correctness.
