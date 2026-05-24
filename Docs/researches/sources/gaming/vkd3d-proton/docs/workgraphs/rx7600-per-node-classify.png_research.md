# Research: sources/gaming/vkd3d-proton/docs/workgraphs/rx7600-per-node-classify.png

Source group: `group-018313-d0707b99166e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/docs/workgraphs/rx7600-per-node-classify.png`

- **Purpose**
  - Binary PNG documentation asset, likely a screenshot-based figure for RX7600 “per-node classify” behavior/results in `vkd3d-proton` workgraphs docs.

- **Important symbols/configuration observed from PNG structure**
  - `IHDR`: width `0x0744` (1860 px), height `0x047B` (1147 px), bit depth `8`, color type `6` (RGBA), interlace `0`.
  - `sBIT`: `8/8/8/8` (significant bits per channel).
  - `tEXt Software`: `gnome-screenshot` (image likely captured via desktop screenshot tool).
  - Asset is non-code, opaque binary content (no internal semantic labels like code symbols).

- **Dependencies**
  - Requires any PNG-capable renderer (Markdown viewer/browser/docs site pipeline).
  - No runtime/code dependency; this is a static docs artifact.

- **Integration role**
  - Serves as visual evidence/explanation in docs; likely referenced by nearby Markdown under `docs/workgraphs/`.
  - Filename ties it to a specific hardware/profile scenario (`rx7600`) and a specific analysis mode (`per-node classify`).

- **Risks**
  - Binary diffs are hard to review/audit in code review.
  - Screenshot provenance/tooling is weakly reproducible (captured output, not generated from source).
  - Possible docs accessibility gap if no alt text/caption exists where referenced.
  - Potential staleness risk if underlying measurements/UI changed but image not refreshed.

- **Study notes**
  - Trace where this file is referenced in Markdown and ensure caption context explains metric/source/date.
  - Prefer pairing with reproducible source data/scripts if available.
  - Add/verify descriptive alt text in docs for accessibility and long-term maintainability.

