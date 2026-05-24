# Research: sources/desktop/kwin/src/plugins/invert/shaders/invert.frag

Source group: `group-011333-2dd4efe50a19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/invert/shaders/invert.frag`

### Purpose
Fragment shader for KWin’s invert effect. It samples the scene texture, converts into a luminance-aware working space, applies saturation handling, performs color inversion in a gamma-2.2 encoding domain (for perceptual contrast), then converts back to destination encoding.

### Important symbols / configuration
- `#version 140`: GLSL 1.40 target (OpenGL-era shader constraints).
- `#include "colormanagement.glsl"`: supplies color-space and transfer-function helpers/constants.
- `#include "saturation.glsl"`: supplies `adjustSaturation(...)`.
- `uniform sampler2D sampler`: input scene/image texture.
- `uniform vec4 modulation`: post-inversion multiplier (likely effect intensity/tint/opacity control).
- `sourceEncodingToNitsInDestinationColorspace(tex)`: decode source into physical-light-like nits in destination colorspace.
- `nitsToEncoding(..., gamma22_EOTF, ..., destinationReferenceLuminance)` and reverse `encodingToNits(...)`: explicit temporary conversion to/from gamma 2.2 domain.
- Alpha handling:
  - `tex.rgb /= max(0.001, tex.a)` unpremultiplies safely.
  - inversion on straight RGB.
  - `tex.rgb *= tex.a` re-premultiplies.

### Dependencies
- Strong compile-time dependency on shared shader include files (`colormanagement.glsl`, `saturation.glsl`) and exported symbols like `gamma22_EOTF`, `destinationReferenceLuminance`.
- Runtime dependency on host pipeline providing valid premultiplied input texture and matching destination color-management parameters.

### Integration role
This shader is the pixel-stage implementation of the invert plugin effect. It sits inside KWin’s compositor effect pipeline and is responsible for visually correct inversion under color management/HDR-aware workflows, not just naive `1-rgb`.

### Risks / edge cases
- Assumes meaningful alpha semantics; unusual alpha content may produce unexpected inversion boundaries.
- Hardcoded gamma 2.2 perceptual step may not match all display intents.
- Precision/round-trip conversion costs may introduce slight color shifts.
- `max(0.001, tex.a)` avoids divide-by-zero but can amplify RGB when alpha is very low.

### Study notes
- Key design choice: invert in gamma-like space for perceived contrast preservation, while still wrapping in nits-based color-managed pipeline.
- Compare behavior against pure linear inversion to understand visual rationale.
- Verify how `modulation` is set by the C++ effect code to map UI/config controls to shader output.

