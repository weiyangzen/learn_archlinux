# Research: sources/graphics/vulkan-tools/cube/fuchsia/meta/vkcube-on-scenic-protected.cml

Source group: `group-021963-72e221bddd48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-tools/cube/fuchsia/meta/vkcube-on-fb-protected.cml`

- **Purpose**: Component manifest to run `vkcube` on Fuchsia’s framebuffer/display path with **protected output** enabled.
- **Key configuration/symbols**:
  - `include`:
    - `VkLayer_image_pipe_swapchain_fb.shard.cml` (framebuffer-oriented Vulkan swapchain layer setup).
    - `sys/testing/elf_test_runner.shard.cml` (test runner integration).
  - `program.binary`: `bin/vkcube`
  - `program.args`: `--protected_output --wsi fuchsia_display`
- **Dependencies**:
  - Vulkan swapchain layer shard for FB path.
  - ELF test runner shard.
  - Runtime support for WSI backend `fuchsia_display`.
- **Integration role**: Test/launch variant for validating protected rendering on direct display path (non-Scenic route).
- **Risks**:
  - Protected path can fail on hardware/drivers lacking protected-memory/display support.
  - Behavior depends on correct shard-provided capabilities; manifest itself declares no explicit `use`/`expose`.
- **Study notes**:
  - Compare with non-protected FB manifest to isolate protected-mode deltas (`--protected_output` only).
  - Useful as a minimal repro target for protected-swapchain regressions.

---

### `sources/graphics/vulkan-tools/cube/fuchsia/meta/vkcube-on-fb.cml`

- **Purpose**: Baseline component manifest to run `vkcube` on framebuffer/display WSI without protected output.
- **Key configuration/symbols**:
  - Same `include` pair as protected FB variant:
    - `VkLayer_image_pipe_swapchain_fb.shard.cml`
    - `sys/testing/elf_test_runner.shard.cml`
  - `program.args`: `--wsi fuchsia_display`
- **Dependencies**:
  - FB swapchain Vulkan layer shard.
  - ELF test runner shard.
- **Integration role**: Control/baseline execution path for direct display rendering tests.
- **Risks**:
  - Tight coupling to shard behavior; capability assumptions are implicit.
  - If `fuchsia_display` WSI changes, this manifest may stay syntactically valid but semantically stale.
- **Study notes**:
  - Best paired with `vkcube-on-fb-protected.cml` for A/B validation of protected vs non-protected behavior.

---

### `sources/graphics/vulkan-tools/cube/fuchsia/meta/vkcube-on-scenic-protected.cml`

- **Purpose**: Manifest to run `vkcube` through Scenic/Flatland with protected output enabled.
- **Key configuration/symbols**:
  - `include`: `VkLayer_image_pipe_swapchain.shard.cml` (Scenic-oriented swapchain layer setup).
  - `program.runner`: `elf`
  - `program.args`: `--protected_output --wsi fuchsia_scenic`
  - `capabilities`: provides `fuchsia.ui.app.ViewProvider`
  - `use`: consumes `fuchsia.ui.composition.Allocator`, `fuchsia.ui.composition.Flatland`
  - `expose`: exposes `ViewProvider` to parent.
- **Dependencies**:
  - Scenic/Flatland UI composition protocols.
  - Vulkan swapchain shard for non-FB path.
- **Integration role**: UI-integrated protected-rendering test surface; participates in component graph via `ViewProvider`.
- **Risks**:
  - More integration points than FB manifests (ViewProvider + Flatland protocols), increasing failure surface.
  - Protected mode plus Scenic composition may require stricter platform support/policy alignment.
- **Study notes**:
  - Main differences from non-protected Scenic manifest: `--protected_output` flag and explicit `use` block (non-protected file shown lacks `use`).
  - Good candidate to inspect for protocol contract drift in Fuchsia UI stack.

---

### `sources/graphics/vulkan-tools/cube/fuchsia/meta/vkcube-on-scenic.cml`

- **Purpose**: Baseline Scenic-based manifest for running `vkcube` as a view-producing component.
- **Key configuration/symbols**:
  - `include`: `VkLayer_image_pipe_swapchain.shard.cml`
  - `program.runner`: `elf`
  - `program.args`: `--wsi fuchsia_scenic`
  - `capabilities` + `expose`: publishes `fuchsia.ui.app.ViewProvider` to parent.
- **Dependencies**:
  - Scenic swapchain layer shard.
  - Parent component expecting `ViewProvider`.
- **Integration role**: Standard non-protected Scenic rendering path; likely baseline for UI-hosted graphics testing.
- **Risks**:
  - Unlike protected Scenic variant, no explicit `use` declarations for Flatland/Allocator in this file; dependency may be implicit via included shard, which can obscure required contracts.
- **Study notes**:
  - Compare against protected Scenic manifest to identify whether protocol usage is intentionally split by mode or an artifact of evolving manifests.
  - Serves as minimal Scenic launch definition with explicit interface exposure.

