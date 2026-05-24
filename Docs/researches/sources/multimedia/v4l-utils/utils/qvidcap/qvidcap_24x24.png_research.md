# Research: sources/multimedia/v4l-utils/utils/qvidcap/qvidcap_24x24.png

Source group: `group-026325-d34f1950dd3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/capture.cpp`
- **Purpose**: Core runtime/controller for `CaptureWin` (`QOpenGLWidget`) handling capture input modes (V4L2 device, file, socket, TPG, test), format override UI, frame flow, and timing/stepping.
- **Important symbols/config**: global override tables (`formats`, `fields`, `colorspaces`, `xfer_funcs`, `ycbcr_encs`, `hsv_encs`, `quantizations`), mode setters (`setModeV4L2`, `setModeSocket`, `setModeFile`, `setModeTPG`, `setModeTest`), format normalization (`setV4LFormat`, `updateV4LFormat`), stepping/pause logic (`m_singleStep*`, `m_pause`), test sweep logic in `tpgUpdateFrame`.
- **Dependencies**: Qt widgets/signals/timers/socket notifier; cv4l helper types (`cv4l_fd`, `cv4l_fmt`, `cv4l_queue`, `cv4l_buffer`); stream codec helpers (`rle_decompress`, FWHT alloc/decompress); info-string helpers (`fcc2s`, `pixfmt2s`, etc.).
- **Integration role**: Bridges CLI-selected mode (`qvidcap.cpp`) with rendering path (`paint.cpp`): updates `m_v4l_fmt`, owns current frame buffers, triggers shader rebuilds (`m_updateShader`), and feeds GL upload/render functions.
- **Risks**: large state machine across modes/events; socket reconnection path resets buffers/context frequently; abrupt `std::exit` on many runtime errors; potential bug smell in `updateOrigValues()` (`m_origXferFunc` overwritten with `V4L2_YCBCR_ENC_601` when `m_is_rgb`).
- **Study notes**: read this with `paint.cpp` to understand when texture/shader rebuild happens; follow `setV4LFormat -> updateOrigValues -> updateShader` for override semantics; inspect key handling for resolution/padding overrides.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/capture.h`
- **Purpose**: `CaptureWin` class contract, mode enums, test-mask constants, and shared format arrays used by UI/CLI and test sweeps.
- **Important symbols/config**: `AppMode`, `TestState`, `MAX_TEXTURES_NEEDED=3`, many setters for overrides and runtime toggles; private shader/render method families (`shader_*`, `render_*`).
- **Dependencies**: Qt OpenGL widget stack, qvidcap types, C linkage to `v4l2-tpg.h` and `v4l-stream.h`.
- **Integration role**: Central interface between main app (`qvidcap.cpp`) and implementation split across `capture.cpp` (control/data) + `paint.cpp` (GL compile/upload/draw).
- **Risks**: very broad mutable state surface (many `m_override*`/`m_orig*` fields), easy to desynchronize behavior if one setter/path is missed.
- **Study notes**: use this as a map before reading `.cpp` files; especially useful for tracing which slot handles which menu/hotkey.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/codec-fwht.c`
- **Purpose**: FWHT codec core (block transform, quantization, RLC packing, frame encode/decode for luma/chroma/alpha).
- **Important symbols/config**: zigzag order table, quant tables (`quant_table`, `quant_table_p`), block type logic (`PBLOCK/IBLOCK`), RLC functions (`rlc`, `derlc`), plane/frame APIs (`fwht_encode_frame`, `fwht_decode_frame`).
- **Dependencies**: Linux/V4L2 types/macros, endian helpers, `codec-fwht.h`.
- **Integration role**: Algorithm engine used by V4L2 FWHT frontend (`codec-v4l2-fwht.c`) and stream transport helpers (`v4l-stream.c`).
- **Risks**: complex low-level pointer arithmetic and manual bounds handling; malformed input protection exists but still sensitive (`OVERFLOW_BIT`, buffer headroom assumptions).
- **Study notes**: understand encode path per 8x8 block first (`decide_blocktype -> fwht/fwht16 -> quantize -> rlc`), then decode mirror path (`derlc -> dequantize -> ifwht`).

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/codec-v4l2-fwht.c`
- **Purpose**: V4L2-facing wrapper around FWHT codec: pixel-format metadata mapping, raw plane pointer setup, compressed header/flag handling.
- **Important symbols/config**: `v4l2_fwht_pixfmts[]`, format lookup/validation APIs, `prepare_raw_frame`, `v4l2_fwht_encode`, `v4l2_fwht_decode`.
- **Dependencies**: V4L2 FWHT headers/flags, codec core functions.
- **Integration role**: Adapts capture memory layout to codec core; consumed by `v4l-stream.c` (`fwht_alloc/compress/decompress` path).
- **Risks**: strict assumptions on plane layout/strides/version/flags; decode rejects width/height changes (`TODO` says no dynamic resolution yet).
- **Study notes**: this file is the authoritative mapping between V4L2 pixel formats and FWHT component semantics.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/meson.build`
- **Purpose**: Meson build/install definition for qvidcap executable/resources/manpage.
- **Important symbols/config**: `qvidcap_option` gating on Qt OpenGL support; source/dependency lists; `qt5/qt6.preprocess` for MOC + qrc; `configure_file` generating `v4l2-convert.h` from GLSL.
- **Dependencies**: Qt, OpenGL, libv4l2 stack, ALSA, threads, perl.
- **Integration role**: Ensures shader source embedding and Qt meta-object generation are part of build pipeline.
- **Risks**: build skipped silently when deps missing (`subdir_done`); shader-generation step depends on perl and file list correctness.
- **Study notes**: compare with `qvidcap.pro` for legacy/non-Meson flow differences.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/paint.cpp`
- **Purpose**: OpenGL lifecycle and rendering backend for `CaptureWin`: shader compilation wiring, texture allocation/upload, and draw call execution.
- **Important symbols/config**: `initializeGL`, `paintGL`, `changeShader`, `shader_*`, `render_*`; embedded `prog` (`v4l2-convert.h`) and `defines[]` macro injection table.
- **Dependencies**: OpenGL 3.3 / GLES3 APIs, Qt GL wrappers, V4L2 format constants.
- **Integration role**: Consumes `m_v4l_fmt` + current buffers from `capture.cpp`, configures textures/shader macros, and renders converted RGB to screen.
- **Risks**: frequent GL object creation in `paintGL` (VAO/VBO each frame) may be suboptimal; strict `checkError -> exit` behavior; texture packing/row-length math is format-sensitive.
- **Study notes**: debug rendering issues by pairing each pixfmt case in `paintGL` with matching `shader_*` and `render_*` paths.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/qvidcap.1.in`
- **Purpose**: Man page template documenting CLI options, mode-specific behavior, hotkeys, and exit semantics.
- **Important symbols/config**: option coverage for device/file/socket/tpg/test; hotkey mapping for runtime overrides.
- **Dependencies**: `@MAN_PACKAGE_VERSION@` substitution from build system.
- **Integration role**: User-facing contract for behavior implemented mainly in `qvidcap.cpp` + `capture.cpp`.
- **Risks**: drift vs actual parser logic (some parser inconsistencies exist in code).
- **Study notes**: use as expected-behavior baseline, then verify discrepancies against `qvidcap.cpp`.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/qvidcap.cpp`
- **Purpose**: Application entrypoint; CLI parsing; mode setup; V4L2/socket/TPG initialization; Qt window/bootstrap and streaming start.
- **Important symbols/config**: `usage*`, parser helpers (`processOption`, `isOptArg`, `isOption`), parse functions for field/colorspace/xfer/etc., `initSocket`, main mode branch in `main()`.
- **Dependencies**: Qt app/windowing, cv4l APIs, V4L stream protocol helpers, TPG helpers.
- **Integration role**: Builds `CaptureWin` state from CLI and environment, then starts capture/read/test loops.
- **Risks**: option parsing quirks/bugs: short `-H` reused for both `--height` and `--hsv-enc` (ordering makes HSV short form effectively shadowed), `--square` branch has a no-op condition before assignment branch.
- **Study notes**: read with `qvidcap.1.in` to detect contract mismatches; mode-specific setup is concentrated in the final third of `main()`.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/qvidcap.desktop`
- **Purpose**: Desktop launcher metadata.
- **Important symbols/config**: `Exec=qvidcap`, `Icon=qvidcap`, `Categories=AudioVideo`.
- **Dependencies**: system desktop-entry handling and installed icon assets.
- **Integration role**: enables GUI launch integration in desktop environments.
- **Risks**: minimal; correctness depends on installed binary/icon names.
- **Study notes**: pair with Meson icon install logic.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/qvidcap.h`
- **Purpose**: small shared header exposing socket helpers and pulling core includes.
- **Important symbols/config**: declarations `read_u32`, `initSocket`.
- **Dependencies**: libv4l2 include ordering (`libv4l2.h` before cv4l helpers), `capture.h`.
- **Integration role**: glue header for `qvidcap.cpp` and other translation units needing socket/frame-format bootstrap helpers.
- **Risks**: include coupling (`capture.h` pulled into app header) broadens compile dependencies.
- **Study notes**: primarily structural; logic lives in `.cpp`.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/qvidcap.png`
- **Purpose**: raster icon asset.
- **Important symbols/config**: PNG binary content (shown as 16x16-like header).
- **Dependencies**: referenced by Qt resource file and desktop icon installation.
- **Integration role**: app/window icon.
- **Risks**: none in code path; asset corruption would only affect visuals.
- **Study notes**: binary blob; inspect with image tools if needed.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/qvidcap.pro`
- **Purpose**: legacy qmake project file for building qvidcap outside Meson.
- **Important symbols/config**: Qt module selection by version, manual include/lib paths, custom target generating `v4l2-convert.h`, source list.
- **Dependencies**: local Meson build output for `config.h` and built libraries; perl for shader header generation.
- **Integration role**: alternate build path, useful for developer local workflows.
- **Risks**: path assumptions (`MESON_BUILD_PATH`) are environment-specific; can drift from Meson source lists/options.
- **Study notes**: verify source paths (`../common/...`) vs current tree when troubleshooting qmake builds.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/qvidcap.qrc`
- **Purpose**: Qt resource collection embedding `qvidcap.png`.
- **Important symbols/config**: resource prefix `/`, single file entry.
- **Dependencies**: Qt resource compiler via Meson/qmake preprocess steps.
- **Integration role**: allows runtime `QIcon(":/qvidcap.png")`.
- **Risks**: if filename/path changes, icon lookup fails.
- **Study notes**: keep synced with icon filename.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/qvidcap.svg`
- **Purpose**: scalable vector icon source (Inkscape-authored), plus license metadata.
- **Important symbols/config**: metadata includes CC BY-SA 3.0 attribution/licensing info.
- **Dependencies**: installed as scalable icon by Meson.
- **Integration role**: high-DPI icon rendering in desktop environments.
- **Risks**: license obligations for distribution (already annotated in metadata).
- **Study notes**: source-of-truth visual asset for generating PNG variants.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/qvidcap_16x16.png`
- **Purpose**: fixed-size icon asset (16x16).
- **Integration role**: installed under hicolor theme path.
- **Risks**: none beyond packaging consistency.
- **Study notes**: appears to match `qvidcap.png` payload.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/qvidcap_24x24.png`
- **Purpose**: fixed-size icon asset (24x24).
- **Integration role**: desktop theme icon size variant.
- **Risks**: none beyond asset quality/consistency.
- **Study notes**: binary-only.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/qvidcap_32x32.png`
- **Purpose**: fixed-size icon asset (32x32).
- **Integration role**: desktop theme icon size variant.
- **Risks**: none beyond packaging consistency.
- **Study notes**: binary-only.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/qvidcap_64x64.png`
- **Purpose**: fixed-size icon asset (64x64).
- **Integration role**: desktop theme icon size variant.
- **Risks**: none beyond packaging consistency.
- **Study notes**: binary-only.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/v4l-stream.c`
- **Purpose**: stream transport helpers: RLE compress/decompress, Bayer-aware line handling, FWHT codec context alloc/free and compress/decompress wrappers.
- **Important symbols/config**: `rle_calc_bpl`, `rle_compress`, `rle_decompress`, `fwht_alloc/free/compress/decompress`, width/height bounds and macroblock assumptions.
- **Dependencies**: stream protocol constants (`v4l-stream.h`), FWHT frontend (`codec-v4l2-fwht`), networking endian helpers.
- **Integration role**: used on socket path in `CaptureWin::sockReadEvent` and for FWHT decode after receiving compressed frames.
- **Risks**: compression paths rely on alignment and protocol magic replacement logic; strict coded width/height divisibility by 8 for FWHT.
- **Study notes**: key file for understanding network frame packets vs on-screen buffers.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/v4l2-convert.glsl`
- **Purpose**: monolithic fragment shader implementing pixfmt unpacking, YUV/HSV/RGB conversion, transfer functions, quantization handling, colorspace transforms, and output to sRGB-like display.
- **Important symbols/config**: compile-time macros (`PIXFMT`, `COLSP`, `XFERFUNC`, `YCBCRENC`, `QUANT`, `IS_RGB`, `IS_HSV`, `FIELD`), matrices (`yuv2rgb`, `colconv`), transfer function branches.
- **Dependencies**: generated header embedding (`v4l2-convert.h`) and macro defines injected by `changeShader()`.
- **Integration role**: GPU conversion engine; all render paths in `paint.cpp` feed textures expected by this shader.
- **Risks**: very branch-heavy and macro-dependent; subtle errors can appear per format/encoding combination; maintenance complexity is high.
- **Study notes**: debug one pixfmt at a time; confirm texture channel mapping and quantization math together.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/v4l2-convert.pl`
- **Purpose**: converts GLSL text into C string-literal lines for inclusion as header source.
- **Important symbols/config**: concatenates line continuations ending in `\`, escapes backslashes, prints quoted lines.
- **Dependencies**: Perl runtime, called by Meson/qmake build steps.
- **Integration role**: build-time shader embedding tool.
- **Risks**: simple text transform; malformed GLSL continuation patterns could produce confusing generated C strings.
- **Study notes**: tiny but critical to make shader compilation reproducible across older GL implementations.

### FILE: `sources/multimedia/v4l-utils/utils/qvidcap/v4l2-info.cpp`
- **Purpose**: V4L2 enum/flag/string formatting utility library for diagnostics and human-readable logging.
- **Important symbols/config**: `fcc2s`, `pixfmt2s`, `field2s`, `colorspace2s`, `xfer_func2s`, `ycbcr_enc2s`, many `*flags2s` helpers.
- **Dependencies**: V4L2 headers and generated include `v4l2-pix-formats.h`.
- **Integration role**: heavily used by qvidcap UI/log paths for status printing and option labeling.
- **Risks**: mapping completeness must track kernel API evolution; stale mappings degrade UX/debug clarity.
- **Study notes**: treat as canonical label layer when adding new formats/flags elsewhere.

