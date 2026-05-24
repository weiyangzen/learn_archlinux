# Research: sources/desktop/kwin/src/plugins/systembell/shaders/invert.frag

Source group: `group-011405-b4b6ce15b5f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/systembell/shaders/color.frag`

- **Purpose:** Minimal fragment shader that outputs a uniform color for every fragment.
- **Important symbols/configuration:** `uniform vec4 geometryColor`; writes to `gl_FragColor`.
- **Dependencies:** No includes or texture inputs; depends only on host code setting `geometryColor`.
- **Integration role:** Likely used for a solid-color pass in the system bell effect path (e.g., drawing a tinted geometry/overlay).
- **Risks:** Uses legacy `gl_FragColor` and no explicit `#version`, which can be sensitive across stricter core-profile GLSL setups.
- **Study notes:** Check where this shader is bound and how `geometryColor` and blend state are configured; that determines visual behavior entirely.

## FILE: `sources/desktop/kwin/src/plugins/systembell/shaders/invert.frag`

- **Purpose:** Invert sampled image colors in a color-managed pipeline while preserving perceived contrast.
- **Important symbols/configuration:**  
  `#version 140`; includes `colormanagement.glsl` and `saturation.glsl`; uniforms `sampler`, `modulation`; input `texcoord0`; output `fragColor`.
- **Core processing path:** Sample texture → convert source encoding to nits in destination colorspace → adjust saturation → convert to gamma-2.2 encoding → un-premultiply (`rgb /= alpha`) → invert `rgb` → apply `modulation` → re-premultiply (`rgb *= alpha`) → convert back to nits → encode for destination.
- **Dependencies:** Requires helper functions/constants from included GLSL files (`sourceEncodingToNitsInDestinationColorspace`, `adjustSaturation`, `nitsToEncoding`, `encodingToNits`, `nitsToDestinationEncoding`, `gamma22_EOTF`, `destinationReferenceLuminance`).
- **Integration role:** Post-processing shader for system bell visual inversion effect on an input texture/framebuffer.
- **Risks:**  
  Alpha near zero is clamped with `max(0.001, tex.a)`, which avoids division blowups but can still amplify color in very transparent pixels.  
  Inversion in gamma-2.2 space is intentional for perception, but it is a fixed artistic/technical choice that may differ from strict linear-light expectations.
- **Study notes:** Trace where `modulation` is set and how saturation/color-management helpers are parameterized to understand final look across SDR/HDR/output transforms.

