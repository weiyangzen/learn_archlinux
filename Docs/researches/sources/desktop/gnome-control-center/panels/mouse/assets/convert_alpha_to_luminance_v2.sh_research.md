# Research: sources/desktop/gnome-control-center/panels/mouse/assets/convert_alpha_to_luminance_v2.sh

Source group: `group-010042-bb9ce6431fa5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/mouse/assets/convert_alpha_to_luminance.sh`
- **Purpose:** Batch-rewrite one or more `.webm` files so alpha is converted into grayscale luminance in RGB channels, then save back to the original filename.
- **Important symbols/config:** `convert()` function; ffmpeg filter `geq=r='alpha(X, Y)':g='alpha(X, Y)':b='alpha(X, Y)'`; output flags `-metadata:s:v:0 alpha_mode=0 -pix_fmt yuv420p -colorspace bt709 -crf 5 -b:v 0`; temp output `_tmp.webm`.
- **Dependencies:** `bash`, `ffmpeg` with `libvpx-vp9` and `geq` support.
- **Integration role:** Offline asset-prep utility for gesture/tutorial videos in the mouse panel; not runtime panel logic.
- **Risks:** Exits with code `0` on missing args; in-place overwrite with fixed temp name (`_tmp.webm`) can race/collide; no backup on failure; no input validation.
- **Study notes:** This script encodes VP9 without alpha (`alpha_mode=0`) and forces BT.709 + `yuv420p`, likely for broad playback compatibility.

### `sources/desktop/gnome-control-center/panels/mouse/assets/convert_alpha_to_luminance_v2.sh`
- **Purpose:** Same conversion flow as v1, with explicit color transform added in the filter graph.
- **Important symbols/config:** Same `geq` alpha-to-RGB mapping, plus `colorspace=all=bt709:itrc=srgb` in `-vf`; same encoder/metadata/pixfmt flags and `_tmp.webm` replacement pattern.
- **Dependencies:** `bash`, `ffmpeg` with `libvpx-vp9`, `geq`, and `colorspace` filters.
- **Integration role:** Revised preprocessing variant for color-management consistency of the same asset set.
- **Risks:** Same operational risks as v1; extra colorspace conversion may change appearance versus earlier assets.
- **Study notes:** v2 likely exists to normalize transfer characteristics (`srgb`) before final BT.709 output.

### `sources/desktop/gnome-control-center/panels/mouse/assets/edge-scroll.webm`
- **Purpose:** Binary tutorial/demo animation asset for mouse/touchpad behavior.
- **Important symbols/config:** Embedded metadata shows `SCENE=edge scroll`, `DURATION=00:00:04.000000000`, `ALPHA_MODE=0`, codec `VP9` (`Lavc61.3.100 libvpx-vp9`), muxer `Lavf61.1.100`, source blend path `.../mouse-touchpad-v3.blend`, date `2024/11/14 12:48:25`.
- **Dependencies:** Runtime playback depends on WebM/VP9 decode support in GNOME stack.
- **Integration role:** UI help/illustration media for the mouse panel.
- **Risks:** Binary asset drift is hard to review in diffs; codec/profile compatibility issues on constrained systems.
- **Study notes:** Metadata indicates this is pre-rendered from a Blender scene, then VP9 encoded with no alpha channel.

### `sources/desktop/gnome-control-center/panels/mouse/assets/push-areas.webm`
- **Purpose:** Binary gesture-demo asset.
- **Important symbols/config:** Metadata includes `SCENE=push areas`, `DURATION=00:00:04.033000000`, `ALPHA_MODE=0`, VP9/libvpx encoding, same Blender source path family, date `2024/11/14 12:52:23`.
- **Dependencies:** WebM/VP9 playback support.
- **Integration role:** Likely paired with a specific mouse/touchpad setting explanation in panel UI.
- **Risks:** Slightly non-integer duration (4.033s) may affect timing assumptions if synchronized with UI state changes.
- **Study notes:** Same production pipeline signature as other assets (Blender scene -> FFmpeg VP9).

### `sources/desktop/gnome-control-center/panels/mouse/assets/push-to-click-anywhere.webm`
- **Purpose:** Binary demo asset for “touch push to click anywhere” behavior.
- **Important symbols/config:** Metadata shows `SCENE=touch push to click anywhere`, `DURATION=00:00:04.000000000`, `ALPHA_MODE=0`, VP9/libvpx, date `2024/11/14 12:53:16`.
- **Dependencies:** WebM/VP9 decoder path in GNOME media widgets.
- **Integration role:** Contextual instructional animation in mouse/touchpad settings.
- **Risks:** Content updates are opaque in text diffs; requires manual playback QA for regressions.
- **Study notes:** Naming and timestamp suggest it is part of the same render batch as other mouse panel demos.

### `sources/desktop/gnome-control-center/panels/mouse/assets/scroll-2finger.webm`
- **Purpose:** Binary demo asset for two-finger scroll interaction.
- **Important symbols/config:** Metadata includes `SCENE=2finger`, `DURATION=00:00:04.000000000`, `ALPHA_MODE=0`, VP9/libvpx encoder, date `2024/11/14 12:47:59`.
- **Dependencies:** WebM/VP9 playback.
- **Integration role:** Visual instruction for two-finger scrolling setting/behavior.
- **Risks:** Binary-only reviewability; if asset must be recolored/reprocessed, pipeline consistency with conversion scripts matters.
- **Study notes:** Earliest timestamp among listed assets; likely part of a sequential export pass from the same `.blend` source.

