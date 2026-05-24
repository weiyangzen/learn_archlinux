# Research: sources/gaming/vkd3d-proton/docs/workgraphs/simple-classify-rgp-2.PNG

Source group: `group-018317-ae23c4af2496`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/docs/workgraphs/simple-classify-rgp-2.PNG`

- **Purpose**
  - Evidence screenshot for the `workgraphs.md` SimpleClassify comparison section, specifically supporting the claim that native RX 7600 workgraphs execution is fragmented with many tiny dispatches and idle bubbles.

- **Important symbols / configuration visible**
  - Tool/UI: **Radeon GPU Profiler v2.0.0.19**, `EVENTS` tab, `Wavefront occupancy` + `Event timing`.
  - Selected event: **`77 SubDispatch(1, 1, 3)`** on compute queue.
  - Selected event timing: start `623.993 µs`, end `625.343 µs`, duration `1.350 µs`.
  - Wavefront stats in details panel: **CS wavefronts = 12 (100%)**, total threads `768`.
  - Timeline window shown is roughly `450–850 µs` with repeated short CS slices and visible gaps.

- **Dependencies**
  - Produced by external profiling tooling (RGP) and AMD driver/runtime behavior.
  - Referenced directly by markdown at `docs/workgraphs.md` (`![simple-classify](workgraphs/simple-classify-rgp-2.PNG)` near lines 1151–1155).
  - Interpreted together with sibling captures (`simple-classify-rgp-1.PNG`, `simple-classify-nv.PNG`).

- **Integration role**
  - Serves as non-code empirical backing in docs for the RX 7600 native-workgraphs analysis, used to justify the statement that GPU occupancy is poor due to tiny dispatches/bubbles.

- **Risks / limitations**
  - Binary screenshot: not diff-friendly, hard to review in PRs, no machine-readable metrics.
  - Hardware/driver/capture-window specific (native RX 7600, stated 24.9.1 context in nearby text), so conclusions may not generalize.
  - Potential staleness if drivers or scheduler behavior changes.

- **Study notes**
  - Read alongside `docs/workgraphs.md` lines 1142–1155 where conclusions are stated.
  - For deeper validation, pair with raw profiler session data or numeric exports; screenshot alone is qualitative.

