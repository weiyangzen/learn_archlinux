# Research: sources/multimedia/ffmpeg/presets/libvpx-1080p.ffpreset

Source group: `group-023626-1b43d702cff2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/presets/libvpx-1080p.ffpreset`
- **Purpose**: VP8 (`libvpx`) preset tuned for 1080p-class outputs, likely for VOD-style quality (`deadline=good`, `cpu-used=0`).
- **Important symbols/config**:
  - `vcodec=libvpx`: selects VP8 encoder path.
  - `g=120`: GOP/keyframe interval.
  - `lag-in-frames=16`: lookahead depth.
  - `vprofile=1`: higher profile than 720p/360p presets here.
  - `qmin=11`, `qmax=51`: bounded quantizer range (avoids worst extremes).
  - `slices=4`: parallelization/packetization split.
  - `b=2M`: target bitrate.
  - Pass-2-only block: `maxrate/minrate`, `auto-alt-ref`, `arnr-*`.
- **Dependencies**: FFmpeg build with `libvpx`; pass-2 options only matter in two-pass flow.
- **Integration role**: Top-rung preset in a resolution ladder; shares core rate-control/alt-ref policy with 720p presets.
- **Risks**: `b=2M` for 1080p can be quality-limiting in complex scenes; settings are latency-unfriendly (lookahead + alt-ref).
- **Study notes**: Compare with `1080p50_60` variant: only major delta is deeper lookahead (`25`).

### `sources/multimedia/ffmpeg/presets/libvpx-1080p50_60.ffpreset`
- **Purpose**: 1080p preset variant for 50/60 fps sources.
- **Important symbols/config**:
  - Same as 1080p baseline except `lag-in-frames=25` (vs 16), increasing temporal lookahead.
  - Keeps `vprofile=1`, `b=2M`, `slices=4`, and same pass-2 knobs.
- **Dependencies**: Same `libvpx` + practical need for two-pass to activate noted block.
- **Integration role**: High-framerate branch of 1080p profile in the preset family.
- **Risks**: More lookahead increases encode latency/memory; unchanged bitrate at higher fps may further reduce per-frame quality.
- **Study notes**: Treat as a framerate-specialized sibling, not a separate quality tier.

### `sources/multimedia/ffmpeg/presets/libvpx-360p.ffpreset`
- **Purpose**: Low-resolution/low-bitrate VP8 preset for 360p outputs.
- **Important symbols/config**:
  - `vprofile=0` (lower profile than 1080p).
  - Wider quantizer range: `qmin=0`, `qmax=63` (full VP8 span, more compression flexibility).
  - `b=768k`, `maxrate=1.5M`, `minrate=40k` (lower rung targets).
  - No `slices` setting unlike 720p/1080p files.
  - Same alt-ref/ARNR pass-2 controls.
- **Dependencies**: `libvpx`; two-pass flow required for “ignored unless pass 2” section.
- **Integration role**: Bottom rung in this preset set; trades quality stability for bandwidth adaptability.
- **Risks**: Full quantizer span can produce visibly poor segments under pressure; absent `slices` may reduce parallel behavior consistency vs upper tiers.
- **Study notes**: Main outlier preset: lower profile, lower bitrate, and broader Q range.

### `sources/multimedia/ffmpeg/presets/libvpx-720p.ffpreset`
- **Purpose**: Mid-tier VP8 preset for 720p.
- **Important symbols/config**:
  - `vprofile=0`, `b=2M`, `slices=4`.
  - `lag-in-frames=16` (standard lookahead in non-50/60 variants).
  - `qmin=11`, `qmax=51` and same pass-2 alt-ref/ARNR block as 1080p.
- **Dependencies**: FFmpeg + `libvpx`; pass-2 block requires two-pass run.
- **Integration role**: Core “standard framerate” mid-rung preset; structurally aligned with 1080p baseline.
- **Risks**: Shared `b=2M` with 1080p implies ladder may not scale bitrate proportionally by resolution.
- **Study notes**: Good comparator for 1080p: profile differs (`0` vs `1`) more than bitrate.

### `sources/multimedia/ffmpeg/presets/libvpx-720p50_60.ffpreset`
- **Purpose**: 720p preset variant for 50/60 fps sources.
- **Important symbols/config**:
  - Same as 720p baseline except `lag-in-frames=25` (deeper lookahead).
  - Retains `vprofile=0`, `b=2M`, `slices=4`, and same pass-2 options.
- **Dependencies**: Same encoder/runtime dependencies; two-pass needed for pass-2 section effects.
- **Integration role**: High-framerate sibling to 720p standard preset.
- **Risks**: Higher lookahead adds latency; fixed bitrate at higher fps can lower frame-level quality.
- **Study notes**: Family pattern is consistent: 50/60 presets mainly raise `lag-in-frames` from `16` to `25`.

