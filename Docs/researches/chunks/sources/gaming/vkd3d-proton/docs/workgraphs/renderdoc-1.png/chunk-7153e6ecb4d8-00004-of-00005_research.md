### CHUNK Notes — `sources/gaming/vkd3d-proton/docs/workgraphs/renderdoc-1.png` (bytes `786432-1048576`)

- **Purpose**
  - Binary image asset used in Workgraphs documentation as `rdoc-demo-1` under the **RenderDoc support** section.
  - Supports the claim that vkd3d-proton’s workgraph emulation is debuggable via normal compute-shader tooling.

- **Important symbols / configuration seen**
  - This chunk is mid-file compressed PNG payload (`IDAT` stream data appears in the chunk), not readable prose/config.
  - File metadata from repo:
    - PNG, RGBA, `2399x1338`
    - Size: `1,162,624` bytes
  - Referenced in docs as:
    - `![rdoc-demo-1](workgraphs/renderdoc-1.png)`
    - Adjacent section text explains RenderDoc stepping/inspection workflow.

- **Dependencies**
  - Markdown document: `docs/workgraphs.md` (relative reference resolution must remain valid).
  - PNG decoding/rendering in whichever Markdown/GitHub/doc viewer is used.
  - Conceptual dependency on RenderDoc capture workflow (image is evidence of that workflow).

- **Integration role**
  - Non-code artifact in docs pipeline.
  - Acts as visual proof/annotation for debugging narrative; paired with `renderdoc-2.png` in same section.

- **Risks**
  - Binary corruption risk is high if edited as text or chunk-processed incorrectly.
  - Link fragility: moving file or section without updating relative path breaks docs.
  - Staleness risk: screenshot may become outdated as UI/tooling evolves, while text remains.

- **Study notes**
  - This chunk alone cannot reliably reveal visual content (it is compressed image data, not semantic text).
  - For semantic review, inspect nearby markdown context (`RenderDoc support` section) plus render/open the full PNG.
