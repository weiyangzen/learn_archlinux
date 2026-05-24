# Research: sources/graphics/vulkan-loader/docs/images/loader_device_surface_chain.png

Source group: `group-021907-3a7b3f9ad288`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-loader/docs/images/loader_device_chain_loader.png`

- **Purpose:** Documentation figure showing the **device-level call path when using loader-exported entry points** (i.e., path includes loader trampoline and enabled layers, then one driver).
- **Important symbols/configuration (from paired SVG + docs):**
  - Nodes: `Application`, `Loader Trampoline`, `Layer A/B/C`, `Driver`.
  - No `Loader Terminator` in this diagram (contrast with instance and surface-special paths).
  - Used in docs discussing `vkGetInstanceProcAddr` vs `vkGetDeviceProcAddr` performance/call-chain shape.
- **Dependencies:**
  - Authored source: `docs/images/svgs/loader_device_chain_loader.svg` (Inkscape export target points to this PNG).
  - Referenced by:
    - `docs/LoaderApplicationInterface.md`
    - `docs/LoaderInterfaceArchitecture.md`
- **Integration role:** Visual evidence for the loader architecture narrative: device calls are usually simpler than instance broadcast calls and generally terminate in a single driver.
- **Risks:**
  - Drift risk if loader behavior text changes but figure is not regenerated from SVG.
  - Readers may over-generalize this path and miss documented exceptions requiring loader terminators.
- **Study notes:** Read alongside the “Best Application Performance Setup” and “Device Call Chain Example” sections to map figure semantics to dispatch-table/trampoline discussion.

---

## FILE: `sources/graphics/vulkan-loader/docs/images/loader_device_surface_chain.png`

- **Purpose:** Documentation figure for the **device+surface special case** where loader-side terminator logic is involved (e.g., swapchain/surface handling path).
- **Important symbols/configuration (from paired SVG):**
  - Nodes include both `Loader Trampoline` and `Loader Terminator`, plus `Application`, `Layer A/B/C`, `Driver`.
  - Indicates a device call path that reintroduces loader terminator work.
- **Dependencies:**
  - Authored source: `docs/images/svgs/loader_device_surface_chain.svg`.
  - PNG is exported from that SVG.
- **Integration role:** Conceptually complements docs’ note that some device APIs (example called out in docs: `vkCreateSwapchainKHR`) still require loader interception/translation.
- **Risks:**
  - **Currently unreferenced in `docs/*.md`** (based on repo grep), so it can become stale or orphaned.
  - If later linked without context, readers may confuse it with the default device chain.
- **Study notes:** Pair with terminator/trampoline explanation and swapchain-related sections; good candidate to add where `vkCreateSwapchainKHR` terminator behavior is described.

---

## FILE: `sources/graphics/vulkan-loader/docs/images/loader_instance_chain.png`

- **Purpose:** Documentation figure showing the **instance-level call chain** where calls flow through layers and return to a loader terminator that fans out to multiple drivers.
- **Important symbols/configuration (from paired SVG + docs):**
  - Nodes: `Application`, `Loader Trampoline`, `Layer A/B/C`, `Loader Terminator`, multiple `Driver` blocks.
  - Encodes broadcast/aggregation semantics for instance calls.
- **Dependencies:**
  - Authored source: `docs/images/svgs/loader_instance_chain.svg`.
  - Referenced in:
    - `docs/LoaderApplicationInterface.md` (multiple spots)
    - `docs/LoaderInterfaceArchitecture.md`
- **Integration role:** Core visual for why instance calls are structurally more complex and why unknown instance extensions are constrained by loader knowledge/aggregation requirements.
- **Risks:**
  - High explanatory weight: inaccuracies here can mislead on extension support boundaries and dispatch behavior.
  - Must stay consistent with terminology (`trampoline`, `terminator`, driver aggregation) used in architecture docs.
- **Study notes:** Use this figure to anchor understanding of:
  - why instance functions are broadcast,
  - why unknown instance extensions are filtered/rejected,
  - why device proc address paths can be faster than instance-proc-derived paths.

