# Research: sources/multimedia/ffmpeg/doc/filters.texi

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/ffmpeg/doc/filters.texi`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/ffmpeg/doc/filters.texi/chunk-5c393e4afdcd-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/multimedia/ffmpeg/doc/filters.texi/chunk-5c393e4afdcd-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/multimedia/ffmpeg/doc/filters.texi/chunk-5c393e4afdcd-00003-of-00004_research.md` |
| 4 | 786432-954068 | `Docs/researches/chunks/sources/multimedia/ffmpeg/doc/filters.texi/chunk-5c393e4afdcd-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-5c393e4afdcd-00001-of-00004`

## CHUNK Notes — `sources/multimedia/ffmpeg/doc/filters.texi` (bytes `0-262144`)

### Purpose
This chunk is the core FFmpeg filter manual content in Texinfo format. It documents:
- Filtergraph model/syntax and escaping rules.
- CLI and API integration points for filtering.
- Runtime command/timeline semantics.
- A very large catalog of audio filters, audio sources/sinks, and the beginning of video filters.

### Important symbols / configuration
- **Filtergraph grammar and parsing**
  - Key parser/API anchor: `avfilter_graph_parse_ptr()` (`libavfilter/avfilter.h`).
  - BNF-like syntax for `FILTER`, `FILTERCHAIN`, `FILTERGRAPH`.
  - Link label semantics (`[in]...[out]`), default `in/out` labels, implicit pad linking rules.
- **CLI options and graph forms**
  - `-vf`, `-af`, `-filter`, `-filter_complex`.
  - `sws_flags=...;` prefix for auto-inserted scaler behavior.
  - FFmpeg CLI-only option-file loading syntax: `filter=/opt=/path`.
- **Escaping model**
  - Three escaping layers: option-level, filtergraph-level, shell-level.
  - Special characters: `:`, `\`, `[]`, `,`, `;`, `'`.
- **Runtime behavior controls**
  - Timeline `enable=` expressions (`t`, `n`, `pos`, `w`, `h`).
  - Runtime commands for `T`-marked options (`ffmpeg -h filter=<name>`).
  - Framesync common options for multi-input filters: `eof_action`, `shortest`, `repeatlast`, `ts_sync_mode`.

### Dependencies
- **Internal FFmpeg components**
  - `libavfilter`, `libswresample`, auto format/scaler insertion.
  - Programmatic source/sink APIs: `buffersrc.h`, `buffersink.h`.
- **External/optional libraries noted by filters**
  - `graphviz` (`dot`) + `tools/graph2dot`.
  - `PocketSphinx` (`asr`), `whisper.cpp` (`whisper`), `libmysofa` (`sofalizer`), `libbs2b`, `LADSPA`, `LV2`, `librubberband`, `libflite`.

### Integration role
- Canonical user-facing spec for filter behavior and options; drives CLI usage and generated manual pages.
- Bridges CLI syntax and libavfilter API semantics.
- Serves as the main reference for composing complex pipelines (analysis, effects, routing, source generation, sink/testing).

### Risks / pitfalls in this chunk
- **High escaping complexity** can easily cause invalid graphs in shells/scripts.
- **Runtime-vs-init options**: not all options are commandable; only documented command-support fields.
- **Auto-conversion side effects**: implicit format/resample/scale insertion can change performance/precision.
- **Deprecated fields/options present** (e.g., some `afir` options, `pos` in expressions) may mislead new users.
- **Doc/example fragility**: this chunk is very broad; examples can diverge from implementation across versions.

### Study notes
- Start with the “Filtering Introduction” + “Filtergraph syntax” + escaping section before per-filter study.
- Build a small validation workflow:
  - Prototype with `-filter_complex`, then inspect with `tools/graph2dot`.
  - Use analysis filters (`ashowinfo`, `astats`, `volumedetect`, `silencedetect`) to verify assumptions.
- For production pipelines, explicitly pin formats/rates/layouts (`aformat`, `aresample`, channel filters) to avoid implicit conversions.

### Chunk 2: `chunk-5c393e4afdcd-00002-of-00004`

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

### Chunk 3: `chunk-5c393e4afdcd-00003-of-00004`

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

### Chunk 4: `chunk-5c393e4afdcd-00004-of-00004`

## CHUNK Notes: `sources/multimedia/ffmpeg/doc/filters.texi` (chunk-5c393e4afdcd-00004-of-00004)

### Purpose
This chunk documents the tail of FFmpeg filter manuals, spanning:
- Hardware video filter families (`OpenCL`, `VAAPI`, `VideoToolbox`, `Vulkan`, `QSV`)
- Video sources/sinks
- Multimedia filters (audio<->video analysis/visualization, timing/metadata/control)
- Multimedia sources (`movie`/`amovie`, sync test generators)

It is primarily a contract/spec reference for filtergraph users: accepted options, expressions, runtime behavior, and examples.

### Important symbols and configuration surface
- Geometry/expression constants recur and are central: `iw/ih`, `ow/oh`, `x/y`, `sar`, `dar`, `PTS`, `TB`, `N`, `T`.
- OpenCL programmable path:
  - `program_opencl` and `openclsrc` define kernel ABI expectations (`image2d_t` args, frame index, per-plane dispatch, NDRange pixel mapping).
  - `xfade_opencl` adds custom transition kernels (`progress` argument).
- Hardware stack variants mirror software filters but add device/pixel-format constraints:
  - `overlay_*`, `pad_*`, `drawbox_vaapi`, `hstack/vstack/xstack_*`, `tonemap_*`, `transpose_*`.
- Vulkan setup is explicit:
  - Requires `-init_hw_device vulkan=...` + `-filter_hw_device ...`.
  - Upload/download and format bridging are first-class operational requirements.
- Analysis/control filters expose commandability and metadata plumbing:
  - `sendcmd/asendcmd`, `zmq/azmq`, `metadata/ametadata`, `select/aselect`, `setpts/asetpts`, `settb/asettb`.
- Audio visualization/synthesis family is extensive:
  - `showcqt`, `showcwt`, `showspectrum`, `showfreqs`, `showwaves`, `showspectrumpic`, `showwavespic`, `spectrumsynth`.
- Source/sink primitives:
  - `buffer`/`buffersink`, `nullsrc`/`nullsink`, synthetic generators (`testsrc*`, `color*`, `perlin`, `zoneplate`, `life`, `mandelbrot`, `qrencodesrc`, etc.), capture sources (`ddagrab`, `gfxcapture`).

### Dependencies and build/runtime requirements
- Compile-time feature gates called out throughout:
  - `--enable-vaapi`, `--enable-videotoolbox`, `--enable-vulkan` (+ `--enable-libglslang` or `--enable-libshaderc`), `--enable-libmfx` or `--enable-libvpl`, `--enable-frei0r`, `--enable-libqrencode`, `--enable-libzmq`.
- Runtime platform dependencies:
  - VAAPI device setup.
  - Apple VideoToolbox/CoreImage frameworks.
  - Windows D3D11 capture paths (`ddagrab`, `gfxcapture`).
  - Vulkan device initialization and hardware frame routing.

### Integration role in repository
- This file is a canonical user-facing API spec for libavfilter behavior.
- It links CLI usage, filtergraph syntax, and programmatic concepts (e.g., `buffersrc/buffersink`, frame metadata keys).
- It encodes cross-filter conventions:
  - Shared option names and expression language.
  - Framesync semantics (`shortest`, `repeatlast`, `eof_action`).
  - Command interfaces and runtime reconfiguration patterns.

### Risks and gotchas
- Hardware filters frequently require explicit `format`, `hwupload`, `hwdownload`; missing these causes init/runtime failures.
- Some filters do not enforce stable FPS (`gfxcapture`), requiring downstream `fps` if constant cadence is needed.
- `movie` looping can yield non-monotonic timestamps; timestamp rebasing (`setpts`) is often required.
- `concat` requires synchronized segment assumptions (timestamps starting at 0; compatible stream params) and can still desync if A/V durations differ.
- Programmable OpenCL filters/sources are ABI-sensitive: wrong kernel signature or size/format mismatch will fail.
- Documentation-level sharp edges visible in chunk:
  - Minor wording/typo inconsistencies (e.g., repeated “left side” in `gfxcapture` crop option descriptions), so behavior should be validated against implementation when precision matters.

### Study notes
- Best way to learn this section is by capability slices:
  - “Hardware backend parity” (`overlay/pad/stack/transpose/tonemap` across VAAPI/Vulkan/QSV/VT).
  - “Programmable GPU path” (`program_opencl`, `openclsrc`, `xfade_opencl`).
  - “Timing/control plane” (`setpts`, `settb`, `sendcmd`, `zmq`, `metadata`, `select`).
  - “Audio visualization + inversion” (`showspectrum` family + `spectrumsynth`).
- Keep a personal map of which filters are source/filter/sink and whether they output hardware frames, since that drives valid graph composition.
