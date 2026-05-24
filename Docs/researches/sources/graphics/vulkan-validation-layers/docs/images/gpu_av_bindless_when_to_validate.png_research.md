# Research: sources/graphics/vulkan-validation-layers/docs/images/gpu_av_bindless_when_to_validate.png

Source group: `group-021999-d23b8f1e2edc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/docs/images/gpu_av_bindless_when_to_validate.png`

- **Purpose:** Diagram for the “When we validate” section of GPU-assisted descriptor indexing validation; it explains *where* descriptor validation can happen (CPU pre-submit vs GPU/runtime access path) and supports the `UPDATE_AFTER_BIND` / `PARTIALLY_BOUND` discussion.
- **Important symbols/configuration:** No code symbols inside the PNG itself; semantic anchors come from its caller doc: `UPDATE_AFTER_BIND`, `PARTIALLY_BOUND`, `vkQueueSubmit`, and “all 3 spots should run the same validate descriptor logic.”
- **Dependencies:** Referenced by [`gpu_av_descriptor_indexing.md`](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/docs/gpu_av_descriptor_indexing.md:161) via `![alt_text](images/gpu_av_bindless_when_to_validate.png "When to validate diagram")`. Asset metadata: PNG RGBA, `926x529`, ~67 KB.
- **Integration role:** Non-normative visual aid that clarifies decision flow/perf tradeoff text in a dense spec-adjacent section.
- **Risks:**  
  - Diagram can drift from implementation/spec wording if validation paths change.  
  - Binary image diffs are hard to review in code review.  
  - Embedded screenshot metadata/tool tags can introduce noisy/non-reproducible asset changes.
- **Study notes:** Validate this image together with the adjacent markdown logic whenever descriptor-indexing behavior is updated; treat image+text as one unit.

## FILE: `sources/graphics/vulkan-validation-layers/docs/images/rd_frame.png`

- **Purpose:** RenderDoc capture screenshot used in Debug Printf walkthrough (“Capture a frame” step) before shader edit/refresh and message inspection.
- **Important symbols/configuration:** No intrinsic code symbols in the PNG; semantic context comes from caller doc’s RenderDoc flow and Debug Printf setup.
- **Dependencies:** Referenced by [`debug_printf.md`](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-validation-layers/docs/debug_printf.md:178) via `![Rd Frame](images/rd_frame.png)`. Asset metadata: PNG RGB, `1203x832`, ~180 KB.
- **Integration role:** Procedural documentation artifact; it grounds the step-by-step UX in a concrete tool snapshot.
- **Risks:**  
  - UI/version drift (RenderDoc layout changes) can make screenshot inconsistent with instructions.  
  - Large binary snapshot has low diffability and can bloat doc updates.
- **Study notes:** If updating Debug Printf workflow text, refresh this screenshot in the same change so the sequence (“capture -> edit -> refresh -> inspect messages”) remains coherent.

