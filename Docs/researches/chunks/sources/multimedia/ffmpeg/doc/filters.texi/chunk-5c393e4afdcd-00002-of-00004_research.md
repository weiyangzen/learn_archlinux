## `sources/multimedia/ffmpeg/doc/filters.texi` (CHUNK `chunk-5c393e4afdcd-00002-of-00004`)

### Purpose
This chunk is the middle of FFmpeg’s video-filter manual, documenting many filters from `cas` through the start of `msad`. It defines user-facing behavior, option names/ranges/defaults, command-time mutability, and practical examples for filtergraph composition.

### Important symbols and configuration
- Repeated option conventions: `planes`, `strength`, `mode`, `threshold`, `radius`, `interp`, `format`, `fps`, `color`, `similarity`, `blend`.
- Runtime control pattern: many filters state “supports same commands as options”, so options can be changed via `sendcmd`/commands.
- Multi-input/framesync-heavy filters appear often: `convolve`, `deconvolve`, `corr`, `identity`, `lut2`, `mix`, `haldclut`, `hysteresis`, `masked*`, `fieldmatch`.
- Expression engines are central in filters like `crop`, `drawtext`, `hue`, `eq`, `geq`, `fftfilt`; variable sets (`n`, `t`, `pts`, `iw/ih`, etc.) are critical.
- Color pipeline controls are extensive: `colormatrix`, `colorspace`, `colorchannelmixer`, `lut/lutrgb/lutyuv`, `lut1d/lut3d`, `libplacebo` color/tone-map options.
- Telecine/interlace pipeline primitives: `fieldmatch`, `decimate`, `dejudder`, `detelecine`, `idet`, `fieldorder`, `interlace`, `mcdeint`, `estdif`.

### Dependencies and external enablement
- Library/build-gated filters:
  - `drawtext`: `--enable-libfreetype`, `--enable-libharfbuzz`, optionally `libfontconfig`, `libfribidi`.
  - `frei0r`: `--enable-frei0r`.
  - `derain`/`dnn_processing`: TensorFlow/OpenVINO/Libtorch build flags and model format coupling.
  - `lensfun`: requires lensfun DB and camera/lens metadata.
  - `libvmaf`/`libvmaf_cuda`: external libvmaf (+ CUDA stack for `_cuda` variant).
  - `drawvg`: `--enable-cairo`.
- Hardware path filters require explicit hw frame formats/devices: `hwupload`, `hwdownload`, `hwmap`, `deinterlace_d3d12`, `mestimate_d3d12`, `hwupload_cuda`, `frc_amf`, `coreimage`, `libplacebo`.

### Integration role
- Serves as the contract between CLI/filtergraph users and libavfilter internals.
- Provides compositional recipes (e.g., IVTC chains like `fieldmatch,decimate`; DNN pre/post format conversion; hardware upload/download loops).
- Encodes safety/behavior expectations for downstream tools that auto-generate filtergraphs.

### Risks and pitfalls
- Easy to misconfigure due to overlapping names and similar filters (`chromakey` vs `colorkey`, `hsvkey`, `lumakey`).
- Many filters rely on correct metadata/tags (`colorspace`, interlace flags, side data for MVs/bboxes).
- Hardware filters fail silently/indirectly if device or pixel format negotiation is wrong.
- Some options trade correctness for speed (`colorspace fast=1`, simplified deinterlace/motion modes).
- Telecine/deinterlace chains are order-sensitive; wrong order can create cadence artifacts or VFR/CFR mismatch.

### Study notes
- Best studied by capability clusters: keying/matting, color science, restoration/denoise, temporal cadence, hardware acceleration, and diagnostics.
- Prioritize cross-cutting semantics: `framesync`, expression syntax, command mutability, and metadata side-data dependencies.
- For implementation reading later, map these doc sections to corresponding filter source files to verify defaults, edge-case handling, and command parsing behavior.
