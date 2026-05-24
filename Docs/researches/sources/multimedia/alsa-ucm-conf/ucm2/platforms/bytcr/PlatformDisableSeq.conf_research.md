# Research: sources/multimedia/alsa-ucm-conf/ucm2/platforms/bytcr/PlatformDisableSeq.conf

Source group: `group-023209-0f0365864f23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/platforms/bytcr/PlatformDisableSeq.conf`

- **Purpose:** Defines a shutdown/mute sequence for BYTCR platform routing by turning key mixer/gain switches `off` for both playback and capture paths.
- **Important symbols/config:**
  - Top-level `DisableSequence [ ... ]` block.
  - Uses UCM `cset` controls such as:
    - Playback route gates: `codec_out0 mix 0 pcm0_in`, `modem_out mix 0 pcm0_in`, `media0_out mix 0 media{0,1,3}_in`.
    - Playback gain switches: `media{0,1,3}_in Gain`, `pcm0_in Gain`, `codec_out0 Gain`, `modem_out Gain`.
    - Capture-side disable: `pcm1_out Gain`, `codec_in0 Gain`, `modem_in Gain`.
- **Dependencies:** Assumes ALSA SoC control names exactly match these strings on BYTCR hardware/driver topology; depends on UCM2 parser executing `cset`.
- **Integration role:** Acts as the “platform off” counterpart to enable sequencing, ensuring endpoints and key bridges are closed when profile/verb transitions disable audio.
- **Risks:** Any control-name drift breaks parts of the sequence silently at runtime; asymmetry with full routing graph (not every possible mux leg is explicitly touched here) could leave non-default paths if prior state was unusual.
- **Study notes:** This file focuses on hard-off gating via switches (minimal volume handling), especially `pcm0_in` playback fan-out and `pcm1_out` capture return.

## `sources/multimedia/alsa-ucm-conf/ucm2/platforms/bytcr/PlatformEnableSeq.conf`

- **Purpose:** Establishes the baseline BYTCR mixer/routing state for active use, enabling primary playback/capture paths and explicitly disabling unused/loopback paths.
- **Important symbols/config:**
  - Top-level `EnableSequence [ ... ]` block with extensive `cset`.
  - Media input policy:
    - `media0_in`, `media1_in`, `media3_in` enabled at volume `0`.
    - `media2_in` (commented as SWM loopback) forced off.
  - Playback backbone:
    - `media0_out` mixes from `media0/1/3_in` on, `media2_in` off.
    - `pcm0_in Gain` on.
    - `codec_out0` and `modem_out` source from `pcm0_in` only.
  - Capture backbone:
    - `codec_in0` and `modem_in` enabled.
    - `pcm1_out` mixes from `codec_in0` + `modem_in`.
  - Safety/cleanup:
    - `codec_out1`, `codec_in1`, `media_loop1/2_out`, `sprot_loop_out` fully disabled.
- **Dependencies:** Strongly tied to BYTCR control-map naming and the presence of SSP-linked paths (as noted in comments for SSP2/SSP0).
- **Integration role:** Serves as canonical “known-good” platform init state before higher-level UCM use cases/devices apply additional path-specific controls.
- **Risks:** Highly hardware-topology-specific; reuse on variants may fail or misroute audio. Mixed numeric volume formats (`0` vs `0%`) rely on control type compatibility. Large explicit list increases maintenance burden when kernel control names change.
- **Study notes:** Sequence is intentionally defensive: enable only core routes, then aggressively disable alternate outputs/loops to prevent feedback, leakage, or unintended loopback paths.

