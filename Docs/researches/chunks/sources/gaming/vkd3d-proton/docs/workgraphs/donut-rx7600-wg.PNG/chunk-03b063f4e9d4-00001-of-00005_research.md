### CHUNK Research Notes: [donut-rx7600-wg.PNG](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/docs/workgraphs/donut-rx7600-wg.PNG)

- **Purpose**
  - Binary PNG asset under `docs/workgraphs`; likely a documentation figure for VKD3D-Proton workgraph results on RX 7600 (inferred from filename only).

- **Important symbols / configuration observed in this chunk**
  - PNG signature present (`\x89PNG\r\n\x1a\n`).
  - Standard chunks visible: `IHDR`, `sRGB`, `gAMA`, `pHYs`, large `IDAT` stream.
  - `IHDR` shows 8-bit RGBA style encoding (`bit depth 8`, `color type 6`), with deflate-compressed image data in `IDAT`.
  - No readable textual metadata (`tEXt`/`iTXt`) is evident in this partial dump.

- **Dependencies**
  - Depends on PNG-capable renderers/viewers (browser, markdown renderer, doc site tooling).
  - No code-level runtime dependency implied beyond static asset loading.

- **Integration role**
  - Acts as a static doc artifact; likely linked from nearby markdown/RST in `docs/workgraphs`.
  - Not executable logic; affects documentation clarity, not program behavior.

- **Risks / maintenance concerns**
  - Binary file is not diff-friendly; review history is opaque.
  - Large compressed `IDAT` means minor visual edits can cause massive binary diff churn.
  - Discoverability is limited (content not text-searchable).

- **Study notes**
  - This chunk is a raw binary slice (0–262144), so semantic image content cannot be reliably read from text dump alone.
  - For deeper research: inspect linked doc references and render the image directly to capture what metric/chart it conveys.
