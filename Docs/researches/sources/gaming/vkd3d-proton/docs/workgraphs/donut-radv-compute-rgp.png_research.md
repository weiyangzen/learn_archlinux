# Research: sources/gaming/vkd3d-proton/docs/workgraphs/donut-radv-compute-rgp.png

Source group: `group-018304-e39a0ff97d26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/gaming/vkd3d-proton/docs/workgraphs/donut-radv-compute-rgp.png](/home/sansha/Github/learn_archlinux/sources/gaming/vkd3d-proton/docs/workgraphs/donut-radv-compute-rgp.png)

- **Purpose**
  - Documentation screenshot of an AMD Radeon GPU Profiler (RGP) capture for a Vulkan run (`radv` context implied by filename), used as visual evidence of work-graph/deferred-shading compute behavior.

- **Important symbols/configuration visible**
  - RGP window title includes: `work_graphs_d3d12.exe_2024.10.22_13.19.54.rgp` and `Radeon GPU Profiler - V1.15.1.7`.
  - Selected event: `361 vkCmdDispatch(240, 270, 1)`.
  - Queue context shown: `Queue index 0`, `CommandList / Deferred Shading`.
  - Timing shown for selected dispatch: start/end around `7,370.671 us` to `9,167.146 us`, duration `~1,796.475 us`.
  - Wavefront breakdown shown as compute-only (`CS wavefronts 64,800`, `100%`), with thread total displayed (`2,073,600`).
  - Occupancy table shows CS occupancy (`16/16` shown in panel row).

- **Dependencies**
  - AMD RGP tooling and a GPU/driver stack that emits compatible captures (RDNA-stage UI visible).
  - Vulkan/radv runtime and the profiled executable/workload.

- **Integration role in repo**
  - Non-code artifact in docs used to support performance analysis claims (timing/occupancy/cache behavior) for the workgraphs path.
  - Likely referenced by nearby markdown/docs in `docs/workgraphs/`.

- **Risks**
  - **Staleness risk:** tied to one capture date/tool version/hardware path; may not represent newer driver/runtime behavior.
  - **Portability risk:** metrics are vendor/tool specific (RGP + RDNA-centric display).
  - **Maintenance risk:** binary image is hard to diff/review in PRs.
  - **Traceability risk:** if docs don’t state capture conditions (GPU model, driver, build flags), reproducibility is weak.

- **Study notes**
  - Treat as an empirical snapshot, not a general benchmark.
  - Cross-check with accompanying text/docs for capture setup and intended conclusion.
  - If updating analysis, regenerate with same view tabs (`Wavefront occupancy`, `Color by queue`) to keep apples-to-apples comparisons.

