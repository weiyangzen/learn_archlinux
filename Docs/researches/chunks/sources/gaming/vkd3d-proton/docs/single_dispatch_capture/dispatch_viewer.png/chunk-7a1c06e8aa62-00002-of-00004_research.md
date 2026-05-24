## CHUNK: `sources/gaming/vkd3d-proton/docs/single_dispatch_capture/dispatch_viewer.png` (bytes `262144-524288`)

### Purpose
- This chunk is part of a **PNG documentation image asset**, not code.
- File role: visual documentation screenshot for the `single_dispatch_capture` docs flow.
- Verified file type/shape: PNG RGBA, `1685x934`, non-interlaced, size `~836K`.

### Important symbols / configuration
- No source symbols, APIs, or config keys are present in this chunk (binary image data only).
- Referenced by Markdown image embed in:
  - `sources/gaming/vkd3d-proton/docs/single_dispatch_capture.md` line 78:
    - `![dispatch](single_dispatch_capture/dispatch_viewer.png)`

### Dependencies
- Runtime dependency is the **Markdown renderer + image loading path resolution**.
- Build/doc dependency is relative path correctness from `single_dispatch_capture.md` to `single_dispatch_capture/dispatch_viewer.png`.

### Integration role
- Serves as a screenshot in the single-dispatch-capture documentation sequence (paired with `exporter_plug.png` nearby).
- Supports comprehension/usability of instructions but does not affect executable behavior.

### Risks
- **Doc drift risk**: screenshot may become outdated if UI/workflow changes.
- **Path fragility**: moving docs/assets can silently break embeds.
- **Repo weight**: binary asset is relatively large; repeated updates increase diff noise and storage.
- **Review opacity**: content changes in PNG are hard to diff semantically in code review.

### Study notes
- Treat as immutable binary artifact; inspect with image viewer rather than text tools.
- For provenance/reproducibility tracking, checksum can be used:
  - SHA-256: `7609e9bfc54c264c37d401614c9a045535ea3a3099fe52a161990de9dad776c8`
- If maintaining docs quality, periodically validate screenshot relevance against current tool UI/workflow.
