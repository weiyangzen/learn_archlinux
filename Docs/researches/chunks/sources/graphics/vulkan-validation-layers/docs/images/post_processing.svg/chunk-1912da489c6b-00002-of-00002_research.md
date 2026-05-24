## CHUNK Notes — `sources/graphics/vulkan-validation-layers/docs/images/post_processing.svg` (chunk `...00002-of-00002`)

### Purpose
- This chunk is the latter portion of a documentation SVG diagram for Vulkan validation-layer post-processing behavior.
- It visually describes draw-time state/reference behavior (notably around `vkCmdDraw()`), buffer versions (`Buffer_0`, `Buffer_1`), and offset/value slots (`0x0010`, `0x0040`).
- It appears to be an exported diagram (likely draw.io/mxGraph style), ending with SVG closing tags.

### Important symbols / configuration seen in this chunk
- Repeated diagram node groups: `<g data-cell-id="...">` with `rect`, `path`, and text content.
- Key visible labels:
  - `vkCmdDraw()` (appears multiple times)
  - `Create new buffer with current state`
  - `Will reference`
  - `Buffer_0`, `Buffer_1`
  - `0x0010`, `0x0040`
- Styling/structure details:
  - `stroke-dasharray="2 6"` for dashed separators/timelines.
  - Colored buffer boxes (`#0000cc` and `#006633`) implying different buffer instances/roles.
  - Arrowed paths for flow direction.
- Text is stored twice:
  - In `foreignObject` XHTML blocks (editable/selectable text path),
  - And as embedded `data:image/png;base64,...` fallback images.

### Dependencies
- Pure SVG/XHTML content; no external image files referenced in this chunk (images are embedded as base64 data URIs).
- Relies on SVG 1.1 + `foreignObject` support for best text rendering/editability.
- Uses browser/renderer fallback behavior via embedded PNG data when `foreignObject` is unsupported.

### Integration role
- This is a docs asset under `docs/images/`, intended for explanatory documentation rather than runtime code.
- It likely supports narrative around how validation post-processing snapshots/references buffer state across draw calls.

### Risks / maintenance concerns
- Large inline base64 payload makes diffs noisy and manual review hard.
- Same semantic text duplicated in both XHTML and PNG fallback can drift if edited by hand.
- `foreignObject` portability is uneven across some SVG renderers; fallback mitigates this but increases size.
- Accessibility risk: diagram semantics are visual; no obvious ARIA/alt metadata visible in this chunk.

### Study notes
- This chunk starts inside base64 content and includes the file tail, so some context is missing from earlier chunk(s).
- The visible semantic anchors for interpretation are the explicit labels (`vkCmdDraw`, `Buffer_0/1`, offsets, and reference/create notes).
- If updates are needed, editing in the original diagram tool (instead of raw SVG text) is safer to avoid breaking paired `foreignObject`/fallback image content.
