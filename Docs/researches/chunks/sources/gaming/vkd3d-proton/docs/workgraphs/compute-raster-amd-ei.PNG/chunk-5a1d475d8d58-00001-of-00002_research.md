## CHUNK: `chunk-5a1d475d8d58-00001-of-00002`  
**Source:** `sources/gaming/vkd3d-proton/docs/workgraphs/compute-raster-amd-ei.PNG` (bytes `0-262144`)

- **Purpose**
  - Binary documentation image for the AMD ExecuteIndirect comparison in `vkd3d-proton` workgraphs analysis.
  - Embedded in `sources/gaming/vkd3d-proton/docs/workgraphs.md:1228` under **“Comparing against ExecuteIndirect”** and **“RX 7600 (native, 24.9.1)”**.

- **Important symbols/configuration observed in chunk**
  - PNG signature (`\x89PNG`) and standard chunks are present.
  - `IHDR` indicates **1922x1112**, RGBA, 8-bit, non-interlaced.
  - Ancillary metadata chunks visible in the binary header region: `sRGB`, `gAMA`, `pHYs`.
  - Main payload is compressed `IDAT` stream; no readable app-level text is extractable from this partial binary chunk.

- **Dependencies**
  - Markdown renderer/image viewer support for relative embeds (`![amd-ei](workgraphs/compute-raster-amd-ei.PNG)`).
  - File path consistency within docs tree (`docs/workgraphs/`).

- **Integration role**
  - Serves as visual evidence for the nearby textual claim:
    - `workgraphs.md` states ~“2.9 ms” for native RX 7600 ExecuteIndirect path and then argues this may be misleading due to micro-dispatch behavior.
  - Paired directly with `compute-raster-rgp-ei.PNG` (`workgraphs.md:1232`) to support profiler-based interpretation.

- **Risks / limitations**
  - As a screenshot artifact, it is non-machine-readable in this chunked binary workflow; semantic meaning depends on surrounding prose.
  - Easy for prose and image to drift out of sync if captures are updated without text refresh.
  - Case-sensitive `.PNG` naming can break links on strict filesystems if renamed inconsistently.
  - Evidence is hardware/driver/version-specific (RX 7600, 24.9.1), so claims may not generalize.

- **Study notes**
  - Treat this file as **evidence artifact**, not executable logic.
  - For validation, always review it together with:
    - `workgraphs.md:1220-1242` (narrative context),
    - `compute-raster-rgp-ei.PNG` (supporting profiler capture),
    - neighboring AMD/NV compute-raster images for comparison baselines.
