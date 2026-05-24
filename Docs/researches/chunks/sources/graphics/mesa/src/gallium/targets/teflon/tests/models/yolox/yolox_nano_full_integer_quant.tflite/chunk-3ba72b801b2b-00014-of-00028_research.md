### `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/yolox/yolox_nano_full_integer_quant.tflite` (chunk `00014/00028`, bytes `3407872-3670016`)

- **Purpose (from this chunk view):** Mid-file binary payload from a quantized TFLite model. This region looks like serialized constant/index data rather than human-readable metadata or op names.
- **Important symbols/configuration observed:**
  - Strongly repetitive little-endian integer patterns.
  - Repeated inner ranges `0x00..0x33` (decimal `0..51`) across many blocks.
  - Repeated outer tags/IDs (`0x17`, `0x18`, `0x19`, etc.) suggest tensor/block identifiers or structured table dimensions.
  - No readable strings/op names in this slice, so exact tensor/op mapping cannot be confirmed from chunk alone.
- **Dependencies:** Interpreted via TensorFlow Lite FlatBuffer runtime/schema; consumed in Mesa Gallium `teflon` test path as a model asset.
- **Integration role:** Provides deterministic model data for teflon inference tests; this chunk likely contributes precomputed constants or indexing tensors used during YOLOX decode/postprocess paths.
- **Risks / maintenance concerns:**
  - Binary-only diffs are opaque and hard to review.
  - Any byte-level corruption silently changes model behavior.
  - Quantized models are sensitive to exact constants/scales; accidental regeneration with different converter settings can break reproducibility.
- **Study notes / next steps:**
  - Decode with `flatc` + TFLite schema or inspect in Netron to map these tables to concrete tensors.
  - Compare adjacent chunks for readable tensor names/quant params to anchor this region.
  - If this is expected to be generated, track converter version/options in docs to avoid non-reproducible updates.
