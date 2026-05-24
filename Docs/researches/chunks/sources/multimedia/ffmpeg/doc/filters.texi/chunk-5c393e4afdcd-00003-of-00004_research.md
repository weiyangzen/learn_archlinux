## `sources/multimedia/ffmpeg/doc/filters.texi` (CHUNK `00003/00004`)

### Purpose
This chunk documents a large middle-to-late portion of FFmpeg video filters, primarily:
- CPU video filters (quality metrics, transforms, compositing, denoise/sharpen, geometry, timing/interlace, analysis scopes, color processing).
- Hardware-accelerated variants for CUDA/CUDA-NPP and OpenCL.
- Filter option semantics, command support, expression variables, metadata keys, and examples.

It is reference/spec documentation, not implementation code.

### Important symbols/configuration exposed in this chunk
- Core filter anchors/options: `overlay`, `pad`, `scale`, `zscale`, `transpose`, `trim`, `setdar/setsar`, `setfield`, `setparams`, `tonemap`, `xfade`, `xstack`, `v360`, `zoompan`, `yadif`, `w3fdif`.
- Objective quality/analysis filters: `psnr`, `ssim`, `xpsnr`, `vif`, `signalstats`, `showinfo`, `vectorscope`, `waveform`, `vmafmotion`, `siti`, `signature`.
- Metadata-producing filters/keys:
- `lavfi.ocr.*` (OCR text/confidence),
- `lavfi.readeia608.*`,
- `lavfi.readvitc.*`,
- `lavfi.scd.*`,
- `lavfi.signalstats.*`,
- palette/quantization and other per-frame stats.
- Framesync-dependent multi-input filters repeatedly noted (`overlay`, metric comparisons, `varblur`, etc.).
- Expression engines and shared variables: `iw/ih/ow/oh`, `sar/dar`, `n/t/pts`, per-filter constants and eval modes (`init` vs `frame`).
- Hardware graph setup primitives and requirements:
- `-init_hw_device`, `-filter_hw_device`,
- `hwupload` / `hwdownload`,
- pixel-format/memory-layout compatibility constraints.

### Dependencies and build-time gates
Many filters are conditional on external libs/hardware support:
- `--enable-libopencolorio` (`ocio`)
- `--enable-libtesseract` (`ocr`)
- `--enable-libopencv` (`ocv`)
- `--enable-libqrencode` (`qrencode`)
- `--enable-libquirc` (`quirc`)
- `--enable-libvidstab` (`vidstabdetect/vidstabtransform`)
- DNN/TensorFlow for `sr`
- `--enable-libzimg` (`zscale`)
- CUDA: toolkit / `--enable-cuda-nvcc` or `--enable-cuda-llvm`
- CUDA NPP: `--enable-libnpp --enable-nonfree`
- OpenCL: `--enable-opencl`

### Integration role in the repo
- Serves as the authoritative user-facing contract for filter behavior and CLI syntax.
- Couples directly to CLI UX and runtime graph composition rules.
- Provides expected metadata/log outputs used by downstream tooling (ffprobe parsing, QA pipelines, scene detection automation, subtitle/CC extraction, etc.).
- Defines parity between CPU and GPU filter families and where parity is intentionally incomplete.

### Risks / gotchas surfaced by this chunk
- Multi-input filters require strict alignment (resolution/pix_fmt/frame count/timestamps); misalignment causes wrong metrics or graph failures.
- Hardware filters are memory-domain sensitive; missing/misplaced `hwupload/hwdownload/format` breaks graphs.
- Feature asymmetry: GPU variants often support fewer formats/options than CPU filters (`colorspace_cuda`, `scale_cuda` limitations).
- Expression evaluation mode (`init` vs `frame`) affects variable availability (`n`, `t`) and runtime behavior.
- Some filters are high-memory/high-latency (`reverse`, `thumbnail` with large `n`, temporal filters).
- Version/compatibility notes matter (e.g., `uspp` availability gap, evolving rec references in `siti`).

### Study notes
- Treat this file as a DSL reference for FFmpeg filtergraphs: inputs, options, expressions, metadata, and command mutability.
- For implementation tracing, prioritize anchors in this chunk with high integration impact: `overlay`, `scale/zscale`, `setparams`, `tonemap`, `xstack`, `CUDA/OpenCL` sections.
- Build a quick matrix when researching behavior: `filter -> required libs/hw -> input constraints -> outputs(metadata/log) -> command support`.
