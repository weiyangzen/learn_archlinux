### CHUNK: `sources/graphics/mesa/src/gallium/targets/teflon/tests/models/movenetlightning/movenet_single_pose_lightning_ptq.tflite` (bytes `0-262144`)

- **Purpose**
  - Binary TensorFlow Lite FlatBuffer model asset (`TFL3` magic) used as a test model in Mesa Gallium `teflon` target tests.
  - From filename, this is a **MoveNet Lightning** **post-training quantized (PTQ)** single-pose model (task inference from name).

- **Important symbols / configuration observed**
  - Signature-related strings: `serving_default`.
  - Tensor/interface names: `input`, `output_0`.
  - Metadata key: `min_runtime_version`.
  - Version-like string present: `2.2.0` (likely runtime compatibility metadata).
  - Large repeated byte patterns and lookup-like tables strongly indicate quantized tensors/weights (INT8/UINT8 style payloads).

- **Dependencies**
  - Requires TensorFlow Lite runtime/interpreter capable of this model’s ops and quantization scheme.
  - Requires runtime meeting/exceeding model-declared `min_runtime_version` metadata.

- **Integration role in repo**
  - Acts as a deterministic, real-world NN workload for `teflon` backend validation/regression/perf tests under Mesa Gallium.
  - Likely paired with test harness code that loads `.tflite` and validates inference behavior.

- **Risks / constraints**
  - **Large opaque binary**: hard to diff/review; accidental corruption is easy and hard to detect manually.
  - **Runtime mismatch risk**: failures if deployed with older/incompatible TFLite runtime or missing quantized kernels.
  - **Model-asset licensing/provenance** should be tracked separately since chunk itself has no readable license metadata.

- **Study notes (next verification steps)**
  - Parse full FlatBuffer (e.g., with `flatc`/TFLite tools) to extract:
    - op list, tensor shapes/dtypes, quantization scales/zero-points,
    - exact signature I/O schema,
    - confirmed `min_runtime_version` value.
  - Check surrounding test code to see expected outputs/tolerances and backend-specific assumptions.
