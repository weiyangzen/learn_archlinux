# Research: sources/graphics/mesa/include/tensorflow/README.md

Source group: `group-020663-b659115840ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/include/tensorflow/README.md`

### Purpose
This README documents that Mesa vendors a small set of TensorFlow Lite C/C++ headers, copied from **TensorFlow 2.13.0**, and gives the exact refresh procedure for upgrading those headers from a newer TensorFlow checkout.

### Important symbols / configuration
- Version pin called out explicitly: `TensorFlow 2.13.0`.
- Update workflow relies on two env vars:
  - `$TENSORFLOW_CHECKOUT`
  - `$MESA_DIR`
- Uses `cp --parents ... $MESA_DIR/include/.` to preserve TensorFlow directory layout under `include/tensorflow/...`.

### Dependencies
- External source tree dependency: TensorFlow repository layout and file paths.
- Shell tooling dependency: `cp` with `--parents` support.
- Header set listed includes TFLite C API/core API files such as:
  - `tensorflow/lite/c/c_api.h`
  - `tensorflow/lite/core/c/c_api_opaque.h`
  - `tensorflow/lite/core/c/common.h`
  - plus builtin ops and async/core type headers.

### Integration role in repository
- Acts as maintenance metadata for vendored headers under Mesa’s `include/tensorflow` subtree.
- Defines the canonical copy list, reducing ambiguity when syncing TensorFlow Lite API headers used by Mesa components.

### Risks
- Manual copy process can drift (missed files, stale version note, path changes upstream).
- Upstream TensorFlow path/API changes may break this recipe silently.
- No validation steps are documented (e.g., diffing, ABI/API checks, build/test gates) after update.

### Study notes
- Treat this as the authoritative vendoring checklist for TensorFlow Lite headers in this subtree.
- When researching compatibility issues, first verify whether local headers still correspond to 2.13.0 or a later manually copied set.
- If update automation is needed, this file is the natural source for generating a scripted sync step.

