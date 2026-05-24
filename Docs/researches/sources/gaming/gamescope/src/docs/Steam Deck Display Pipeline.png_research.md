# Research: sources/gaming/gamescope/src/docs/Steam Deck Display Pipeline.png

Source group: `group-017875-6e40945a7610`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/gamescope/src/docs/Steam Deck Display Pipeline.png`

**Purpose**
- Architecture diagram for Gamescope/Steam Deck display color pipeline across HDR10 PQ, HDR scRGB, and SDR sRGB inputs.
- Explains how per-plane sampling and color transforms feed a shared blend/output path.

**Important symbols / configuration in the diagram**
- Input planes:
  - `HDR10 PQ Plane (PQ + Rec.2020)`
  - `HDR scRGB Plane (scRGB + Rec.709)`
  - `SDR sRGB Plane (sRGB + Rec.709)`
- Stages used in paths:
  - `Sample` taps (`PQ->scRGB(TF)`, `No Degamma`, `sRGB->Linear`)
  - `CTM Matrix (Rec.709 -> Rec.2020)` (scRGB path)
  - `Pre-Shaper TF`
  - `Shaper LUT` (1D transfer-function mapping)
  - `3D LUT` (`Gamut Mapping + Tone Mapping + Night Mode`; SDR row uses `HDR Scale` wording)
  - `Blend LUT` (**optional if single plane**)
  - `Blend`
  - `Gamma LUT` (**optional if single plane**)
  - `Output`
- Key definitions/notes embedded in diagram text:
  - `Display Native` means current display EOTF (e.g., Gamma 2.2 on Deck, PQ on HDR displays).
  - `scRGB` here is `linear nits / 80` (TF meaning, not primaries).
  - Note `[1]`: HDR-on-SDR undocking path is lossy/clamping but can protect overlays from extreme highlights.

**Dependencies**
- Depends conceptually on multi-plane composition support and hardware/display pipeline primitives: sampling behavior, CTM, 1D LUTs, 3D LUTs, blending, and output gamma/EOTF mapping.
- Encoded as a PNG with embedded `mxfile` (draw.io/diagrams.net metadata), so diagram source structure is bundled inside the image.

**Integration role**
- Serves as design/reference documentation for how Gamescope’s color-management flow should behave per input plane and at composition/output boundaries.
- Likely used to align implementation and debugging across HDR/SDR conversion paths and night-mode/tone-map behavior.

**Risks / caveats**
- Multiple TF/gamut conversions can introduce quantization/banding/clipping if LUT precision or ordering is wrong.
- Optional `Blend LUT`/`Gamma LUT` paths create behavior differences between single-plane and multi-plane cases.
- `Display Native` semantics are easy to misread; confusion between transfer-function vs primaries can cause incorrect implementation.

**Study notes**
- Reconstruct each plane’s exact stage order from this diagram before code tracing.
- Treat `1D LUT` stages as TF-only (no primary remap), and `3D LUT` as the primary/gamut/tone stage.
- Validate code paths against the diagram’s three input rows plus shared `Blend -> Gamma LUT -> Output` tail.

