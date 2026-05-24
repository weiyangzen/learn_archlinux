### CHUNK Research Notes: `fully_connected.tflite` (bytes `6815744-7077888`)

- **Purpose**
  - This chunk is a mid-file slice of a binary TensorFlow Lite FlatBuffer model used as a **template test asset** for fully-connected operator testing in Teflon/Gallium.
  - The file header confirms TFLite format (`TFL3`), and this byte range appears to be dense tensor/buffer payload rather than readable metadata or code.

- **Important symbols / configuration observed**
  - File-level markers recoverable from the model include `TFL3`, `serving_default`, `PartitionedCall:01`, `image_bchw_bgr`.
  - No stable human-readable symbols are visible in this chunk itself; content is high-entropy binary data (likely weights/quantized buffers).

- **Dependencies**
  - Depends on TensorFlow Lite FlatBuffer model structure and TFLite runtime expectations.
  - In repo flow, this model is loaded and repacked via FlatBuffers in [test_executor.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/test_executor.cpp:340), [test_executor.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/test_executor.cpp:347), [test_executor.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/test_executor.cpp:352).

- **Integration role**
  - Referenced by name in [test_executor.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/targets/teflon/test_executor.cpp:347): `read_model("fully_connected.tflite", model);`.
  - Used as a baseline graph that `patch_fully_connected(...)` mutates (input/output shapes, tensor types, generated bias/weights) before execution.

- **Risks**
  - Binary opacity: this region cannot be meaningfully reviewed via text diff; corruption is hard to spot.
  - Large artifact size (~12.85 MB) increases repo/test I/O cost.
  - Template/patch coupling risk: if expected tensor layout in this model changes, patch logic may silently break or mispatch.

- **Study notes**
  - Treat this chunk as data, not logic.
  - For deeper analysis, decode full model structure (subgraphs, op codes, tensor indices) with FlatBuffer/TFLite tooling rather than raw byte inspection.
  - When reviewing regressions, pair this asset with patch code behavior in `patch_fully_connected` and model repack path.
