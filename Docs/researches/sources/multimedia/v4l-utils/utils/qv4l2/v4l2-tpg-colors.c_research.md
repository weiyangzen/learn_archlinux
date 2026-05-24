# Research: sources/multimedia/v4l-utils/utils/qv4l2/v4l2-tpg-colors.c

Source group: `group-026323-a1346431ad2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/utils/qv4l2/qv4l2.cpp`
- **Purpose:** Main Qt application implementation for `qv4l2` (device open/close, UI actions, capture loop, output/test-pattern loop, VBI/SDR handling, CLI parsing).
- **Important symbols/config:** `ApplicationWindow`, `SaveDialog`, `CapMethod` flow (`read`/`mmap`/`userptr`), render selection (`QV4L2_RENDER_GL` vs `QV4L2_RENDER_QT`), colorspace override menus, raw open path via `libv4l_dev_ops rawDevOps`.
- **Dependencies:** Qt Widgets/signals/slots, V4L2 ioctls/events, `cv4l_*` helpers, `libv4lconvert`, optional ALSA (`HAVE_ALSA`), optional Qt GL (`HAVE_QTGL`).
- **Integration role:** Central coordinator tying together `GeneralTab`, `VbiTab`, `CaptureWin*`, raw-to-sliced VBI parser, TPG controls, and filesystem save paths (snapshots/raw frames).
- **Risks:** Heavy manual lifetime management (`new/delete`, notifiers, buffers) across many error paths; mixed wrapped/unwrapped ioctl behavior; runtime feature branching can hide edge-case regressions (radio/SDR/VBI/output modes).
- **Study notes:** Key execution chains are `capStart()` -> `startStreaming()` -> `capFrame/capVbiFrame/capSdrFrame`, and output chain `outStart()` -> `outFrame()`. CLI supports `-d/-V/-r/-S/-t` plus `-R` raw mode.

## `sources/multimedia/v4l-utils/utils/qv4l2/qv4l2.desktop`
- **Purpose:** Desktop launcher metadata for GUI environments.
- **Important symbols/config:** `Exec=qv4l2`, `Icon=qv4l2`, `Categories=AudioVideo`, Portuguese localization entries.
- **Dependencies:** Desktop entry spec and installed icon/binary names.
- **Integration role:** Enables menu/launcher discovery after install.
- **Risks:** If binary/icon install names diverge, launcher breaks.
- **Study notes:** Keywords include `video;grabber;V4L`.

## `sources/multimedia/v4l-utils/utils/qv4l2/qv4l2.h`
- **Purpose:** Primary declarations for the main window, capture state, slots, and helper types.
- **Important symbols/config:** `ApplicationWindow : QMainWindow, cv4l_fd`, maps (`CtrlMap`, `WidgetMap`, `ClassMap`), `CTRL_FLAG_DISABLED`, capture/render enums, TPG/VBI/audio/capture members.
- **Dependencies:** Qt, `libv4l2`, `cv4l-helpers`, `raw2sliced`, capture window interfaces.
- **Integration role:** Contract shared across `qv4l2.cpp`, `tpg-tab.cpp`, and other tabs/windows.
- **Risks:** Large monolithic class with many responsibilities; state coupling increases regression risk when touching capture/tab logic.
- **Study notes:** Good index for available slots/features before tracing cpp logic.

## `sources/multimedia/v4l-utils/utils/qv4l2/qv4l2.png`
- **Purpose:** App/icon bitmap asset.
- **Important symbols/config:** PNG raster, appears 16x16-class icon.
- **Dependencies:** Referenced by Qt resource system and desktop entry icon name.
- **Integration role:** Visual identity in UI/toolbars/launchers.
- **Risks:** Binary asset; no code-level validation.
- **Study notes:** Companion size-specific icons also exist.

## `sources/multimedia/v4l-utils/utils/qv4l2/qv4l2.pro`
- **Purpose:** qmake build recipe for the qv4l2 utility.
- **Important symbols/config:** `MESON_BUILD_PATH`, forced include of `config.h`, Qt module toggles (`widgets`, `core5compat`, `openglwidgets`, `opengl`), source/header lists, `LIBS` links.
- **Dependencies:** Local meson build artifacts (`build-meson`) and libv4l/libmedia_dev outputs.
- **Integration role:** Legacy/alternate build path tying qv4l2 UI to shared v4l-utils libs and TPG sources.
- **Risks:** Hardcoded local path assumptions; optional ALSA/GL toggles can drift from `config.h`.
- **Study notes:** Build uses both in-tree sources and generated/externally built libs.

## `sources/multimedia/v4l-utils/utils/qv4l2/qv4l2.qrc`
- **Purpose:** Qt resource manifest for toolbar/menu icons.
- **Important symbols/config:** `<qresource prefix="/">` listing PNG files.
- **Dependencies:** Must match actual asset filenames.
- **Integration role:** Enables `QIcon(":/...png")` usage throughout UI code.
- **Risks:** Missing/renamed assets fail at runtime icon load.
- **Study notes:** Includes fullscreen enter/exit and capture-control icons.

## `sources/multimedia/v4l-utils/utils/qv4l2/qv4l2.svg`
- **Purpose:** Vector source for qv4l2 icon artwork.
- **Important symbols/config:** Inkscape metadata, CC BY-SA 3.0 attribution notes.
- **Dependencies:** Design tooling, conversion pipeline to PNG sizes.
- **Integration role:** Master editable icon asset for generating raster variants.
- **Risks:** Licensing/attribution must be preserved when redistributing derived assets.
- **Study notes:** Metadata indicates origin and contributor history.

## `sources/multimedia/v4l-utils/utils/qv4l2/qv4l2_16x16.png`
- **Purpose:** 16x16 icon bitmap.
- **Important symbols/config:** PNG size-specific variant.
- **Dependencies:** Packaging/theme/icon selection behavior.
- **Integration role:** Small-size icon rendering.
- **Risks:** Duplication with similarly sized `qv4l2.png` can confuse maintenance.
- **Study notes:** Likely generated from `qv4l2.svg`.

## `sources/multimedia/v4l-utils/utils/qv4l2/qv4l2_24x24.png`
- **Purpose:** 24x24 icon bitmap variant.
- **Important symbols/config:** PNG, explicit 24x24 dimensions.
- **Dependencies:** Resource packaging.
- **Integration role:** Medium-size icon clarity.
- **Risks:** Binary drift if regenerated inconsistently with other sizes.
- **Study notes:** Same visual family as other qv4l2 icons.

## `sources/multimedia/v4l-utils/utils/qv4l2/qv4l2_32x32.png`
- **Purpose:** 32x32 icon bitmap variant.
- **Important symbols/config:** PNG, 32x32 dimensions.
- **Dependencies:** UI scaling paths.
- **Integration role:** Standard toolbar/app icon use on many desktops.
- **Risks:** None beyond asset consistency.
- **Study notes:** Included as source asset; not directly listed in qrc snippet.

## `sources/multimedia/v4l-utils/utils/qv4l2/qv4l2_64x64.png`
- **Purpose:** 64x64 icon bitmap variant.
- **Important symbols/config:** PNG, 64x64 dimensions.
- **Dependencies:** High-DPI/icon-theme contexts.
- **Integration role:** Larger launcher/icon displays.
- **Risks:** Large binary churn in diffs when regenerated.
- **Study notes:** Useful baseline for checking raster quality.

## `sources/multimedia/v4l-utils/utils/qv4l2/raw2sliced.cpp`
- **Purpose:** Raw VBI waveform slicer/parser, converting sampled VBI lines into `v4l2_sliced_vbi_*` data.
- **Important symbols/config:** `services[]` definitions (Teletext/VPS/WSS/Caption), `low_pass_bit_slicer_Y8`, `vbi_bit_slicer_prepare`, public `vbi_prepare` + `vbi_parse`.
- **Dependencies:** Linux V4L2 VBI structures, copied/adapted libzvbi slicing logic.
- **Integration role:** Used by qv4l2 VBI capture path to decode raw VBI into service-tagged sliced packets.
- **Risks:** Signal-processing thresholds/phase assumptions are format-sensitive; service table changes may require careful bounds review.
- **Study notes:** `vbi_prepare` filters active services by std/line ranges; `vbi_parse` iterates both fields and annotates service lines.

## `sources/multimedia/v4l-utils/utils/qv4l2/raw2sliced.h`
- **Purpose:** Public interface/types for raw-to-sliced VBI conversion.
- **Important symbols/config:** `VBI_MAX_SERVICES`, `vbi_bit_slicer`, `vbi_handle`, declarations of `vbi_prepare`/`vbi_parse`.
- **Dependencies:** `<linux/videodev2.h>`, `bool`.
- **Integration role:** Shared contract used by qv4l2 VBI path.
- **Risks:** `VBI_MAX_SERVICES` is fixed; adding services in cpp requires matching capacity.
- **Study notes:** `vbi_parse` caller must allocate `count[0] + count[1]` output entries.

## `sources/multimedia/v4l-utils/utils/qv4l2/saveraw.png`
- **Purpose:** Toolbar/menu icon for raw frame saving.
- **Important symbols/config:** PNG binary with embedded metadata/license text.
- **Dependencies:** Listed in qrc and referenced by `:/saveraw.png`.
- **Integration role:** UI affordance for toggling raw-frame file output.
- **Risks:** Asset-only; functional dependency is filename stability.
- **Study notes:** Pairs with `saveRaw(bool)` flow in main cpp.

## `sources/multimedia/v4l-utils/utils/qv4l2/snapshot.png`
- **Purpose:** Icon for snapshot action.
- **Important symbols/config:** PNG binary.
- **Dependencies:** qrc resource and action icon binding.
- **Integration role:** Visual trigger for one-shot frame save.
- **Risks:** None beyond resource path correctness.
- **Study notes:** Tied to `m_makeSnapshot`/`makeSnapshot()` logic.

## `sources/multimedia/v4l-utils/utils/qv4l2/start.png`
- **Purpose:** Icon for start capturing action.
- **Important symbols/config:** PNG, includes metadata from Oxygen icon source.
- **Dependencies:** qrc and action setup.
- **Integration role:** Start/stop capture UX.
- **Risks:** None functional.
- **Study notes:** Linked to checkable `m_capStartAct`.

## `sources/multimedia/v4l-utils/utils/qv4l2/step.png`
- **Purpose:** Icon for single-step capture action.
- **Important symbols/config:** PNG binary.
- **Dependencies:** qrc and step action wiring.
- **Integration role:** One-frame-at-a-time capture UX.
- **Risks:** None functional.
- **Study notes:** Used with `m_singleStep` logic and notifier enable/disable.

## `sources/multimedia/v4l-utils/utils/qv4l2/tpg-tab.cpp`
- **Purpose:** Builds and handles the “Test Pattern Generator” tab UI and updates `tpg_data`.
- **Important symbols/config:** `addTpgTab`, movement/aspect/border/SAV/EAV/alpha/fill slots, colorspace/xfer/encoding/quantization controls, `tpgDefaultColorspace`, `tpgColorspaceChanged`.
- **Dependencies:** Qt widgets; V4L2 output capability queries; v4l2-tpg helper API.
- **Integration role:** UI control plane for output-side synthetic pattern generation.
- **Risks:** Signal-slot string wiring is runtime-checked; in this snippet, transfer-function combo connects to `tpgXferFuncChanged(int)` while visible declarations emphasize `tpgColorspaceChanged`, so this path should be verified in full codebase.
- **Study notes:** `updateLimRGBRange()` derives default limited/full RGB behavior from output standard/timings.

## `sources/multimedia/v4l-utils/utils/qv4l2/v4l2-tpg-colors.c`
- **Purpose:** Defines TPG base colors and large precomputed lookup tables for colorspace/transfer-function conversion; optionally includes generator program when `COMPILE_APP` is set.
- **Important symbols/config:** `tpg_colors`, `tpg_rec709_to_linear`, `tpg_linear_to_rec709`, `tpg_csc_colors[...]`; generator-side conversion matrices and transfer functions.
- **Dependencies:** V4L2 enums/types, `v4l2-tpg-colors.h`, `math.h` (generator mode).
- **Integration role:** Performance-critical lookup backend for TPG color correctness across many colorspace/xfer combinations.
- **Risks:** Very large static data is hard to audit manually; generator and checked-in table can drift if regeneration workflow is inconsistent.
- **Study notes:** File is intentionally dual-purpose: production tables by default, reproducible regeneration via `gcc ... -DCOMPILE_APP`.

