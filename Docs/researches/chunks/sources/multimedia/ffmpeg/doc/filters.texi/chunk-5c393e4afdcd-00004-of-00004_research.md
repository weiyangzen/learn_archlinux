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
